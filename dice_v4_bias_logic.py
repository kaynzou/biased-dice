import tkinter as tk
import random

root = tk.Tk()
root.title("Biased Dice")
root.geometry("400x400")

bias_enabled = tk.BooleanVar()
biased_number = tk.IntVar(value=1)

def roll_dice():
    if bias_enabled.get():

        chosen = biased_number.get()
        numbers = [1, 2, 3, 4, 5, 6]
        weights = []
        for n in numbers:
            if n == chosen:
                weights.append(50) 
            else:
                weights.append(10)  
        result = random.choices(numbers, weights=weights, k=1)[0]
    else:
    
        result = random.randint(1, 6)

    result_label.config(text=f"You rolled: {result}")

result_label = tk.Label(root, text="Click the button to roll!", font=("Arial", 14))
result_label.pack(pady=20)

bias_checkbox = tk.Checkbutton(root, text="Biased Dice", variable=bias_enabled, font=("Arial", 12))
bias_checkbox.pack()

choose_label = tk.Label(root, text="Choose Biased Value:", font=("Arial", 11))
choose_label.pack(pady=(10, 0))

radio_frame = tk.Frame(root)
radio_frame.pack()
for num in range(1, 7):
    tk.Radiobutton(radio_frame, text=str(num), variable=biased_number, value=num).pack(side="left")

roll_button = tk.Button(root, text="Roll Dice", command=roll_dice, font=("Arial", 12))
roll_button.pack(pady=20)

root.mainloop()