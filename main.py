import cv2
import mediapipe as mp
mp_hands=mp.solutions.hands
mp_drawing=mp.solutions.drawing_utils
webcam = cv2.VideoCapture(0)
hands = mp_hands.Hands()
while webcam.isOpened():
    succss, img = webcam.read()
    img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    results = hands.process(img)
    img = cv2.cvtColor(img,cv2.COLOR_RGB2BGR)
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(img, hand_landmarks,connections=mp_hands.HAND_CONNECTIONS)
    cv2.imshow('NaQuackes',img)
    if cv2.waitKey(5) & 0xff == ord("q"):
        break
webcam.release()
cv2.destroyAllWindows()
