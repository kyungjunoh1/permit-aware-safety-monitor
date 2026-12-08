# Permit-Aware Safety Agent

작업허가 연동 AI 안전관제 + 자동 보고서 (7일 개인 프로젝트)

- 영상 → YOLO(사람·PPE) → 위험구역 판정 → 작업허가 확인 → 이벤트 저장 → LLM 보고서 초안
- 개발 일지: `docs/daily-log/`

## 실행 (D1)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python ai\detect.py            # 웹캠
python ai\detect.py video.mp4  # 영상 파일
```
