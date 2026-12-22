import cv2

CAMERA_INDEX = 0
FACE_FINDER_PATH = "face_detection_yunet_2026may.onnx"
camera_capture = cv2.VideoCapture(CAMERA_INDEX)

face_detection = cv2.FaceDetectorYN.create(FACE_FINDER_PATH,"", (640,480), 0.75)

while True:
    working, frame = camera_capture.read()
    if not working:
        print("ERROR: Camera Malfunction")
        break
    height,width,_ = frame.shape
    face_detection.setInputSize((width,height)) 
    _, face_table = face_detection.detect(frame)
    cv2.imshow("Webcam", frame)
    pressed = cv2.waitKey(1) & 0xFF
    if pressed == ord("q"):
        break
camera_capture.release()
cv2.destroyAllWindows()

