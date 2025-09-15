🌸 AI Background Replacer Chatbot

    This project is an interactive chatbot-powered image editor that:

    Removes the background from an uploaded image (rembg).

    Generates a new background using Stable Diffusion v1.5 (diffusers).

    Composites the subject onto the new background.

    Provides a chat-like interface via Gradio for smooth interaction.

🚀 Features

    Image Upload – Upload your subject (person, object, etc.).

    AI Background Removal – Removes the background with rembg.

    Background Generation – Type prompts like "a magical forest" or "Indian cultural festival with lights".

    Chat Style Flow – Interact like chatting with an AI editor.

    Reset – Type reset or clear to start over.

🛠 Installation
1. Clone or Download
git clone https://github.com/your-repo/ai-background-replacer.git
cd ai-background-replacer

2. Install Dependencies

Make sure Python 3.9+ is installed. Then run:

pip install -q gradio rembg diffusers transformers accelerate safetensors onnxruntime

3. Run the App
python main.py


If using Google Colab, just run all cells in the notebook.

🖼 Usage

Start the app.

Upload your subject image.

Type a prompt describing the new background.

Get your final composite image.

Example Prompts

"surrounded by flowers in a garden" 🌸

"Replace with an Indian cultural festival scene with light decorations" 🪔

"In a futuristic cyberpunk city at night" 🌆

"Standing in the snowy mountains" 🏔

📂 Project Structure
.
├── app.py         # Main script (Gradio + Stable Diffusion + Rembg)
├── README.md      # Documentation

⚡ Notes

Works best with CUDA GPU (faster image generation).

On CPU, it will run but slower.

Default resolution: 512x512.

🎉 Demo Flow

User: upload: my_photo.png
System: Image uploaded! Now type a prompt.
User: "Replace with an Indian cultural festival scene with light decorations"
System: Here’s your image with the new background!
