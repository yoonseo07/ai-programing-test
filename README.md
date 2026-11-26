# 성적 CSV 읽기와 테스트

## ① 무엇을 하나요

이름과 점수가 적힌 CSV를 읽어 유효한 성적 목록과 제외한 행의 기록을 돌려줍니다. 제외 기록에는 줄 번호, 행 내용, 이유가 들어갑니다.

## ② 왜 만들었나요

배포 파일에는 김하나의 88점과 91점이 모두 들어 있습니다. 이름만 보고 중복을 지우면 유효한 점수가 사라집니다. 두 성적은 모두 남기고, 105점이나 빈 점수처럼 다시 확인할 행만 따로 모으도록 했습니다.

## ③ 어떻게 쓰나요

Python 3.12에서 확인했습니다. 이 파일이 있는 폴더에서 아래 명령을 실행합니다.

```sh
python -m pip install pytest pytest-cov
python load_scores.py scores.csv
```

예제에서는 유효한 성적 5개와 제외한 행 5개가 출력됩니다. 다른 파일을 사용할 때는 `scores.csv`를 해당 경로로 바꿉니다. CSV 첫 줄은 `name,score`이며 이름 안의 쉼표는 `"최,네번",77`처럼 큰따옴표로 묶습니다.

## ④ 어떻게 테스트하나요

기존 테스트의 통과 여부와 줄 커버리지를 확인합니다.

```sh
python -m pytest -q test_load_scores.py --cov=load_scores --cov-report=term-missing
```

![기존 테스트의 실제 실행 출력. 13건 통과, 실행문 45개 중 45개 실행.](pytest_result.png)

AI 응답으로 받은 세 파일은 각각 실행합니다.

```sh
python -m pytest -q test_ai_A.py --cov=load_scores --cov-report=term-missing
python -m pytest -q test_ai_B.py --cov=load_scores --cov-report=term-missing
python -m pytest -q test_ai_bug.py
```

| 실험 | 실행 결과 | 확인한 내용 |
| --- | --- | --- |
| A · 코드 제공 | 14건 통과 | 빈 점수 등 제외 사유의 문구까지 비교합니다. |
| B · 명세 제공 | 13건 통과, 1건 실패 | 입력 행 `"이,름",oops`를 제외 기록에 남길 때 큰따옴표가 사라집니다. |
| 함정 · 최고점 함수 | 7건 통과, 2건 실패 | 마지막 점수가 가장 큰 두 입력에서 최댓값을 놓칩니다. |

세 실험과 기존 테스트를 한꺼번에 실행하는 명령은 `python -m pytest -q`입니다. 배포본과 생성된 테스트를 그대로 사용했을 때의 결과는 성공 47건, 실패 3건입니다.

## ⑤ 파일 구성

| 파일 | 하는 일 |
| --- | --- |
| `load_scores.py` | 수업에서 배포한 성적 CSV 읽기 함수와 출력 코드 |
| `scores.csv`, `empty.csv`, `weird.csv` | 일반 성적, 헤더만 있는 파일, 잘못된 값이 섞인 파일 |
| `test_load_scores.py` | 정상·예외·경계값과 출력 동작을 확인하는 기존 테스트 |
| `test_ai_A.py`, `test_ai_B.py` | 코드 또는 명세를 제공해 받은 AI 테스트 원본 |
| `bug3_logic.py`, `test_ai_bug.py` | 수업의 함정 함수와 최고점 오류를 확인하는 AI 테스트 |
| `pytest_result.png` | 기존 테스트 통과 및 커버리지 출력 |
| `.gitignore`, `LICENSE` | 임시 파일 제외 규칙과 MIT 라이선스 |

## ⑥ 만든 사람과 AI 사용 범위

정윤서 (2026100596). 성적 처리 함수와 예제 데이터는 수업 배포본을 사용했습니다. ChatGPT의 도움으로 기존 테스트와 A·B 결과를 대조하고, 함정 실험과 문서를 정리했습니다. A, B, 함정은 각각 새 대화에서 받은 코드를 그대로 실행했습니다. 판정할 때는 명세에 적힌 원본 행 보존 기준과 입력 목록에서 직접 구한 최댓값을 사용했습니다.

## 라이선스

MIT License. 전문은 [LICENSE](LICENSE)에 있습니다.
