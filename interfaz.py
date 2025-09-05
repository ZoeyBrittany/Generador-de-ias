# interfaz.py

import gradio as gr
from generador_personaje import generar_modelo
from animador import animar_personaje
from suplantador_video import suplantar_en_video

def proceso_completo(edad, genero, cabello, ropa, fondo, estilo, texto, video):
    # Generar imagen
    imagen = generar_modelo(edad, genero, cabello, ropa, fondo, estilo)

    # Animar imagen con voz
    animar_personaje(imagen, texto)

    # Suplantar en video
    video_suplantado = suplantar_en_video(imagen, video, "video_resultado.mp4")

    return video_suplantado

iface = gr.Interface(
    fn=proceso_completo,
    inputs=[
        gr.Slider(1, 100, value=25, label="Edad"),
        gr.Radio(["hombre", "mujer", "no binario"], label="Género"),
        gr.Textbox(value="cabello largo rojo", label="Cabello"),
        gr.Textbox(value="chaqueta negra de cuero", label="Ropa"),
        gr.Textbox(value="urbano de noche con luces de neón", label="Fondo"),
        gr.Textbox(value="cyberpunk", label="Estilo artístico"),
        gr.Textbox(value="Hola, soy tu modelo animado", label="Texto a hablar"),
        gr.Video(label="Sube tu video original para face swap")
    ],
    outputs="video",
    title="Generador y Suplantador de Modelos Realistas",
    description="Genera modelos, anímalos y supla rostros en videos."
)

iface.launch()
