# AuroraPark

AI 애플리케이션에서 도구의 출력을 어떻게 검증하고, 사람의 승인을 어느 단계에 둘지에 관심이 있습니다. 백엔드에서는 기능을 변경하는 권한과 실행 시점에 그 기능을 평가하는 경로를 구분해 설계했습니다.

- **Feature Flag API** · Node.js와 TypeScript로 플래그 변경, 단건·일괄 평가, 변경 이력 조회를 구현했습니다. 관리 서비스와 모의 런타임이 각각 이 API를 어떻게 사용하는지 살펴볼 수 있습니다. [코드와 실행 방법](https://github.com/AuroraPark/feature-flag-api)
- **Job Agent Lab** · 합성 공고의 요건을 원문 줄 번호와 함께 추출하고 합성 이력서의 기술 근거와 대조하는 로컬 실험입니다. 규칙 기반 분석 결과를 승인·수정·취소하는 흐름과, 제목 없는 공고에서 요건을 놓치는 경우를 평가했습니다.
- **JellyDiary** · React와 TypeScript로 만든 팀 다이어리 프로젝트입니다. 화면별 컴포넌트 구성과 TanStack Query를 이용한 서버 상태 관리를 확인할 수 있습니다. [협업 저장소](https://github.com/AuroraPark/JellyDiary_FE)

별도 샘플로 3D 관제 화면을 볼 수 있습니다. [3D 관제 데모](https://facade-ops-demo.vercel.app/)
