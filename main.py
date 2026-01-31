import cv2
import numpy as np
import mediapipe as mp
import pyautogui
import time
import math

# --- 1. CONFIGURATION ---
wCam, hCam = 640, 480       # Camera Resolution
frameR = 100                # Frame Reduction (Virtual Box)
smoothening = 5             # Smoothing Factor
click_threshold = 40        # Threshold for clicks
drag_threshold = 40         # Threshold for merging fingers (Drag)

# --- 2. SETUP ---
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

wScr, hScr = pyautogui.size()
plocX, plocY = 0, 0
clocX, clocY = 0, 0
pTime=0

# Track drag state to prevent spamming mouseDown/Up
drag_active = False 

print("AI Mouse Enhanced: Move (Index), Left Click (Index+Thumb), Right Click (Middle+Thumb), Drag (Index+Middle).")

def get_fingers_up(lmList, tipIds):
    # Returns a list like [0, 1, 0, 0, 0] (Index is up)
    fingers = []
    
    # Thumb (Logic is different: x-axis check for side movement)
    # Using simple check: is tip to the right of the knuckle? (Right hand specific)
    # For universal use, we skip thumb in the "up" check or use simpler logic
    if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]: 
        fingers.append(1)
    else:
        fingers.append(0)

    # 4 Fingers
    for id in range(1, 5):
        if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]: # y-axis check
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers

while True:
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)
    
    cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)
    
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lmList = []
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])
            
            if len(lmList) != 0:
                # Landmark IDs
                # 4=Thumb, 8=Index, 12=Middle
                x1, y1 = lmList[8][1:]   # Index Tip
                x2, y2 = lmList[12][1:]  # Middle Tip
                xThumb, yThumb = lmList[4][1:] # Thumb Tip

                # Check which fingers are up
                tipIds = [4, 8, 12, 16, 20]
                fingers = get_fingers_up(lmList, tipIds)
                
                # --- MOUSE MOVEMENT (Index Finger Up) ---
                # Only move if Index is up (fingers[1]==1)
                if fingers[1] == 1:
                    # Convert Coordinates
                    x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                    y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
                    
                    # Smoothing
                    clocX = plocX + (x3 - plocX) / smoothening
                    clocY = plocY + (y3 - plocY) / smoothening
                    
                    try:
                        pyautogui.moveTo(clocX, clocY)
                    except:
                        pass
                    plocX, plocY = clocX, clocY

                # --- MODE 1: LEFT CLICK (Index + Thumb Pinch) ---
                dist_left = math.hypot(xThumb - x1, yThumb - y1)
                if dist_left < click_threshold:
                    cv2.circle(img, (x1, y1), 15, (0, 255, 0), cv2.FILLED)
                    pyautogui.click()
                    time.sleep(0.2) # Debounce to prevent double clicks

                # --- MODE 2: RIGHT CLICK (Middle + Thumb Pinch) ---
                dist_right = math.hypot(xThumb - x2, yThumb - y2)
                if dist_right < click_threshold:
                    cv2.circle(img, (x2, y2), 15, (0, 0, 255), cv2.FILLED) # Red Color
                    pyautogui.rightClick()
                    time.sleep(0.2)

                # --- MODE 3: DRAG & DROP (Index + Middle Up & Together) ---
                # Both Index and Middle must be UP
                if fingers[1] == 1 and fingers[2] == 1:
                    dist_drag = math.hypot(x2 - x1, y2 - y1)
                    
                    # Visual feedback: Draw line between fingers
                    cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 2)

                    if dist_drag < drag_threshold:
                        # Fingers are together -> Holding Mode
                        if not drag_active:
                            pyautogui.mouseDown()
                            drag_active = True
                            print("Dragging...")
                        
                        cv2.circle(img, (x1, y1), 15, (0, 255, 255), cv2.FILLED) # Yellow

                    else:
                        # Fingers are apart -> Release Mode
                        if drag_active:
                            pyautogui.mouseUp()
                            drag_active = False
                            print("Dropped.")

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

    # Frame Rate
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) != 0 else 0
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

    cv2.imshow("AI Mouse Enhanced", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()