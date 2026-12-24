from typing import Final

LIST_EXHIBITS_SUMMARY: Final = "전시 목록 및 필터 조회"

LIST_EXHIBITS_DESCRIPTION: Final = """
| 항목명 | 입력 데이터 | 설명 |
|---|---|---|
| **genreIds** | 3 | 장르 번호 (GET /keywords 응답에서 type이 GENRE인 keywordId) |
| **styleIds** | 12 | 스타일 번호 (GET /keywords 응답에서 type이 STYLE인 keywordId) |
| **region** | 서울 | 국내 지역 (서울, 경기, 충청, 강원, 전라, 경상, 제주) |
| **sido** | 부산 | 시도 (응답의 hall.sido 값. city와 함께 보내면 같은 이름의 구를 구분) |
| **city** | 마포구 | 시군구 (응답의 hall.city 값) |
| **startDate** | 2026-12-23 | 조회 시작일 |
| **endDate** | 2026-12-31 | 조회 종료일 |
| **keyword** | 모네 | 검색어 (전시명, 전시관명, 지역, 시군구, 장르, 스타일) |
| **sort** | LATEST | 정렬 (POPULAR: 인기순, LATEST: 최신순, ENDING_SOON: 마감순) |
| **size** | 20 | 한 번에 가져올 전시 수 (1~20) |
| **cursor** | - | 다음 페이지 조회용 값 (이전 응답의 nextCursor) |

genreIds, styleIds, region, sido, city는 여러 개를 보낼 수 있습니다. (예: genreIds=3&genreIds=9)
"""
