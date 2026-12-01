# 기업조사 — HS효성인포메이션시스템㈜ (고객사 IT인프라/솔루션 기술지원, 부산)

조사일: 2026-10-11 (마감 당일). 공식 홈페이지 문구는 curl로 원문 HTML을 받아 문자 단위로 옮겼다. 기사 2건(보안뉴스)도 curl 원문, 바이라인네트워크 1건은 curl 차단(403)이라 WebFetch 인용이다(신뢰도 한 단계 낮음).

## 출처

| 구분 | URL | 수집 방식 |
|---|---|---|
| 공식 — 회사 개요 | https://www.his21.co.kr/his/company/about/index.do | curl 원문 |
| 공식 — 비전 | https://www.his21.co.kr/his/company/vision/index.do | curl 원문 |
| 공식 — 오시는 길(지사) | https://www.his21.co.kr/his/company/location/index.do | curl 원문 |
| 공식 — 채용(인재상) | https://www.his21.co.kr/his/company/careers/index.do | curl 원문 |
| 공식 — 연혁 | https://www.his21.co.kr/his/company/history/index.do | curl 원문 |
| 공식 — Maintenance Service | https://www.his21.co.kr/his/product/service_support/it_as_a_service/maintenance_service.do | curl 원문 |
| 공식 — Professional Service | https://www.his21.co.kr/his/product/service_support/it_as_a_service/professional_service.do | curl 원문 |
| 공식 — Managed Service | https://www.his21.co.kr/his/product/service_support/it_as_a_service/managed_service.do | curl 원문 |
| 공식 — Hyosung AI Platform | https://www.his21.co.kr/his/product/bigdata_n_iot/AI_Paltform/Hyosung_AI_Platform.do | curl 원문 |
| 공식 — HCSF | https://www.his21.co.kr/his/product/bigdata_n_iot/AI_HPC/hitachi_content_software_for_file.do | curl 원문 |
| 보안뉴스 2026-02-09 — 2026 AI 전환 전략 | https://m.boannews.com/html/detail.html?idx=142007 | curl 원문 |
| 보안뉴스 2026-01-19 — 스트라드비젼 데이터 레이크 | https://m.boannews.com/html/detail.html?idx=141561 | curl 원문 |
| 바이라인네트워크 2026-09-09 — GreenCore·NPU 추론 인프라 | https://byline.network/2026/09/9-500/ | WebFetch(403으로 curl 실패) — 인용 전 원문 재확인 권장 |
| 채용 공고 | https://hshyosung.recruiter.co.kr/career/jobs/129471 | 호출자 요약(본문이 이미지) |

참고: 공식 도메인은 `his21.co.kr`이다. `hyosunginfo.com` 등은 DNS가 없다.

## 1. 회사 개요

- **정체(공식 원문):** "HS효성인포메이션시스템은 고객 비즈니스 환경에 최적화된 ICT 통합 서비스를 제공하는 전문 기업으로 ㈜효성과 미국 히타치 밴타라(Hitachi Vantara)가 합작 투자하여 1985년에 설립되었습니다"
  - 주의: 이 문장의 "㈜효성"은 1985년 설립 당시 합작 주체에 대한 설명이다. 현재 소속은 HS효성 계열(2024-07-01 인적분할)이므로, 자소서에서 ㈜효성·효성중공업 사실과 섞지 않는다.
