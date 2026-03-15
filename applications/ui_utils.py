import cv2


def draw_warning(frame, text="lock in twin"):
    # Obtém a altura (h) e largura (w) da imagem
    h, w = frame.shape[:2]
    box_w, box_h = 500, 70
    
    # Calcula a posição horizontal para centralizar a caixa na tel
    x1 = (w - box_w) // 2
    
    # Distância da caixa em relação ao topo da tela
    y1 = 24

    # Calcula o canto inferior direito da caixa
    x2 = x1 + box_w
    y2 = y1 + box_h
    
    # Cria uma cópia da imagem para desenhar transparência
    overlay = frame.copy()
    
    # Desenha um retângulo preenchido na cópia da imagem
    # cor (BGR): (15, 0, 15) -> roxo escuro
    # -1 significa preenchido
    cv2.rectangle(overlay, (x1, y1), (x2, y2), (15, 0, 15), -1)
    cv2.addWeighted(overlay, 0.55, frame, 0.45, 0, frame)
    cv2.rectangle(frame, (x1 - 2, y1 - 2), (x2 + 2, y2 + 2), (80, 255, 160), 4)
    cv2.rectangle(frame, (x1, y1), (x2, y2), (80, 255, 160), 2)

    # Escreve o texto de aviso dentro da caixa
    cv2.putText(
        frame,                     # imagem onde o texto será desenhado
        text.upper(),              # texto convertido para maiúsculo
        (x1 + 26, y1 + 48),        # posição do texto dentro da caixa
        cv2.FONT_HERSHEY_DUPLEX,   # tipo da fonte
        1.2,                       # tamanho da fonte
        (255, 255, 255),           # cor branca
        3,                         # espessura do texto
        cv2.LINE_AA,               # suavização das bordas do texto
    )