import cv2
import numpy as np
import hand_tracking as ht
import time
import pyautogui

##########################
w_cam, h_cam = 640, 480
frame_r = 100 # Frame Reduction (Region of interest for mouse movement)
smoothening = 7
##########################

p_time = 0
ploc_x, ploc_y = 0, 0
cloc_x, cloc_y = 0, 0

cap = cv2.VideoCapture(0)
cap.set(3, w_cam)
cap.set(4, h_cam)
detector = ht.HandDetector(max_hands=1)
w_scr, h_scr = pyautogui.size()
# print(w_scr, h_scr)

while True:
    # 1. Find hand Landmarks
    success, img = cap.read()
    if not success:
        break
    img = detector.find_hands(img)
    lm_list = detector.find_position(img)
    
    # 2. Get the tip of the index and middle fingers
    if len(lm_list) != 0:
        x1, y1 = lm_list[8][1:] # Index
        x2, y2 = lm_list[12][1:] # Middle
        
        # 3. Check which fingers are up
        fingers = detector.fingers_up()
        # print(fingers)
        
        cv2.rectangle(img, (frame_r, frame_r), (w_cam - frame_r, h_cam - frame_r), (255, 0, 255), 2)
        
        # 4. Only Index Finger : Moving Mode
        if fingers[1] == 1 and fingers[2] == 0:
            # 5. Convert Coordinates
            x3 = np.interp(x1, (frame_r, w_cam - frame_r), (0, w_scr))
            y3 = np.interp(y1, (frame_r, h_cam - frame_r), (0, h_scr))
            
            # 6. Smoothen Values
            cloc_x = ploc_x + (x3 - ploc_x) / smoothening
            cloc_y = ploc_y + (y3 - ploc_y) / smoothening
            
            # 7. Move Mouse
            pyautogui.moveTo(w_scr - cloc_x, cloc_y)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            ploc_x, ploc_y = cloc_x, cloc_y
            
        # 8. Both Index and Middle fingers are up : Clicking Mode
        if fingers[1] == 1 and fingers[2] == 1:
            # 9. Find distance between fingers
            length = np.hypot(x2 - x1, y2 - y1)
            # print(length)
            
            # 10. Click mouse if distance short
            if length < 40:
                cv2.circle(img, (x1, y1), 15, (0, 255, 0), cv2.FILLED)
                pyautogui.click()
                time.sleep(0.1) # Small delay to avoid double clicks
                
    # 11. Frame Rate
    c_time = time.time()
    fps = 1 / (c_time - p_time)
    p_time = c_time
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)
    
    # 12. Display
    cv2.imshow("Virtual Mouse", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
