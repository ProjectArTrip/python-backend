from typing import Final

LIST_KEYWORD_SUMMARY: Final = "키워드 목록"

LIST_KEYWORD_DESCRIPTION: Final = """
키워드 목록 조회(스타일, 장르)

| 응답 항목 | 예시 | 설명 |
|---|---|---|
| **keywordId** | 3 | 키워드 번호. 전시 목록의 genreIds, styleIds에 사용 |
| **name** | 사진 | 화면에 보여줄 이름 |
| **type** | GENRE | 종류 (GENRE: 장르, STYLE: 스타일) |

키워드는 바뀔 수 있습니다.
"""
