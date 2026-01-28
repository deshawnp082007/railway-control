import cv2
import time
import requests
from ultralytics import YOLO

# Load AI model
model = YOLO("yolov8n.pt")

# Camera input (0 = webcam or RTSP CCTV URL)
cap = cv2.VideoCapture(0)

# Dictionary to store detection time
person_timer = {}

# Alert trigger time (2 minutes)
ALERT_TIME = 120

# Backend API
ALERT_API = "http://127.0.0.1:5000/alert"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])

            # Person detection (class 0)
            if cls == 0:
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                person_id = f"{x1}_{y1}"

                if person_id not in person_timer:
                    person_timer[person_id] = time.time()

                elapsed = time.time() - person_timer[person_id]

                cv2.rectangle(frame, (x1,y1), (x2,y2), (0,0,255), 2)

                cv2.putText(frame, f"Time: {int(elapsed)} sec",
                            (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                            (0,255,255), 2)

                if elapsed > ALERT_TIME:
                    data = {
                        "alert": "Suspicious Person Detected on Track",
                        "duration": int(elapsed)
                    }

                    try:
                        requests.post(ALERT_API, json=data)
                        print("🚨 ALERT SENT")
                    except:
                        print("❌ Server not running")

                    person_timer[person_id] = time.time()

    cv2.imshow("AI Railway Safety System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()