import cv2
import numpy as np


# Use an alternative Haar Cascade
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_alt2.xml"

face_cascade = cv2.CascadeClassifier(cascade_path)


def detect_faces(image):

    # Convert PIL image to NumPy
    image = np.array(image)

    # RGB -> BGR
    image_bgr = cv2.cvtColor(
        image,
        cv2.COLOR_RGB2BGR
    )

    # Grayscale
    gray = cv2.cvtColor(
        image_bgr,
        cv2.COLOR_BGR2GRAY
    )

    # Improve contrast
    gray = cv2.equalizeHist(gray)

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.15,
        minNeighbors=10,
        minSize=(70, 70)
    )

    # Remove overlapping duplicate detections
    final_faces = []

    for face in faces:

        x, y, w, h = face

        duplicate = False

        for fx, fy, fw, fh in final_faces:

            # Calculate centers
            center_x = x + w // 2
            center_y = y + h // 2

            final_center_x = fx + fw // 2
            final_center_y = fy + fh // 2

            # Distance between centers
            distance = (
                (center_x - final_center_x) ** 2
                + (center_y - final_center_y) ** 2
            ) ** 0.5

            # Consider it a duplicate if boxes overlap strongly
            if distance < min(w, h) * 0.5:
                duplicate = True
                break

        if not duplicate:
            final_faces.append(
                (x, y, w, h)
            )

    # Draw final detections
    for index, (x, y, w, h) in enumerate(
        final_faces,
        start=1
    ):

        cv2.rectangle(
            image_bgr,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            3
        )

        cv2.putText(
            image_bgr,
            f"Face {index}",
            (x, max(y - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # BGR -> RGB
    output = cv2.cvtColor(
        image_bgr,
        cv2.COLOR_BGR2RGB
    )

    return output, len(final_faces)