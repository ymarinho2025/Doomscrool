from pathlib import Path

# Tempo mínimo com os olhos fechados para abrir o vídeo
TIMER = 0.2

# Limite para considerar o olho fechado
EYE_CLOSED_THRESHOLD = 0.010

# Tamanho da caixa verde dos olhos
EYE_BOX_SIZE = 18

# Caminho do vídeo
VIDEO_PATH = Path("./assets/skyrim-skeleton.mp4").resolve()