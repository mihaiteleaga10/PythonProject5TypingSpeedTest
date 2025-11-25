# Typing Speed Test Desktop App using Tkinter

from tkinter import Tk, Label, Text, Button, END
import time

class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("700x400")

        self.sample_text = "The quick brown fox jumps over the lazy dog."
        self.start_time = None

        self.label = Label(root, text="Typing Speed Test", font=("Arial", 20))
        self.label.pack(pady=10)

        self.text_label = Label(root, text=self.sample_text, font=("Arial", 14))
        self.text_label.pack(pady=10)

        self.text_area = Text(root, height=5, width=80)
        self.text_area.pack(pady=10)
        self.text_area.bind('<KeyPress>', self.start_timer)

        self.result_label = Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

        self.check_btn = Button(root, text="Check Speed", command=self.check_speed)
        self.check_btn.pack()

    def start_timer(self, event):
        if self.start_time is None:
            self.start_time = time.time()

    def check_speed(self):
        end_time = time.time()
        typed_text = self.text_area.get("1.0", END).strip()

        time_taken = end_time - self.start_time if self.start_time else 0
        words = len(typed_text.split())
        speed = (words / time_taken) * 60 if time_taken > 0 else 0

        correct_chars = sum(1 for a, b in zip(typed_text, self.sample_text) if a == b)
        accuracy = (correct_chars / len(self.sample_text)) * 100 if self.sample_text else 0

        self.result_label.config(text=f"Speed: {speed:.2f} WPM, Accuracy: {accuracy:.2f}%")
        self.start_time = None  # reset timer
        self.text_area.delete('1.0', END)

if __name__ == "__main__":
    root = Tk()
    app = TypingSpeedTest(root)
    root.mainloop()
