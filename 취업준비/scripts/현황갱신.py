#!/usr/bin/env python3
"""지원현황.md 자동 갱신 — 회사 폴더를 훑어 단계·글자수·마감을 한 표로 모은다.

사용: python scripts/현황갱신.py          # 지원현황.md 새로 씀
      python scripts/현황갱신.py --stdout # 화면에만 출력

글자수 계산식은 jasoseo 스킬 verify.py와 같다(마크다운 ** 제거, 개행 제외, 공백 포함).
다만 문항 헤딩은 `## 문항 N` 과 `## N. 질문` 두 형식을 모두 인정한다.
"""
import os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR_RE = re.compile(r'^(?P<회사>[^_]+)(?:_(?P<직무>.+?))?_(?:마감(?P<마감>\d{4})|(?P<수시>수시))$')
HEAD_RE = re.compile(r'^##\s*(?:문항\s*)?(\d+)\s*[.)]?\s*([^\n]*)$', re.M)
LIMIT_RE = re.compile(r'\((\d[\d,]*)\s*자')

# 단계 판정: (표시명, 그 단계가 끝났음을 뜻하는 파일 패턴)
STAGES = [
    ('기업조사', re.compile(r'^기업조사_.*\.md$')),
    ('문항분석', re.compile(r'^자기소개\.md$')),
    ('초안',     re.compile(r'^자기소개서_초안\.md$')),
    ('리뷰',     re.compile(r'^리뷰_리포트\.md$')),
    ('윤문',     re.compile(r'^자기소개서_윤문\.md$')),
]


def 문항들(path):
    """(번호, 제한자수 or None, 실측자수) 목록."""
    try:
        txt = open(path, encoding='utf-8').read().split('<!-- HUMANIZE')[0]
    except OSError:
        return []
    heads = list(HEAD_RE.finditer(txt))
    out = []
    for i, m in enumerate(heads):
        끝 = heads[i + 1].start() if i + 1 < len(heads) else len(txt)
        # verify.py와 같게 — 번호 없는 `## 참고` 같은 절도 경계로 친다(마지막 문항이 삼키지 않도록)
        본문 = txt[m.end():끝].split('\n## ')[0].split('\n---')[0].replace('**', '')
        실측 = len(re.sub(r'\n', '', 본문).strip())
        lim = LIMIT_RE.search(m.group(2))
        out.append((m.group(1), int(lim.group(1).replace(',', '')) if lim else None, 실측))
    return out


def 마감표시(마감, 수시, 오늘):
    if 수시:
        return '수시', ''
    mm, dd = int(마감[:2]), int(마감[2:])
    try:
        d = datetime.date(오늘.year, mm, dd)
    except ValueError:
        return f'{mm:02d}/{dd:02d}', '날짜오류'
    diff = (d - 오늘).days
    return f'{mm:02d}/{dd:02d}', ('지남' if diff < 0 else 'D-DAY' if diff == 0 else f'D-{diff}')


def 수집():
    오늘 = datetime.date.today()
    행 = []
    for name in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, name)
        if not os.path.isdir(p) or name.startswith(('.', '_')) or name == 'scripts':
            continue
        m = DIR_RE.match(name)
        if not m:
            continue
        files = os.listdir(p)
        done = [라벨 for 라벨, pat in STAGES if any(pat.match(f) for f in files)]
        단계 = done[-1] if done else '—'
        빠진 = [라벨 for 라벨, pat in STAGES if not any(pat.match(f) for f in files)]
        qs = 문항들(os.path.join(p, '자기소개서_윤문.md'))
        미달 = [q[0] for q in qs if q[1] and not (q[1] * 0.95 - 10 <= q[2] <= q[1])]
        기타 = sorted(f for f in files
                      if f.endswith(('.py', '.txt'))
                      or (f.endswith('.md') and not any(pat.match(f) for _, pat in STAGES)))
        마감, dday = 마감표시(m.group('마감'), m.group('수시'), 오늘)
        행.append({
            '폴더': name, '회사': m.group('회사'), '직무': (m.group('직무') or '').replace('_', ' '),
            '마감': 마감, 'D': dday, '단계': 단계, '문항': len(qs),
            '미달': 미달, '빠진': 빠진, '기타': 기타,
            '정렬': (0 if dday == '지남' else 1, 마감),
        })
    행.sort(key=lambda r: r['정렬'])
    return 행, 오늘


def 렌더(행, 오늘):
    L = [f'# 지원 현황', '',
         f'> `scripts/현황갱신.py`가 폴더를 훑어 자동 생성합니다. 직접 고치지 마세요 — 다시 돌리면 덮어씁니다.',
         f'> 갱신: {오늘:%Y-%m-%d} · 총 {len(행)}건', '',
         '| 회사 | 직무 | 마감 | 남은기간 | 최종단계 | 문항 | 글자수 미달 |',
         '|---|---|---|---|---|---|---|']
    for r in 행:
        미달 = '—' if not r['미달'] else '⚠ ' + ', '.join(f'{n}번' for n in r['미달'])
        L.append(f"| {r['회사']} | {r['직무'] or '—'} | {r['마감']} | {r['D']} | {r['단계']} | "
                 f"{r['문항'] or '—'} | {미달} |")
    미완 = [r for r in 행 if r['빠진']]
    if 미완:
        L += ['', '## 미완 단계', '']
        L += [f"- **{r['회사']}** — 빠진 것: {', '.join(r['빠진'])}" for r in 미완]
    기타 = [r for r in 행 if r['기타']]
    if 기타:
        L += ['', '## 규칙 외 파일', '',
              '> jasoseo 표준 산출물이 아닌 파일입니다. 임시 스크립트는 스킬이 만들지 말라고 정한 것이니 확인해 보세요.', '']
        L += [f"- **{r['회사']}** — {', '.join(r['기타'])}" for r in 기타]
    L += ['', '## 폴더', ''] + [f"- [{r['폴더']}]({r['폴더']}/)" for r in 행] + ['']
    return '\n'.join(L)


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    행, 오늘 = 수집()
    out = 렌더(행, 오늘)
    if '--stdout' in sys.argv:
        print(out)
    else:
        dst = os.path.join(ROOT, '지원현황.md')
        open(dst, 'w', encoding='utf-8').write(out)
        print(f'✅ 지원현황.md 갱신 — {len(행)}건')
