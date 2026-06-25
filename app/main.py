import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)

detector = HandDetector(
    staticMode=False,
    maxHands=1,
    detectionCon=0.7
)

message = "SHOW GESTURE"
state = "HOME"

while True:

    # ---------------- HOME SCREEN ----------------
    if state == "HOME":

        img = cv2.imread("")

        # create blank image safely
        import numpy as np
        img = np.zeros((480, 640, 3), np.uint8)
        img[:] = (40, 40, 90)

        cv2.putText(img, "SIGNBRIDGE AI", (180, 200),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)

        cv2.putText(img, "Press S to Start", (190, 280),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("SignBridge AI", img)

        key = cv2.waitKey(1)

        if key == ord('s'):
            state = "RUN"

        if key == 27:
            break

    # ---------------- CAMERA SCREEN ----------------
    elif state == "RUN":

        success, img = cap.read()

        if not success:
            break

        img = cv2.flip(img, 1)

        hands, img = detector.findHands(img)

        if hands:
            hand = hands[0]
            fingers = detector.fingersUp(hand)

            if fingers == [1, 1, 1, 1, 1]:
                message = "HELLO"

            elif fingers == [0, 0, 0, 0, 0]:
                message = "NO"

            elif fingers == [0, 1, 0, 0, 0]:
                message = "HELP"

            elif fingers == [1, 0, 0, 0, 0]:
                message = "YES"

            elif fingers == [0, 1, 1, 0, 0]:
                message = "THANK YOU"

        # ---------------- UI ----------------
        overlay = img.copy()

        cv2.rectangle(overlay, (0, 0), (800, 120), (30, 30, 80), -1)
        img = cv2.addWeighted(overlay, 0.6, img, 0.4, 0)

        cv2.putText(img, "SIGNBRIDGE AI LIVE", (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        cv2.rectangle(img, (20, 140), (450, 220), (0, 255, 0), -1)

        cv2.putText(img, message, (40, 200),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)

        cv2.putText(img, "ESC: Exit | H: Home", (550, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        cv2.imshow("SignBridge AI", img)

        key = cv2.waitKey(1)

        if key == 27:
            break

        if key == ord('h'):
            state = "HOME"

cap.release()
cv2.destroyAllWindows()