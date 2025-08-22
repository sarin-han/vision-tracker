import tkinter as tk
from tkinter import scrolledtext
from dotenv import load_dotenv
import os

load_dotenv()
openai_api_key = os.getenv('OPEN_API_KEY')


def click_AI_button():
    AI_window = tk.Toplevel()
    AI_window.title("AI와의 대화")
    AI_window.geometry("400x600")
    AI_window_title = tk.Label(AI_window, text = "AI와의 대화")
    AI_window_title.pack()

    #큰 채팅창
    chat_area = scrolledtext.ScrolledText(AI_window)
    chat_area.pack()

    #입력 영역 나란히 놓기
    input_frame = tk.Frame(AI_window)
    input_frame.pack()

    #입력창
    text_box = tk.Entry(input_frame)
    text_box.pack(side=tk.LEFT)
    text_box.bind("<Return>", lambda event: send_message())

    
    #전송 클릭 함수
    def send_message():
        user_input = text_box.get()
        chat_area.insert(tk.END,f"나: {user_input}\n")
        text_box.delete(0, tk.END)

        #전송 버튼
    send_button = tk.Button(input_frame,text="전송",command=send_message)
    send_button.pack(side=tk.LEFT)



root = tk.Tk()
root.title("Sarin's Vision Tracker")
root.geometry("400x300")

label = tk.Label(root,text="비전 트래커",font=("맑은 고딕",14))
label.pack(pady=20)

button = tk.Button(root, text="대화하기",font=("맑은 고딕",12),command=click_AI_button)
button.pack(pady=10)


root.mainloop()