- **고객 규모(공식 원문):** "금융, 제조, 공공, 통신 등 국내 전 산업분야와 SI 업체 등 약 1,700여 곳을 고객사로 보유하고 있습니다"
- **사업분야(공식 원문):** "IT 인프라, 클라우드, 분석, IoT 등 데이터 솔루션 구축 및 컨설팅"
- **대표이사:** 양정규, 아드리안리차드존슨(공식 개요 표기). 본사: 서울 강남구 논현로 417 화원빌딩
- **비전(공식 원문 일부):** "지난 30여년 간의 데이터 저장 및 관리 노하우를 활용하여 IT 인프라 기업이 아닌 데이터 전문 기업으로 새롭게 거듭날 것입니다." 슬로건 "Innovation for the Connected World", 가치 3축 FUTURE·CUSTOMER·SOCIETY
- **사업 포트폴리오(공식 제품 메뉴):**
  - 디지털 엔터프라이즈: VSP One Block 20 Series, VSP 5000/E/F/G Series, VSP One File, VSP One Unified, Hitachi NAS Platform, Global Active Device, Hitachi Veeam Appliance, Ops Center(Administrator/Analyzer/Automator/Protector)
  - 클라우드/소프트웨어정의: Hitachi UCP HC/HV/RS/CI/AI, HIS STaaS, Hitachi Content Platform(HCP), HCSF
  - AI/빅데이터/IoT: Hyosung AI Platform, Supermicro GPU Server, NVIDIA DGX Server, Lablup Backend.AI, ARM Server, HCSF, SingleStore DB Appliance, Pentaho, Lumada
  - 서비스 & 서포트: Maintenance Service, Professional Service, Managed Service, Hitachi Vantara Technical Support, HIS STaaS
- **연혁 중 수치(공식 원문):** "10년 연속 국내 하이엔드 스토리지 시장 1위 달성 (2014~2023, IDC 국내 외장 스토리지 시장조사 기준)", "한국은행 데이터레이크 구축"(연도 [미확인] — 2016~Now 구간에 있음)

### 최근 동향 (2026)

- **2026-02-09 AI 전환 전략(보안뉴스 원문):** "GPU 서버와 고성능 스토리지, 저전력 Arm 서버, 데이터 레이크, AIOps를 하나의 인프라 체계로 통합한 'HS효성 AI 플랫폼'을 통해 도입부터 안정적 운영까지 고객의 AI 인프라 구축을 지원한다." / "올해 대규모 미션 크리티컬 워크로드와 AI 환경을 지원하는 블록 하이엔드 스토리지 제품을 출시한다." / VSP One은 "데이터 변조불가 스냅샷과 CyberSense 기반 AI 랜섬웨어 감지, 액티브-액티브 및 액티브-스탠바이 재해복구(DR) 구성을 지원"
  - 해당 블록 하이엔드 신제품의 실제 출시 여부·제품명: [미확인]
- **2026-01-19 스트라드비젼 데이터 레이크 고도화(보안뉴스 원문):** 오브젝트 스토리지 'HCP' 도입으로 "동일한 워크로드를 클라우드 대비 약 30% 절감된 비용으로 수행", 올플래시 NAS 'VSP 원파일(One File)'로 "스토리지 I/O 지연 없이 GPU 연산 자원을 효율적으로 활용할 수 있는 인프라를 구축했다", "기존 스토리지 대비 최대 10배 이상 빠른 데이터 처리 성능", "솔루션 도입 후 일주일 만에 GPU 사용률이 10% 이상 증가"
- **2026-09-09 GreenCore·NPU 추론 인프라(바이라인, WebFetch):** NPU를 그린코어에 탑재해 "하드웨어와 소프트웨어의 호환성, AI 모델 구동 여부, 운영 안정성을 통합 검증한다", "고객 워크로드 분석부터 NPU 선정, GreenCore 서버 구성, 통합 검증, AI 솔루션 연계, PoC, 구축 및 운영까지 AI 추론 인프라 도입 전 과정을 지원한다" — curl 원문 대조 못 함
- 2025-03 모레(MoAI)와 GPU 클러스터 MOU, 2025-12 히타치 밴타라·슈퍼마이크로 협력 추진 보도 — 원문 미대조, 접점으로 쓰지 않음 [미확인]

### 기술지원 조직 — 부산 근무와 직접 관련

