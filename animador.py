# animador.py

import pyttsx3
import torch
from SadTalker import inference

# Configuración de text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Velocidad de habla
engine.setProperty('volume', 1)  # Volumen máximo

# Convertir texto a voz y guardar como .wav
def texto_a_voz(texto, archivo_salida="audio_salida.wav"):
    engine.save_to_file(texto, archivo_salida)
    engine.runAndWait()

# Animar con SadTalker (requiere la imagen generada previamente)
def animar_personaje(image_path, texto):
    # Convertir texto a voz
    texto_a_voz(texto)
    
    # Animar imagen
    resultado = inference.animate_from_audio(image_path, "audio_salida.wav")
    resultado.save("video_animado.mp4")
    return resultado

# Ejemplo de uso
imagen_generada = "modelo_personalizado.png"  # Imagen generada previamente
texto = "Hola, soy tu personaje generado, y estoy animado con este texto."  
animar_personaje(imagen_generada, texto)
