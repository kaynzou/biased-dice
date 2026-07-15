import tkinter as tk
import random

root = tk.Tk()
root.title("Biased Dice")
root.geometry("400x300")

def roll_dice():
    result = random.randint(1, 6)   # random whole number between 1 and 6
    result_label.config(text=f"You rolled: {result}")

result_label = tk.Label(root, text="Click the button to roll!", font=("Arial", 14))
result_label.pack(pady=20)

roll_button = tk.Button(root, text="Roll Dice", command=roll_dice, font=("Arial", 12))
roll_button.pack(pady=10)

root.mainloop()