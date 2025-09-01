import cv2
import mediapipe as mp
import numpy as np

mp_selfie_segmentation = mp.solutions.selfie_segmentation

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

with mp_selfie_segmentation.SelfieSegmentation(model_selection=1) as segmentation:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = segmentation.process(frame_rgb)

        mask = results.segmentation_mask
        condition = mask > 0.5

        bg_image = np.zeros(frame.shape, dtype=np.uint8)
        bg_image[:] = (0, 255, 0)  # Green background (change color if you want)

        output_frame = np.where(condition[..., None], frame, bg_image)

        cv2.imshow('Background Removed', output_frame)
        if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
            break

cap.release()
cv2.destroyAllWindows()
