import tkinter as tk
import random

BG_MAIN = '#ADDDB5'
BG_DARK = '#149776'
FG_DARK = '#107359'
FG_LIGHT = 'white'

root = tk.Tk()
root.title("Biased Dice")
root.geometry("420x560")
root.config(bg=BG_MAIN)

bias_enabled = tk.BooleanVar()
biased_number = tk.IntVar(value=1)

FILENAME = "dice_results.txt"

DOT_POSITIONS = {
    "TL": (35, 35), "TM": (75, 35), "TR": (115, 35),
    "ML": (35, 75), "MM": (75, 75), "MR": (115, 75),
    "BL": (35, 115), "BM": (75, 115), "BR": (115, 115),
}

FACE_DOTS = {
    1: ["MM"],
    2: ["TL", "BR"],
    3: ["TL", "MM", "BR"],
    4: ["TL", "TR", "BL", "BR"],
    5: ["TL", "TR", "MM", "BL", "BR"],
    6: ["TL", "TR", "ML", "MR", "BL", "BR"],
}

def draw_die(canvas_widget, number, size=150, dot_radius=10):
    canvas_widget.delete("all")
    scale = size / 150  
    canvas_widget.create_rectangle(10*scale, 10*scale, 140*scale, 140*scale,
                                    fill=BG_MAIN, outline=BG_DARK, width=max(2, int(4*scale)))
    for position_name in FACE_DOTS[number]:
        x, y = DOT_POSITIONS[position_name]
        x, y = x*scale, y*scale
        r = dot_radius*scale
        canvas_widget.create_oval(x-r, y-r, x+r, y+r, fill=BG_DARK, outline=BG_DARK)

def roll_dice():
    if bias_enabled.get():
        chosen = biased_number.get()
        numbers = [1, 2, 3, 4, 5, 6]
        weights = [50 if n == chosen else 10 for n in numbers]
        result = random.choices(numbers, weights=weights, k=1)[0]
    else:
        result = random.randint(1, 6)

    result_label.config(text=f"You rolled: {result}")
    draw_die(main_die_canvas, result, size=150, dot_radius=10)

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

    for widget in history_frame.winfo_children():
        widget.destroy()

    if not last_five:
        tk.Label(history_frame, text="No rolls yet.", bg=BG_MAIN, fg=FG_DARK, font=("Arial", 11)).pack()
        return

    for n in last_five:
        small_canvas = tk.Canvas(history_frame, width=50, height=50, bg=BG_MAIN, highlightthickness=0)
        small_canvas.pack(side="left", padx=5)
        draw_die(small_canvas, n, size=50, dot_radius=4)

def clear_data():
    open(FILENAME, "w").close()
    result_label.config(text="Data cleared.")
    main_die_canvas.delete("all")
    update_history()

result_label = tk.Label(root, text="Click the button to roll!", font=("Arial", 14),
                         bg=BG_MAIN, fg=FG_DARK)
result_label.pack(pady=(20, 5))

main_die_canvas = tk.Canvas(root, width=150, height=150, bg=BG_MAIN, highlightthickness=0)
main_die_canvas.pack(pady=10)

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

history_frame = tk.Frame(root, bg=BG_MAIN)
history_frame.pack(pady=10)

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