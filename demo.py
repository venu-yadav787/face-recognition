import cv2


cam = cv2.VideoCapture(0)

# Check if camera opened successfully
if not cam.isOpened():
    print("Error: Could not open camera. Make sure a webcam is available and accessible.")
else:
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Error: Failed to grab frame.")
            break
        cv2_imshow(frame) # Use cv2_imshow instead of cv2.imshow

        if cv2.waitKey(1) == 27: # Press 'Esc' to exit
            break
    cam.release()
cv2.destroyAllWindows()