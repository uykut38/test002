# uyghur_chatbot.py
from transformers import pipeline
import gradio as gr

generator = pipeline("text-generation", model="EleutherAI/gpt-neo-1.3B")

def uyghur_chat(msg):
    prompt = f"ئۇيغۇرچە بىر چات جاۋاب قايتۇر: {msg}"
    res = generator(prompt, max_length=100, do_sample=True, temperature=0.7)[0]["generated_text"]
    return res.replace(prompt, "")

gr.ChatInterface(fn=uyghur_chat, title="Uyghur GPT Chatbot").launch()
