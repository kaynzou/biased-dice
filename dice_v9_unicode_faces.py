import tkinter as tk
import random

BG_MAIN = '#ADDDB5'
BG_DARK = '#149776'
FG_DARK = '#107359'
FG_LIGHT = 'white'

root = tk.Tk()
root.title("Biased Dice")
root.geometry("400x500")
root.config(bg=BG_MAIN)

bias_enabled = tk.BooleanVar()
biased_number = tk.IntVar(value=1)

FILENAME = "dice_results.txt"

DICE_FACES = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅",
}

def roll_dice():
    if bias_enabled.get():
        chosen = biased_number.get()
        numbers = [1, 2, 3, 4, 5, 6]
        weights = [50 if n == chosen else 10 for n in numbers]
        result = random.choices(numbers, weights=weights, k=1)[0]
    else:
        result = random.randint(1, 6)

    result_label.config(text=f"You rolled: {result}")
    dice_face_label.config(text=DICE_FACES[result])  

    with open(FILENAME, "a") as file:
        file.write(f"{result}\n")

    update_history()

def update_history():
    try:
        with open(FILENAME, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        lines = []

    last_five = [int(line.strip()) for line in lines[-5:]] 
    last_five.reverse()

    if last_five:
        faces = "  ".join(DICE_FACES[n] for n in last_five)
    else:
        faces = "No rolls yet."

    history_label.config(text=faces)

def clear_data():
    open(FILENAME, "w").close()
    result_label.config(text="Data cleared.")
    dice_face_label.config(text="⚀")
    update_history()

result_label = tk.Label(root, text="Click the button to roll!", font=("Arial", 14),
                         bg=BG_MAIN, fg=FG_DARK)
result_label.pack(pady=(20, 5))

dice_face_label = tk.Label(root, text="⚀", font=("Arial", 80), bg=BG_MAIN, fg=BG_DARK)
dice_face_label.pack(pady=10)

bias_checkbox = tk.Checkbutton(root, text="Biased Dice", variable=bias_enabled, font=("Arial", 12),
                                bg=BG_MAIN, fg=FG_DARK, selectcolor=BG_MAIN, activebackground=BG_MAIN)
bias_checkbox.pack()

choose_label = tk.Label(root, text="Choose Biased Value:", font=("Arial", 11),
                         bg=BG_MAIN, fg=FG_DARK)
choose_label.pack(pady=(10, 0))

radio_frame = tk.Frame(root, bg=BG_MAIN)
radio_frame.pack()
for num in range(1, 7):
    tk.Radiobutton(radio_frame, text=str(num), variable=biased_number, value=num,
                    bg=BG_MAIN, fg=FG_DARK, selectcolor=BG_MAIN, activebackground=BG_MAIN).pack(side="left")

roll_button = tk.Label(root, text="Roll Dice", font=("Arial", 12, "bold"),
                        bg=BG_DARK, fg=FG_LIGHT, padx=15, pady=8, cursor="pointinghand")
roll_button.bind("<Button-1>", lambda event: roll_dice())
roll_button.pack(pady=20)

history_title = tk.Label(root, text="Last 5 rolls:", font=("Arial", 11, "bold"),
                          bg=BG_MAIN, fg=FG_DARK)
history_title.pack()

history_label = tk.Label(root, text="No rolls yet.", font=("Arial", 28),
                          bg=BG_MAIN, fg=BG_DARK)
history_label.pack(pady=5)

main_menu = tk.Menu(root, bg=BG_DARK, fg=FG_LIGHT)
options_menu = tk.Menu(main_menu, tearoff=0, bg=BG_MAIN, fg=FG_DARK)
options_menu.add_command(label="Refresh History", command=update_history)
options_menu.add_command(label="Clear Data", command=clear_data)
options_menu.add_separator()
options_menu.add_command(label="Exit", command=root.quit)
main_menu.add_cascade(label="Menu", menu=options_menu)
root.config(menu=main_menu)

update_history()

root.mainloop()