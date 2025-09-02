import cv2
import os

# Lista de vídeos já renomeados
videos = [
    "1222233.mp4",
    "1222.mp4",
    "get (1).mp4",
    "44444.mp4"
]

# Pasta onde salvar as miniaturas
thumb_dir = "thumbnails"
os.makedirs(thumb_dir, exist_ok=True)

def capture_thumbnail(video_path, out_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Erro: não consegui abrir {video_path}")
        return
    
    # Tentar ir para o segundo 5
    cap.set(cv2.CAP_PROP_POS_MSEC, 5000)
    ret, frame = cap.read()
    
    # Se não conseguir, pega o primeiro frame
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        ret, frame = cap.read()
    
    if ret:
        cv2.imwrite(out_path, frame)
        print(f"Thumbnail salva em: {out_path}")
    else:
        print(f"Erro: não consegui capturar frame de {video_path}")
    
    cap.release()

# Gerar miniaturas para todos os vídeos
for video in videos:
    out_path = os.path.join(thumb_dir, f"{os.path.splitext(video)[0]}.png")
    capture_thumbnail(video, out_path)
