import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)

detector = HandDetector(
    staticMode=False,
    maxHands=1,
    detectionCon=0.7
)

message = "Show Gesture"

while True:
    success, img = cap.read()

    if not success:
        break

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

    cv2.putText(
        img,
        message,
        (30, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 255, 0),
        3
    )

    cv2.imshow("SignBridge AI", img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()