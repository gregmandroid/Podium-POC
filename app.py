"""Podium — Gradio UI entry point. Free-tier POC.

Run locally in Codespaces or on Hugging Face Spaces:
    python app.py
"""
import os
import gradio as gr
from dotenv import load_dotenv

load_dotenv()

from orchestrator.router import route
from orchestrator.memory import Memory

memory = Memory()


def chat(message, history, image=None, audio=None):
    """Single entry point. Router decides which tool(s) to call."""
    result = route(
        message=message,
        image_path=image,
        audio_path=audio,
        memory=memory,
    )
    memory.add(message, result.get("text", ""))
    return result.get("text", ""), result.get("image_path")


with gr.Blocks(title="Podium — Personal Orchestrator (POC)") as demo:
    gr.Markdown("# Podium — Personal Orchestrator (POC)\nOne chat, many models. Ask, upload an image, or speak. Free-tier POC — see README for limits.")
    chatbot = gr.Chatbot(label="Podium")
    msg = gr.Textbox(label="Message", placeholder="Ask something, or try: 'describe this image' / 'generate an image of...' / 'search my docs for...'")
    img_in = gr.Image(label="Image input (optional)", type="filepath")
    audio_in = gr.Audio(label="Voice input (optional)", type="filepath")
    img_out = gr.Image(label="Generated image (if any)")
    send = gr.Button("Send")

    def _respond(message, history, image, audio):
        text, gen_img = chat(message, history, image, audio)
        history = history + [(message, text)]
        return history, "", gen_img

    send.click(_respond, [msg, chatbot, img_in, audio_in], [chatbot, msg, img_out])
    msg.submit(_respond, [msg, chatbot, img_in, audio_in], [chatbot, msg, img_out])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
