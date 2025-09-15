#working model
!pip install -q gradio rembg diffusers transformers accelerate safetensors onnxruntime
import torch
from PIL import Image
from io import BytesIO
import numpy as np
from rembg import new_session, remove
from diffusers import StableDiffusionPipeline
import gradio as gr

# Load Stable Diffusion pipeline
device = "cuda" if torch.cuda.is_available() else "cpu"
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
).to(device)

# Load rembg background remover
rembg_session = new_session()

# Store uploaded image
STATE = {"image": None}

# Background remover
def remove_bg(image):
    image_np = np.array(image.convert("RGBA"))
    result_np = remove(image_np, session=rembg_session)
    return Image.fromarray(result_np)

# Composite subject on background
def composite(subject, background):
    bg = background.resize(subject.size).convert("RGBA")
    subject = subject.convert("RGBA")
    return Image.alpha_composite(bg, subject).convert("RGB")

# Chatbot logic
def chatbot_handler(user_input):
    img = STATE.get("image", None)

    if user_input.lower().startswith("upload:"):
        return [("System", "Please upload an image using the uploader.")], None

    if user_input.lower().strip() in ["reset", "clear"]:
        STATE["image"] = None
        return [("System", "Chat reset. Please upload a new image.")], None

    if img is None:
        return [("System", "No image found. Upload one by typing `upload:`.")], None

    prompt = user_input.strip()
    subject = remove_bg(img)
    background = pipe(prompt=prompt, height=512, width=512).images[0]
    result = composite(subject, background)

    return [(prompt, "Here's your image with the new background:")], result

# Image upload logic
def image_uploaded(image):
    STATE["image"] = image
    return [("System", "Image uploaded! Now type a prompt.")]

# Gradio chatbot interface
with gr.Blocks() as app:
    chatbot = gr.Chatbot(label="Chat Log")
    text_input = gr.Textbox(label="Type your prompt", placeholder="e.g., in a magical forest")
    image_input = gr.Image(label="Upload Image", type="pil")
    submit = gr.Button("Send")
    output_img = gr.Image(label="Result")

    submit.click(fn=chatbot_handler,
                 inputs=text_input,
                 outputs=[chatbot, output_img])

    image_input.change(fn=image_uploaded,
                       inputs=image_input,
                       outputs=chatbot)

app.launch(share=True)
#surrounded by flowers in a garden
#Replace with an Indian cultural festival scene with light decorations.
