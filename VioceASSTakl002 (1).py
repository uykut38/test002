import openai
import speech_recognition as sr
import pyttsx3
import ipywidgets as widgets
from IPython.display import display, clear_output
import threading
import pandas as pd
import datetime

# ChatGPT API
openai.api_key = "سىزنىڭ_OPENAI_API_KEY"  # ئۆز API كىڭىزنى كىرگۈزۈڭ

# Text-to-Speech Engine
engine = pyttsx3.init()

# GUI Widgets
record_button = widgets.Button(description="سۆزلەپ باشلاش", button_style='success')
stop_button = widgets.Button(description="توختىتىش", button_style='danger')
save_button = widgets.Button(description="تارىخقا ساقلاش", button_style='info')
output_widget = widgets.Output()

display(widgets.HBox([record_button, stop_button, save_button]))
display(output_widget)

stop_flag = False
qa_history = []


# مىكروفون + ChatGPT + TTS
def listen_and_respond():
    global stop_flag, qa_history
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        with output_widget:
            clear_output()
            print("ئېتىبار: سۆزلەپ باشلاش...")

    while not stop_flag:
        try:
            with mic as source:
                audio = recognizer.listen(source, timeout=5)
                question = recognizer.recognize_google(audio, language='ug')

                with output_widget:
                    clear_output()
                    print("سىزنىڭ سوئالىڭىز:", question)

                # ChatGPT
                response = openai.ChatCompletion.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": question}],
                    temperature=0.7
                )
                answer = response.choices[0].message['content']

                # Text-to-Speech
                engine.say(answer)
                engine.runAndWait()

                # Output & History
                qa_history.append({"question": question, "answer": answer})
                with output_widget:
                    print("جاۋاب:", answer)
        except Exception as e:
            with output_widget:
                print("خاتالىق:", str(e))


# Start / Stop Functions
def start_listen(b):
    global stop_flag
    stop_flag = False
    threading.Thread(target=listen_and_respond).start()


def stop_listen(b):
    global stop_flag
    stop_flag = True


def save_history(b):
    global qa_history
    if not qa_history:
        with output_widget:
            print("تارىخ تېخى يوق")
        return
    df = pd.DataFrame(qa_history)
    filename = f"qa_history_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    df.to_csv(filename, index=False)
    with output_widget:
        print(f"سوئال-جاۋاب تارىخى {filename}غا ساقلانغان")


record_button.on_click(start_listen)
stop_button.on_click(stop_listen)
save_button.on_click(save_history)
