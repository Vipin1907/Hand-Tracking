import cv2
import mediapipe as mp
drw=mp.solutions.drawing_utils
style=mp.solutions.drawing_styles
hand=mp.solutions.hands
 
cap=cv2.VideoCapture(0)

p=hand.Hands(static_image_mode=True,max_num_hands=3,min_detection_confidence=0.8)

while True:
    r,f=cap.read()
    f=cv2.flip(f,1)
    if r==True:
        img=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
        final=p.process(img)
        img=cv2.cvtColor(f,cv2.COLOR_RGB2BGR)
        if final.multi_hand_landmarks:
            for landmark in final.multi_hand_landmarks:
                 

                 drw.draw_landmarks(f,landmark,hand.HAND_CONNECTIONS)

        

        cv2.imshow("v",f)
        if cv2.waitKey(1) & 0xff==ord("v"):
            break
    else:
        break
cap.release()
cv2.destroyAllWindows()