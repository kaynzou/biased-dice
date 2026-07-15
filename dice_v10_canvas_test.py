import tkinter as tk

BG_MAIN = '#ADDDB5'
BG_DARK = '#149776'

root = tk.Tk()
root.title("Canvas Dice Test")
root.geometry("300x300")
root.config(bg=BG_MAIN)

canvas = tk.Canvas(root, width=150, height=150, bg=BG_MAIN, highlightthickness=0)
canvas.pack(pady=50)

DOT_POSITIONS = {
    "TL": (35, 35),
    "TM": (75, 35),
    "TR": (115, 35),
    "ML": (35, 75),
    "MM": (75, 75),
    "MR": (115, 75),
    "BL": (35, 115),
    "BM": (75, 115),
    "BR": (115, 115),
}

FACE_DOTS = {
    1: ["MM"],
    2: ["TL", "BR"],
    3: ["TL", "MM", "BR"],
    4: ["TL", "TR", "BL", "BR"],
    5: ["TL", "TR", "MM", "BL", "BR"],
    6: ["TL", "TR", "ML", "MR", "BL", "BR"],
}

def draw_die(number):
    canvas.delete("all")   
    
    canvas.create_rectangle(10, 10, 140, 140, fill=BG_MAIN, outline=BG_DARK, width=4)


    dot_radius = 10
    for position_name in FACE_DOTS[number]:
        x, y = DOT_POSITIONS[position_name]
        canvas.create_oval(x - dot_radius, y - dot_radius,
                            x + dot_radius, y + dot_radius,
                            fill=BG_DARK, outline=BG_DARK)

draw_die(4)   

root.mainloop()