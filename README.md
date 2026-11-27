# 🌰 쿠리만쥬 올인원 메모지

우동 먹는 쿠리만쥬 일러스트를 그대로 누끼 떠서 만든 **윈도우 데스크톱 메모 위젯**입니다.
창 상단 이름은 `kurimanju memo`, 서브 타이틀은 `KURIMANJU · ALL IN ONE` 이고
메모 · 할 일 · 캘린더 · 디데이 네 가지 모드를 한 창에서 씁니다.

![메모 모드](preview_memo_mode.png)

## ✨ 기능

| 구분 | 내용 |
| --- | --- |
| 창 | 프레임리스 · 둥근 모서리 · 반투명, 헤더 드래그 이동, 우하단 그립으로 크기 조절, 접기(롤업) |
| 헤더 | 쿠리만쥬 아이콘 · `kurimanju memo`(더블클릭 이름 변경) · 📌 항상 위 고정 · 투명도 슬라이더(60~100%) · 새 메모(+) · 접기 · 닫기(트레이로) |
| 메모 | 자유 입력, 글자 크기 조절(A-/A+), 테마 2종(모카 토스트 / 스노우화이트), 복사·붙여넣기 |
| 할 일 | 항목 추가·삭제, 체크하면 취소선, 상단에 `3 / 5 완료` 진행률 바 |
| 캘린더 | 월간 달력(일요일 시작) · 이전/다음 달 이동 · `오늘` 버튼 · 오늘 날짜 강조 · 토/일 색 구분 · 날짜를 누르면 아래에 그 날의 메모를 쓰고 자동 저장 · 메모가 있는 날은 칸 오른쪽 아래에 작은 **하트** 포인트 |
| 디데이 | D-Day 자동 계산(D-12 / D-DAY / D+3), 날짜·시간 알림, 시간이 되면 쿠리만쥬 알림 팝업 |
| 저장 | `%APPDATA%\KurimanjuMemo\data.json` — 입력은 750ms 디바운스, 구조 변경·드래그·테마 변경은 즉시 저장 |
| 트레이 | 아이콘 더블클릭으로 복원, 우클릭 메뉴(열기 / 새 메모 / 종료), 닫아도 트레이에 남음 |
| 다중 창 | `+` 버튼으로 메모 창을 여러 개 띄우고 각각 따로 저장 |

### 색상

| 테마 | 프레임 | 포인트 |
| --- | --- | --- |
| 모카 토스트 (기본) | 웜 그레이지 `#EAE2DC` · `#F4EFEA` + 순백 `#FFFFFF` 에디터 | 밤만쥬 다크브라운 `#6E473B` · 살구코랄 `#E07A5F` |
| 스노우화이트 | 순백 `#FFFFFF` · `#F6F2EF` | 밤만쥬 다크브라운 `#6E473B` · 살구코랄 `#E07A5F` |

- 텍스트 코코아 `#46312A`, 토요일 슬레이트 블루 `#8B9BAE`, 일요일 살구코랄 `#E07A5F`
- **누런 버터·아이보리 톤은 쓰지 않았습니다.** 원본 일러스트의 베이지 배경은 누끼로 모두 제거했습니다.

## 🖼 미리보기

| | |
| --- | --- |
| 기본 메모 모드 · 모카 토스트 | `preview_memo_mode.png` |
| 할 일 + 캘린더 모드 | `preview_checklist_mode.png` |
| 노트북 바탕화면에 띄운 모습 | `preview_desktop_feel.png` |

## 🚀 실행 (개발)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## 📦 윈도우 .exe 빌드

### 1) GitHub Actions (권장)
이 저장소를 GitHub에 올리면 `.github/workflows/build-exe.yml` 이 자동으로 빌드합니다.

- **main 브랜치에 push** → Actions Artifact `KurimanjuMemo-windows-x64` 에서 내려받기
- **`v1.0.0` 태그 push** 또는 **Actions 탭에서 Run workflow** → GitHub Release 에 `.exe` 첨부
- 릴리스에 붙는 최종 파일명은 한글 깨짐이 없는 **`KurimanjuMemo-windows-x64.exe`** 입니다.

```bat
pyinstaller --noconfirm --clean --onefile --windowed ^
  --icon=assets/app_icon.ico ^
  --add-data "assets;assets" ^
  --name "KurimanjuMemo" main.py
```

