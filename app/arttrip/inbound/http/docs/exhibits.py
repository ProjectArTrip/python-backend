from typing import Final

LIST_SIDOS_SUMMARY: Final = "시도 목록 조회"

LIST_EXHIBITS_SUMMARY: Final = "전시 목록 및 필터 조회"

LIST_EXHIBITS_DESCRIPTION: Final = """
| 항목명 | 입력 데이터 | 설명 |
|---|---|---|
| **genreIds** | 3 | 장르 번호 (GET /keywords 응답에서 type이 GENRE인 keywordId) |
| **styleIds** | 12 | 스타일 번호 (GET /keywords 응답에서 type이 STYLE인 keywordId) |
| **sido** | 부산광역시 | 시도 (GET /exhibits/sidos 응답의 sido 값) |
| **sigugun** | 청주시 | 시군구 (응답의 hall.sigugun 값. 시 이름만 보내면 그 시의 구를 모두 포함) |
| **startDate** | 2026-12-23 | 조회 시작일 |
| **endDate** | 2026-12-31 | 조회 종료일 |
| **keyword** | 모네 | 검색어 (전시명, 전시관명, 시도, 시군구, 장르, 스타일) |
| **sort** | LATEST | 정렬 (POPULAR: 인기순, LATEST: 최신순, ENDING_SOON: 마감순) |
| **size** | 20 | 한 번에 가져올 전시 수 (1~20) |
| **cursor** | - | 다음 페이지 조회용 값 (이전 응답의 nextCursor) |

genreIds, styleIds는 여러 개를 보낼 수 있습니다. (예: genreIds=3&genreIds=9)
"""