- **부산사무소 존재(공식 원문):** "부산사무소 주소 (48058) 부산광역시 해운대구 센텀서로 30, 1703호 (KNN타워)". 영남권에는 대구사무소(대구 동구 화랑로 47)도 있다. 그 외 서부(대전)·광주·수원·원주 사무소
- **24시간 장애 대응(공식 원문):** "HS효성인포메이션시스템 24h 콜센터 (기술지원 및 장애처리) 080-9000-365"
- **유지보수 SLA(공식 원문, Maintenance Service 표):** On-Site Target Response "이슈 및 장애 조치" — Premium "접수 후 2시간 이내 도착", Standard "접수 후 4시간 이내 도착", Weekday Basic "영업일 기준 익일 지원". Preventative Maintenance "정기점검" — 월 1회 / 분기 1회 / 반기 1회. "Hi-Track ® Remote Monitoring System 사전장애감지시스템(HTTP LAN 방식 지원)" 세 레벨 모두 포함
- **Professional Service 업무 예(공식 원문):** "전담 엔지니어에 의한 서비스 운영 관리", "H/W, S/W 사전 점검 및 특화된 고객 지원 수행 ex. 구성 변경 사전 검증, 성능 분석 지원", "마이크로코드 안정성 검토", "Product Alert 모니터링", Block-Time Support "가상화 구성 및 LUN 변경", "스토리지 재구성, 정전 작업", "재해 복구 모의 훈련 등"
- **Managed Service(공식 원문):** "스토리지, 서버, 네트워크, DBMS 등의 독자적 유지보수 수행 역량을 기반으로", "복합 장애 유형분석을 통한 선제적 예방 조치 및 재발 방지"
- 부산사무소의 인원·담당 고객사(영남권 제조·금융 등): [미확인]

## 2. 인재상

출처: 공식 채용 페이지. 페이지 문구가 "효성의 미션을 실천하는 주체가 효성의 인재입니다"로 시작해 인적분할 이전 효성그룹 공통 문구로 보인다. HS효성그룹 공채 사이트의 현행 인재상과 같은지 [미확인 — 확인 필요]. 자소서에 인재상 문구를 직접 인용하지 않는 편이 안전하다.

| 인재상 | 공식 원문 설명 | 지원자 근거(이력서) | 강도 |
|---|---|---|---|
| 최고를 지향 | "끊임없는 학습과 실천을 통해 자신의 분야에서 최고의 전문성을 추구하는" | 정보처리기사(2025.12), SSAFY 925시간, MapReduce 5종 정답 대조 검증 | 중 |
| 혁신적인 도전 | "실패를 두려워하지 않고, 긍정적인 마인드로 변화를 선도하는" | 폴백 제외 실험에서 5~6%p 하락을 보고 기존안 유지 — 실험으로 판단 | 중 |
| 책임을 다하는 자세 | "주인의식과 열정을 가지고 악착같이 해내는" | 백필 225개월 163만 건, 건수 차이 max(20건, 0.5%) 초과 시 미완료로 남김 | 중 |
| 신뢰를 쌓을 수 있는 관계 | "사실과 원칙에 입각하여 투명하고 공정하게 일하는" | DB 장애는 실행 전체 FAILED, 부분 적재를 성공으로 오인하지 않게 구분 | 강 |

## 3. 자소서 전략 메모

문항은 1개(직무 역량, 2,000자). 회사가 원하는 것은 "고객사 인프라를 설치·구축하고, 장애가 나면 원인을 가려 복구하는 엔지니어"다. 지원자는 실물 스토리지·서버를 다뤄본 적은 없다. 대신 **서버 2대에 분산 시스템을 직접 깔고, 장애를 종류별로 나눠 기록하고, 워크로드에 맞춰 자원을 배치해 본** 경험이 있다. 이 셋을 축으로 쓰면 접점이 산다.

