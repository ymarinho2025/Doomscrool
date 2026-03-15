import cv2
import mediapipe as mp
import time

from applications.config import TIMER, EYE_CLOSED_THRESHOLD, EYE_BOX_SIZE, VIDEO_PATH
from applications.video_utils import play_video, close_video
from applications.ui_utils import draw_warning
# Funções responsáveis pela lógica de detecção dos olhos
from applications.eye_detector import (
    get_eye_landmarks,   # pega os pontos das pálpebras
    get_eye_centers,     # calcula o centro dos olhos
    draw_eye_boxes,      # desenha caixas nos olhos
    are_eyes_closed,     # verifica se olhos estão fechados
)

def main():
    if not VIDEO_PATH.exists():
        print("Could not open skyrim-skeleton.mp4")
        return
    
    # Cria o detector de rosto do MediaPipe
    # refine_landmarks melhora a precisão dos olhos e íris
    face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)


    cam = cv2.VideoCapture(0)

    if not cam.isOpened():
        print("Could not open webcam")
        return

    eyes_closed_start = None
    video_playing = False

    while True:
        # Captura um frame da webcam
        ret, frame = cam.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)
        height, width, _ = frame.shape

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = face_mesh.process(rgb_frame)
        face_landmarks_list = result.multi_face_landmarks

        current_time = time.time()

        if face_landmarks_list:
            face_landmarks = face_landmarks_list[0].landmark

            left, right = get_eye_landmarks(face_landmarks)
            # Calcula o centro aproximado de cada olho
            lx, ly, rx, ry = get_eye_centers(left, right, width, height)

            draw_eye_boxes(frame, lx, ly, rx, ry, EYE_BOX_SIZE)

            eyes_closed = are_eyes_closed(left, right, EYE_CLOSED_THRESHOLD)

            if eyes_closed:
                if eyes_closed_start is None:
                    eyes_closed_start = current_time

                if (current_time - eyes_closed_start) >= TIMER:
                    if not video_playing:
                        play_video(VIDEO_PATH)
                        video_playing = True
            else:
                eyes_closed_start = None

                if video_playing:
                    close_video()
                    video_playing = False
        else:
            eyes_closed_start = None

            if video_playing:
                close_video()
                video_playing = False

        if video_playing:
            draw_warning(frame, "eyes closed alarm")

        cv2.imshow("lock in", frame)

        if cv2.waitKey(1) == 27:
            break

    if video_playing:
        close_video()

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()