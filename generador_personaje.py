# generador_personaje.py

import torch
from diffusers import StableDiffusionPipeline
import gradio as gr

# Cargar modelo preentrenado para CPU
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", torch_dtype=torch.float32)
pipe = pipe.to("cpu")

def generar_modelo(edad, genero, cabello, ropa, fondo, estilo):
    prompt = f"Retrato realista de una persona {genero}, de unos {edad} años, con {cabello}, usando {ropa}, fondo {fondo}, estilo {estilo}, ultra detallado, realismo cinematográfico"
    image = pipe(prompt).images[0]
    return image

# Interfaz con Gradio
iface = gr.Interface(
    fn=generar_modelo,
    inputs=[
        gr.Slider(1, 100, value=25, label="Edad"),
        gr.Radio(["hombre", "mujer", "no binario"], label="Género"),
        gr.Textbox(value="cabello largo rojo", label="Cabello"),
        gr.Textbox(value="chaqueta negra de cuero", label="Ropa"),
        gr.Textbox(value="urbano de noche con luces de neón", label="Fondo"),
        gr.Textbox(value="cyberpunk", label="Estilo artístico"),
    ],
    outputs="image",
    title="🎨 Generador de Modelos Realistas",
    description="Personaliza un personaje realista con Stable Diffusion"
)

iface.launch()