| 회사 요구 | 지원자 경험 | 강도 | 메모 |
|---|---|---|---|
| 설치/구축 | 멍고반점 — EC2 2대에 운영 서버와 빅데이터 클러스터를 분리 구성, 두 서버를 HDFS DataNode로 겸용(복제 계수 2), 클러스터는 SSH·운영 서버만 허용 | 강 | 1번 축. 관리형 서비스 없이 직접 깔았다는 점이 핵심 |
| 유지보수·장애 대응 | 원문 오류는 레코드 단위 격리, DB 장애는 실행 전체 FAILED, totalCount 불일치 시 실패 처리. 5분 이상 실행 작업 회수, 엔진 호출 60초 제한 | 강 | 2번 축. SLA·Hi-Track 사전장애감지와 연결 |
| 워크로드 기반 자원 배치(GPU 서버·스토리지) | 벌크 452,470 벡터는 GPU 서버로 약 7시간(CPU 5.7일 추정), 일일 증분 약 1,100장은 CPU 약 20분. npy 이진 사본으로 로딩 65초→0.4초 | 강 | 3번 축. HS효성 AI 플랫폼·스트라드비젼 사례와 연결 |
| 하드웨어·소프트웨어 호환성 검증 | 벡터 차원을 메타데이터로 검증해 384/768 혼입을 첫 줄 예외로 바꿈. MapReduce 5종 정답 대조 | 중 | GreenCore 통합 검증 기사와 연결. 출처가 WebFetch라 인용은 피하고 요지만 |
| 재해복구(DR)·데이터 보호 | HDFS 복제 계수 2, Kafka 토픽 재처리로 API 재호출 없이 복구 | 중~약 | 규모 차이가 크다. "DR을 해봤다"고 쓰면 과장. "복제·재처리 설계를 해봤다" 수준으로 |
| 컴퓨터공학 전공 | 인천대 컴퓨터공학부 졸업(2026.02), 정보처리기사 | 강 | 블라인드 여부는 공고에서 [미확인] |
| IT인프라 기본 이해 | Linux, Docker, nginx, Grape 보안 동아리(Linux·네트워크 기초) | 중 | 스토리지(LUN·RAID·SAN) 실무 지식은 없다. 학습 의지로 처리 |
| 영어 능통 | OPIc IM2, 영국 교환학생 약 4개월 | 약 | "능통"이라 쓰지 말 것. 히타치 밴타라 기술문서 독해 정도로만 |
| 부산 근무 | — | 접점 없음 | 이력서·PROFILE에 부산 연고 근거 없음. 연고를 지어내지 말 것. 부산 근무 의지는 사용자에게 직접 확인 |
| 고객 응대 | 교내 우편취급국 창구 고객 응대(2022 1학기~2023 1학기) | 중 | 현장 대응 태도의 보조 근거로 1~2문장 |

주의:
- VQA 4-bit 양자화(T4 VRAM 약 7.5GB)는 "제한된 GPU 자원에 맞춰 구성"이라는 점에서 접점이 있으나, 1문항 2,000자에 소재를 넓히면 축이 흐려진다. 넣더라도 1문장.
- 공식 페이지의 "업계 1위 ICT 서비스 프로바이더" 같은 자기 홍보 문구는 출처 근거가 약하니 인용하지 않는다.

## 4. 공고 핵심 정보

| 항목 | 내용 |
|---|---|
| 공고 | 2026년 하반기 HS효성그룹 신입공채 |
| 직무 | 고객사 IT인프라/솔루션 기술지원 (설치/구축, 유지보수) |
| 근무지 | 부산 |
| 전공 | 전산 |
| 우대사항 | 컴퓨터공학 관련 전공, IT인프라 분야 기본 이해도, 영어 능통 |
| 마감 | 2026-10-11 23:59 (호출자 전달) |
| 문항 | "지원직무 관련 자신이 갖춘 역량에 대하여 구체적으로 기술하여 주십시오. (최대 2,000자)" |
| 전형절차 | [미확인 — 확인 필요] 공고 이미지에서 확인할 것 |
| 글자 수 기준(공백 포함 여부) | [미확인] 제출 폼에서 재확인 |