### 2) 내 PC에서 직접 빌드
```bat
pip install -r requirements.txt pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --icon=assets/app_icon.ico ^
  --add-data "assets;assets" --name "KurimanjuMemo" main.py
```

결과물: `dist\KurimanjuMemo.exe` (단일 실행 파일, Python 설치 불필요)

## 📁 구조

```
kurimanju-memo-app/
├─ main.py                      # 앱 전체 (PySide6, 단일 파일)
├─ requirements.txt
├─ README.md
├─ assets/
│  ├─ kurimanju_mascot.png      # 우동 먹는 쿠리만쥬 + 통나무 상 누끼 (투명 PNG)
│  ├─ kurimanju_icon.png        # 앱 아이콘 512px (동그란 화이트 배지)
│  ├─ kurimanju_icon_256.png    # 헤더 배지 · 알림 팝업용
│  ├─ app_icon.ico              # 윈도우 아이콘 (16~256)
│  └─ pattern/
│     ├─ tile.png               # 배경 패턴 타일 (밤·하트·잎)
│     ├─ chestnut.png / heart.png / dot.png
├─ tools/
│  ├─ cutout_character.py       # 일러스트 → 누끼 PNG / 아이콘 생성
│  ├─ draw_patterns.py          # 밤·하트·잎 패턴 생성
│  ├─ render_previews.py        # 실제 위젯을 offscreen 렌더해 미리보기 합성
│  └─ selftest.py               # 헤드리스 기능 셀프테스트
└─ .github/workflows/build-exe.yml
```

## 💾 저장 파일

```json
{
  "version": 1,
  "notes": [
    {
      "id": "a1b2c3d4e5",
      "title": "kurimanju memo",
      "geometry": [1200, 92, 404, 566],
      "opacity": 100,
      "always_on_top": true,
      "theme": "mocha",
      "tab": "cal",
      "memo": { "text": "…", "font_size": 13 },
      "todos": [{ "id": "t1", "text": "…", "done": false }],
      "ddays": [{ "id": "d1", "label": "…", "date": "2026-12-25", "alarm": "09:00", "notified": "" }],
      "calendar_notes": { "2026-11-27": "겨울 다이어리 마무리" },
      "cal_month": "2026-11",
      "cal_date": "2026-11-27"
    }
  ]
}
```

- 위치: `%APPDATA%\KurimanjuMemo\data.json`
- 앱을 지워도 메모는 남습니다. 초기화하려면 이 파일을 지우면 됩니다.

## ⌨️ 사용 팁
- 헤더를 잡고 끌면 창이 이동하고, 위치·크기·테마·탭이 모두 기억됩니다.
- 헤더의 **이름(`kurimanju memo`)을 더블클릭**하면 메모지 이름을 바꿀 수 있습니다.
- 핀 아이콘이 **브라운(채워짐)** 이면 항상 위, **회색(테두리)** 이면 일반 창입니다.
- 투명도 슬라이더는 60~100% (마우스 휠로도 조절).
- 캘린더 탭에서 날짜를 누르면 아래에 그 날 메모를 쓸 수 있고, 입력하는 대로 자동 저장됩니다. 메모를 모두 지우면 그 날 기록도 사라집니다.
- 닫기(×)는 종료가 아니라 트레이로 숨기기입니다. 완전히 끄려면 트레이 메뉴의 **종료**.

## 🧪 테스트

```bash
QT_QPA_PLATFORM=offscreen python3 tools/selftest.py
```

메모 · 할 일(취소선·진행률) · 캘린더(월 이동·날짜별 저장·하트 포인트) · 디데이(알림) · 테마 · 투명도 · 롤업 · 저장/복원 · 다중 창까지 헤드리스로 점검합니다.

## 📝 참고
- 캐릭터 이미지는 받은 일러스트 한 장에서 누끼 떠서 만들었습니다.
  다른 프로그램(.exe)에서 이미지를 추출하지 않았습니다.
- 배경 패턴의 밤·하트·잎은 `tools/draw_patterns.py` 로 직접 그렸습니다.
- 개인용으로 만든 위젯입니다. 캐릭터 원저작권은 원 권리자에게 있습니다.
