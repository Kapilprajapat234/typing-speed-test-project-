import tkinter as tk
import time

from paragraphs import get_random_paragraphs
from calculator import calculate_wpm, calculate_accuracy
from json_handler import save_result


paragraph = ""
start_time = 0


def start_test():
    global paragraph, start_time

    paragraph = get_random_paragraphs()
    paragraph_label.config(text=paragraph)

    typing_box.delete("1.0", tk.END)
    result_label.config(text="")

    start_time = time.time()


def submit_test():
    end_time = time.time()
    time_taken = end_time - start_time

    typed_text = typing_box.get("1.0", tk.END).strip()

    wpm = calculate_wpm(typed_text, time_taken)
    accuracy = calculate_accuracy(paragraph, typed_text)

    result = f"WPM: {wpm}\nAccuracy: {accuracy}%"
    result_label.config(text=result)

    save_result("Kapil", wpm, accuracy)


window = tk.Tk()
window.title("Typing Speed Test")
window.geometry("700x500")


title_label = tk.Label(window, text="Typing Speed Test", font=("Arial", 20, "bold"))
title_label.pack(pady=10)


paragraph_label = tk.Label(
    window,
    text="Click Start to begin",
    wraplength=650,
    font=("Arial", 12)
)
paragraph_label.pack(pady=20)


typing_box = tk.Text(window, height=8, width=70, font=("Arial", 12))
typing_box.pack(pady=10)


start_button = tk.Button(window, text="Start Test", command=start_test)
start_button.pack(pady=5)


submit_button = tk.Button(window, text="Submit", command=submit_test)
submit_button.pack(pady=5)


result_label = tk.Label(window, text="", font=("Arial", 14))
result_label.pack(pady=20)


window.mainloop()