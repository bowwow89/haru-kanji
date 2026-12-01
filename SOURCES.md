# 하루한자 공개 자료와 갱신 방법

2026-12-01 갱신. 한자 2,136자의 학습 카드에 필요한 사전 필드만 사용한다. 학습 단어·일본어 예문·가나·한국어 번역은 하루한자 작성 자료다. N4 문장 연습의 40개 문장과 번역도 이 연습을 위해 작성했다.

## 사전과 급수표

- 독음과 획수는 James William Breen 및 Electronic Dictionary Research and Development Group의 [KANJIDIC2](https://www.edrdg.org/wiki/KANJIDIC_Project.html) 자료를 가공했다. [공식 XML gzip](https://www.edrdg.org/kanjidic/kanjidic2.xml.gz), file_version 4, database_version 2026-335, 생성일 2026-12-01. gzip SHA-256 `7f30ebde0d0708f9f970495dcd41051e994c36b3c6debc55c7c4727db9bd332a`.
- 구성 요소는 Michael Raine, James Breen 및 EDRDG의 [KRADFILE](https://www.edrdg.org/krad/kradinf.html)에서 가져왔다. [공식 gzip](https://www.edrdg.org/pub/Nihongo/kradfile.gz), 2026-12-01 수신. 별도 릴리스 번호 미확인. gzip SHA-256 `0c5487c1de77e36ffb5bde652f469f2de9c52efc8320137c115506f3500e9c5f`.
- 급수는 [bagustris/kanji-data](https://github.com/bagustris/kanji-data/tree/af4665517f8831abdafdab7c20b77c455cfa61f9/kanji)의 kanji_n1.csv ~ kanji_n5.csv에서 한자 열만 사용한 학습용 분류다. 현재 앱에 든 급수 소속 전체를 이 커밋의 각 CSV와 대조했다. 최초 가져온 커밋은 미확인이다. [상류 CREDITS](https://github.com/bagustris/kanji-data/blob/af4665517f8831abdafdab7c20b77c455cfa61f9/CREDITS.md)
- 이전 카드 제작에 사용한 [JSON 변환 자료](https://github.com/davidluzgouveia/kanji-data/tree/00fd7079c3890f430759536f91aa5e854ec0ca4f)의 최초 반입 판본은 미확인이다. 현재 독음·획수는 위 공식 XML에서 다시 산출했다.
- 사전 자료와 해당 가공본, 급수표는 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 조건으로 제공한다. 출처, 저작권, 라이선스 링크, 가공 사실을 보존하고 이들 자료를 다시 가공해 배포할 때 동일조건을 적용한다. [EDRDG 일반 이용 조건 §3–4](https://www.edrdg.org/edrdg/licence.html)

## 정기 갱신

매월 1회 및 새 배포 전에 관리자가 다음 절차로 갱신한다. 월별 대조 결과와 입력의 해시·판본을 이 문서에 기록한다. 자동 실행 일정은 설정하지 않았다.

1. 공식 두 gzip을 받아 SHA-256과 XML header를 기록한다. index.html의 내장 데이터는 atob 안의 Base64를 디코딩한 뒤 raw DEFLATE를 풀면 UTF-8 JSON 배열이 된다.
2. 카드 kanji를 XML character/literal에 연결한다. reading_meaning/rmgroup/reading에서 r_type이 ja_on 또는 ja_kun인 값만 원래 순서로 선택한다. 붙임표를 제거하고 마침표 뒤의 오쿠리가나를 괄호로 표시한다. 중복을 제거한 뒤 세미콜론으로 연결해 onyomi와 kunyomi를 만든다. misc/stroke_count의 첫 값을 shape의 첫 획수에 반영한다.
3. KRADFILE을 EUC-JP로 읽고 주석의 U+ 대응표로 구성 요소 표기를 바꾼다. 기존 구성 요소형 설명의 글자에 한해 해당 행의 앞 네 요소까지 원래 순서로 표시한다. 원본 행이 없으면 요소를 추측하지 않는다. 별도로 작성된 글자 모양 설명은 보존한다.
4. 2,136자 전체와 급수표 소속을 대조하고 카드·예문·식별자·학습 저장 형식의 의도치 않은 차이를 검사한다. UTF-8 JSON을 raw DEFLATE 후 Base64로 다시 내장하고 압축 해제 버퍼를 정확한 바이트 수로 갱신한다. 카드, 급수 시험, 복습, 필기와 한자 검색을 브라우저에서 검증하고 나서 공개한다.

이번 공식 XML 대조로 음독 9개 카드, 훈독 36개 카드, 획수 3개 카드의 표기가 바뀌었다. 구성 요소형 설명 2,047개가 공식 KRADFILE에서 재현됐다. 剝은 같은 표기의 원본 행이 없어 구성 요소를 생략했다.

## 획순

내장 26자와 외부 획순은 [KanjiVG r20260714](https://github.com/KanjiVG/kanjivg/tree/r20260714/kanji)에서 제공한다. Copyright (C) 2009/2010/2011 Ulrich Apel (내장 26개 SVG의 원문). Ulrich Apel 외 기여자. [프로젝트](https://kanjivg.tagaini.net/) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

내장 목록은 一二三十日目口人八大天木本土上下中小川山月火白子千会. 각 글자의 유니코드를 소문자 5자리 16진수로 표기한 kanji/NNNNN.svg에서 id가 -s와 숫자로 끝나는 path의 d를 문서 순서로 추출했다. 그룹과 주석을 생략했으며 좌표와 획 순서는 보존했다. 외부 SVG도 같은 방식으로 표시한다. 배포 시 이 출처·가공 고지와 동일조건을 보존한다. 이전 내장 경로의 출처나 권리는 확인되지 않았으며 이 고지는 새로 가져온 경로에 적용된다.

태그 변경 시 26개 원본 저작권 표시와 경로 수·순서를 다시 대조하고 온라인 태그와 캐시 키를 함께 바꾼다. 오프라인 一·日·白과 역방향, 힌트, 실패 시 윤곽을 확인한다.

## 기타 실행 자산

압축 해제 코드는 Devon Govett의 tiny-inflate 1.0.3과 일치하며 MIT 고지를 HTML에 포함한다. 글꼴은 기기 설치 글꼴을 사용하고 음성은 Web Speech 합성을 사용한다. 녹음 파일은 포함하지 않는다.
