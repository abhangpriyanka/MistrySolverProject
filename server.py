import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Room with Drawer & Hammer")
root.geometry("800x600")

# --- Room layout using grid (no gaps) ---
room = tk.Frame(root)
room.pack(fill="both", expand=True)

room.grid_rowconfigure(0, weight=1)
room.grid_columnconfigure(0, weight=1)  # wall expands
room.grid_columnconfigure(1, weight=0)  # sidebar fixed

# Wall frame (full screen background)
wall = tk.Frame(room, highlightthickness=0, bd=0)
wall.grid(row=0, column=0, sticky="nsew")

# Sidebar frame (small, just bigger than hammer)
sidebar_height = 96  # hammer 80px + ~16px (1 inch approx)
sidebar = tk.Frame(room, bg="#1a1a1a", width=150, height=sidebar_height, relief="ridge", bd=2)
sidebar.grid(row=0, column=1, sticky="ns")

# Load images
wall_img          = Image.open("assets/wall.png").resize((1500,1000))  # full window size
wall_img          = ImageTk.PhotoImage(wall_img)
drawer_closed_img = ImageTk.PhotoImage(Image.open("assets/drawer_closed.png").resize((400,250)))  # bigger drawer
drawer_open_img   = ImageTk.PhotoImage(Image.open("assets/drawer_open.png").resize((400,250)))    # bigger drawer
hammer_img        = ImageTk.PhotoImage(Image.open("assets/hammer.png").resize((80,80)))

# Canvas for wall background (full screen)
wall_canvas = tk.Canvas(wall, width=800, height=600, highlightthickness=0, bd=0)
wall_canvas.pack(fill="both", expand=True)
wall_canvas.create_image(0, 0, image=wall_img, anchor="nw")

# Drawer label (placed lower on wall)
drawer_label = tk.Label(wall_canvas, image=drawer_closed_img, bg="lightgray")
drawer_label.place(x=220, y=380)   # shifted lower

# Hammer inside drawer (hidden initially, adjusted position)
hammer_inside = tk.Label(wall_canvas, image=hammer_img, bg="lightgray")
hammer_inside.place(x=300, y=450)  # inside bigger drawer
hammer_inside.place_forget()

# Hammer in sidebar (hidden initially, top position)
hammer_sidebar = tk.Label(sidebar, image=hammer_img, bg="#1a1a1a")
hammer_sidebar.pack(side="top", anchor="n")
hammer_sidebar.pack_forget()

# --- Event logic ---
def open_drawer(event):
    drawer_label.config(image=drawer_open_img)
    hammer_inside.place(x=300, y=450)  # hammer appears inside bigger drawer

def move_hammer(event):
    hammer_inside.place_forget()
    hammer_sidebar.pack(side="top", anchor="n")  # hammer appears at top of sidebar

# Bind clicks
drawer_label.bind("<Button-1>", open_drawer)
hammer_inside.bind("<Button-1>", move_hammer)

root.mainloop()
