# camera_basic.py - openCV camera preview
import cv2

def show_camera(device=0):
    cap = cv2.VideoCapture(device)
    if not cap.isOpened():
        print('Camera not available')
        return
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow('Camera', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    show_camera()
