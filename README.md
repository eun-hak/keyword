# Keyword Automation Tool

Google Ads API 기반 키워드 아이디어 조회 및 필터링 내부 도구

## 프로젝트 구조

```
backend/          FastAPI 백엔드
  app/
    core/         설정, 로깅
    api/routes/   엔드포인트 (health, google_ads, keywords)
    services/     비즈니스 로직
    schemas/      Pydantic 모델
    exceptions/   커스텀 예외
    utils/        enum, 상수
  tests/          pytest 테스트
frontend/         React + Vite + TypeScript
  src/
    api/          axios 클라이언트
    components/   UI 컴포넌트
    pages/        페이지
    types/        타입 정의
```

## 사전 준비

- Python 3.12+
- Node.js 18+
- Google Ads API 자격 증명 (developer token, OAuth client, refresh token)

## 백엔드 실행

```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 의존성 설치
pip install -r requirements.txt

# 환경변수 설정
# .env.example을 .env로 복사 후 실제 값 입력
copy .env.example .env

# 서버 실행
python -m app.main
```

서버가 `http://localhost:8000`에서 시작됩니다.

## 프론트엔드 실행

```bash
cd frontend
npm install
npm run dev
```

`http://localhost:5173`에서 UI가 실행됩니다.

## API 엔드포인트

| Method | Path | 설명 |
|--------|------|------|
| GET | `/health` | 헬스 체크 |
| GET | `/google-ads/test` | Google Ads 연결 테스트 |
| POST | `/keywords/ideas` | 키워드 아이디어 조회 (필터 없음) |
| POST | `/keywords/filter` | 서버 필터링만 수행 |
| POST | `/keywords/search` | 조회 + 필터 통합 |

## 테스트 순서 (수동)

1. 백엔드 서버 실행
2. `GET /health` → `{"success": true, "message": "ok"}` 확인
3. `GET /google-ads/test` → Google Ads 연결 성공 확인
4. 프론트엔드 실행
5. UI에서 시드 키워드 입력 → 검색 → 결과 테이블 확인

## 자동 테스트

```bash
cd backend
pip install pytest
pytest tests/ -v
```

## 환경변수 목록

| 변수 | 필수 | 설명 |
|------|------|------|
| `GOOGLE_ADS_DEVELOPER_TOKEN` | O | Google Ads 개발자 토큰 |
| `GOOGLE_ADS_CLIENT_ID` | O | OAuth Client ID |
| `GOOGLE_ADS_CLIENT_SECRET` | O | OAuth Client Secret |
| `GOOGLE_ADS_REFRESH_TOKEN` | O | OAuth Refresh Token |
| `GOOGLE_ADS_CUSTOMER_ID` | O | Google Ads 고객 ID (하이픈 포함/미포함 모두 가능) |
| `GOOGLE_ADS_LOGIN_CUSTOMER_ID` | X | MCC 계정 ID (없으면 생략) |
| `GOOGLE_ADS_USE_PROTO_PLUS` | X | proto-plus 사용 여부 (기본: true) |
| `APP_ENV` | X | 실행 환경 (기본: local) |
| `APP_HOST` | X | 서버 호스트 (기본: 0.0.0.0) |
| `APP_PORT` | X | 서버 포트 (기본: 8000) |
| `FRONTEND_ORIGIN` | X | CORS 허용 origin (기본: http://localhost:5173) |

## 향후 확장 아이디어

- Historical metrics 별도 조회
- 키워드 점수화 (scoring)
- 브랜드 사전 관리 UI
- PostgreSQL DB 저장
- 검색 이력 관리
- 배치 스케줄러
- CSV 내보내기
- 키워드 그룹핑
- 콘텐츠 제목 후보 생성
