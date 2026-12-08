import sys
import time

from ultralytics import YOLO

# 1) 입력 소스: 인자가 없으면 웹캠(0), 있으면 영상/이미지 경로
source = sys.argv[1] if len(sys.argv) > 1 else "0"
if source.isdigit():
    source = int(source)

# 2) 모델 로드: 처음 실행 시 yolo26n.pt 자동 다운로드
model = YOLO("yolo26n.pt")

# 3) 추론: stream=True로 프레임 단위 처리, show=True로 결과 창 표시
prev = time.time()
for result in model.predict(source=source, stream=True, show=True, device="cpu", conf=0.4):
    # 4) 사람(COCO 클래스 0) 수와 FPS 출력
    person_count = sum(1 for c in result.boxes.cls.tolist() if int(c) == 0)
    now = time.time()
    fps = 1 / (now - prev)
    prev = now
    print(f"사람: {person_count}명 | FPS: {fps:.1f}")
