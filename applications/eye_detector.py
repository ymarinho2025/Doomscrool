import cv2


def get_eye_landmarks(face_landmarks):
    left = [face_landmarks[145], face_landmarks[159]]
    right = [face_landmarks[374], face_landmarks[386]]
    return left, right


def get_eye_centers(left, right, width, height):
    lx = int((left[0].x + left[1].x) / 2 * width)
    ly = int((left[0].y + left[1].y) / 2 * height)

    rx = int((right[0].x + right[1].x) / 2 * width)
    ry = int((right[0].y + right[1].y) / 2 * height)

    return lx, ly, rx, ry


def draw_eye_boxes(frame, lx, ly, rx, ry, box_size):
    cv2.rectangle(
        frame,
        (lx - box_size, ly - box_size),
        (lx + box_size, ly + box_size),
        (10, 255, 0),
        2,
    )

    cv2.rectangle(
        frame,
        (rx - box_size, ry - box_size),
        (rx + box_size, ry + box_size),
        (10, 255, 0),
        2,
    )


def are_eyes_closed(left, right, threshold):
    left_closed = abs(left[0].y - left[1].y) < threshold
    right_closed = abs(right[0].y - right[1].y) < threshold
    return left_closed and right_closed