직무 키워드: 설치, 구축, 유지보수, 고객사, IT인프라, 솔루션, 기술지원, (회사 쪽) 장애 대응, 정기점검, 사전장애감지, 스토리지, 서버, GPU, 데이터 레이크, DR

## 접점 사실표

| 문항 유형 | 회사 사실(시스템·정책·발표·수치·날짜) | 출처 URL | 내 행위(이력서 근거, 수치 포함) | 본문 삽입 문장 초안 |
|---|---|---|---|---|
| 직무·기술(구축) | Hyosung AI Platform: "GPU 서버와 초고성능 병렬 파일시스템을 함께 공급하여 GPU 연산 성능 최적화" / 2026-02-09 발표: "GPU 서버와 고성능 스토리지, 저전력 Arm 서버, 데이터 레이크, AIOps를 하나의 인프라 체계로 통합한 'HS효성 AI 플랫폼'" | https://www.his21.co.kr/his/product/bigdata_n_iot/AI_Paltform/Hyosung_AI_Platform.do , https://m.boannews.com/html/detail.html?idx=142007 | 멍고반점: 과거 33개월치 벌크 임베딩은 GPU 서버에서 452,470개 벡터를 약 7시간에 생성(CPU로는 5.7일 추정), 일일 증분 약 1,100장은 클러스터 CPU로 약 20분. 같은 러너 코드를 양쪽에서 쓰도록 파일 이동은 래퍼로 분리 | "임베딩 작업량을 먼저 재고 자원을 나눴습니다. 45만 개 벡터를 만드는 일회성 작업은 GPU 서버에 맡겨 7시간에 끝냈고, 매일 1,100장 남짓 들어오는 증분은 CPU로 20분이면 충분해 클러스터 서버에 두었습니다. GPU 서버와 스토리지를 묶어 고객 업무에 맞게 구성하는 HS효성 AI 플랫폼 구축에서도 같은 기준으로 판단하겠습니다." |
| 직무·기술(설치/구축) | Managed Service: "스토리지, 서버, 네트워크, DBMS 등의 독자적 유지보수 수행 역량을 기반으로" | https://www.his21.co.kr/his/product/service_support/it_as_a_service/managed_service.do | 멍고반점: AWS 관리형 서비스 없이 EC2 2대에 운영 서버(nginx·Spring Boot·PostgreSQL·Redis·엔진·worker)와 클러스터(Kafka·HDFS NameNode·YARN·Airflow)를 분리 구성, 두 서버가 DataNode를 겸하도록 복제 계수 2로 운영, 클러스터는 SSH와 운영 서버만 허용 | "관리형 서비스 없이 서버 2대에 웹 서버, DB, Kafka, HDFS, YARN, Airflow를 직접 설치하고 역할을 나눴습니다. 한 대가 멈춰도 사진이 남도록 두 서버를 모두 DataNode로 두고 복제 계수를 2로 맞췄고, 클러스터 서버는 외부에 열지 않고 SSH와 운영 서버 접근만 허용했습니다." |
| 직무·기술(유지보수·장애) | Maintenance Service 표: Standard "접수 후 4시간 이내 도착", 정기점검 "월 1회 / 분기 1회 / 반기 1회", "Hi-Track ® Remote Monitoring System 사전장애감지시스템" 전 레벨 포함 / 공식 지사 안내: "24h 콜센터 (기술지원 및 장애처리) 080-9000-365" | https://www.his21.co.kr/his/product/service_support/it_as_a_service/maintenance_service.do , https://www.his21.co.kr/his/company/location/index.do | 멍고반점 수집 파이프라인: 원문 형식 오류는 레코드 단위로 격리해 오류 코드로 `ingestion_run`에 집계, DB 장애는 실행 전체를 FAILED로 남겨 부분 적재를 성공으로 오인하지 않게 구분, 수집 건수가 API totalCount와 다르면 실패 처리. 매칭 worker는 5분 이상 실행된 작업 회수, 엔진 호출 60초 제한 | "장애가 나면 무엇이 깨졌는지부터 갈라야 복구 시간이 줄어든다고 배웠습니다. 수집 파이프라인에서 데이터 한 건의 형식 오류는 그 레코드만 떼어 기록하고, DB 장애는 실행 전체를 실패로 남겨 절반만 들어간 적재가 성공으로 보이지 않게 했습니다. 접수 후 몇 시간 안에 현장에 도착해야 하는 유지보수에서는 이렇게 장애 범위를 빨리 가르는 습관이 쓸모 있다고 생각합니다." |
| 직무·기술(스토리지 I/O) | 2026-01-19 스트라드비젼 데이터 레이크: VSP 원파일 도입으로 "스토리지 I/O 지연 없이 GPU 연산 자원을 효율적으로 활용할 수 있는 인프라를 구축", "솔루션 도입 후 일주일 만에 GPU 사용률이 10% 이상 증가" | https://m.boannews.com/html/detail.html?idx=141561 | 멍고반점: 벡터를 MapReduce 입력과 같은 TSV로 저장해 변환 없이 배치에 투입, 엔진용 이진 사본(npy)을 따로 만들어 스냅샷 로딩 65초→0.4초 | "같은 벡터라도 저장 형식에 따라 읽는 데 걸리는 시간이 크게 달랐습니다. 배치용 TSV와 별도로 엔진용 이진 사본을 만들어 로딩을 65초에서 0.4초로 줄였습니다. 연산 장비보다 데이터를 꺼내는 쪽이 병목이 되는 경우를 겪어 봐서, GPU 사용률을 스토리지로 끌어올린 스트라드비젼 사례가 어떤 문제를 푼 것인지 이해할 수 있었습니다." |
| 직무·기술(호환성 검증) — 보조 | 2026-09-09 GreenCore·NPU: "하드웨어와 소프트웨어의 호환성, AI 모델 구동 여부, 운영 안정성을 통합 검증한다" (WebFetch 인용 — 원문 재확인 전 직접 인용 금지) | https://byline.network/2026/09/9-500/ | 멍고반점: 벡터 차원을 상수로 두지 않고 메타데이터에서 읽어 입력을 검증, 384차원과 768차원이 섞여도 그럴듯한 거리값을 조용히 내던 문제를 첫 줄 예외로 바꿈. MapReduce 5종을 정답 대조로 검증(행렬곱 표본 13,076쌍 불일치 0) | "에러 없이 틀린 값이 나오는 게 가장 위험했습니다. 384차원과 768차원 벡터가 섞여도 거리값이 그럴듯하게 계산되던 문제를 찾아, 입력 첫 줄에서 차원이 다르면 바로 멈추도록 바꿨습니다. 장비를 고객사에 넣기 전 구성과 구동을 검증하는 단계에서도 '돌아간다'와 '맞게 돌아간다'를 구분하겠습니다." |

접점 부족 / 쓰지 말 것:
- **부산 근무 동기** — 회사 쪽 사실(부산사무소, KNN타워)은 있으나 지원자 쪽 연고·행위 근거가 없다. 접점 부족. 사용자에게 직접 확인.
- **DR·스토리지 실무(LUN·RAID·SAN)** — 회사 사실(VSP One 액티브-액티브 DR, Block-Time Support "가상화 구성 및 LUN 변경")은 있으나 지원자 경험은 HDFS 복제 계수 2 수준. 동급 경험으로 쓰면 과장이 된다. "앞으로 배울 것" 문단에서만.
- **영어 능통** — OPIc IM2라 "능통" 근거 약함.
