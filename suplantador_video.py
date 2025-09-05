# suplantador_video.py

import os
import cv2
from SimSwap import SimSwap

# Ruta de la imagen generada y el video original
ruta_imagen = "modelo_personalizado.png"
ruta_video = "video_original.mp4"
ruta_salida = "video_suplantado.mp4"

# Suplantación de rostro
def suplantar_en_video(imagen, video, salida):
    simswap = SimSwap()

    # Cargar video
    cap = cv2.VideoCapture(video)
    frames = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    
    cap.release()

    # Suplantación de rostro
    video_resultado = simswap.swap_face_in_video(imagen, frames)

    # Guardar el video resultante
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(salida, fourcc, 25.0, (video_resultado.shape[1], video_resultado.shape[0]))
    out.write(video_resultado)
    out.release()

    return salida

# Ejemplo de uso
suplantar_en_video(ruta_imagen, ruta_video, ruta_salida)
