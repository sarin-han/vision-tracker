import tkinter as tk
from dotenv import load_dotenv
import os

load_dotenv()
openai_api_key = os.getenv('OPEN_API_KEY')

def click_AI_button():
    AI_window = tk.Tk()
    AI_window.title("AI와의 대화")
    AI_window.geometry("400x600")

root = tk.Tk()
root.title("Sarin's Vision Tracker")
root.geometry("400x300")

label = tk.Label(root,text="비전 트래커",font=("맑은 고딕",14))
label.pack(pady=20)

button = tk.Button(root, text="대화하기",font=("맑은 고딕",12),command=click_AI_button)
button.pack(pady=10)


root.mainloop()