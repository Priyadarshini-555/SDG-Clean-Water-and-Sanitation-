import tkinter as tk
from tkinter import messagebox, PhotoImage
from charts import sanitation_chart, water_availability_chart, pollution_chart
from quiz import start_quiz
from data import preventive_methods, sanitation_info

# Main Window
root = tk.Tk()
root.title("Clean Water & Sanitation Project")
root.geometry("700x500")
root.configure(bg="#1E90FF")  # Blue background (Dodger Blue)

# Load SDG Icon (make sure you have an image file like 'sdg6.png' in your folder)
try:
    sdg_icon = PhotoImage(file="sdg6.png")  # SDG Goal 6 icon
    icon_label = tk.Label(root, image=sdg_icon, bg="#1E90FF")
    icon_label.pack(pady=10)
except:
    tk.Label(root, text="🌍 SDG 6: Clean Water & Sanitation", 
             font=("Arial", 18, "bold"), bg="#1E90FF", fg="white").pack(pady=10)

# Functions
def show_intro():
    messagebox.showinfo("Introduction",
        "SDG Goal 6: Ensure availability and sustainable management of water and sanitation for all.\n\n"
        "India faces challenges like water pollution, scarcity, and sanitation gaps.\n"
        "This project spreads awareness and solutions.")

def show_preventive_methods():
    methods = "\n".join(preventive_methods)
    messagebox.showinfo("Preventive Methods", methods)

def show_sanitation():
    info = "\n".join(sanitation_info)
    messagebox.showinfo("Sanitation Awareness", info)
    
def start_quiz_section():
    start_quiz()    

# Buttons with blue theme
button_style = {"bg":"#4682B4", "fg":"white", "font":("Arial", 12, "bold"), "width":30, "height":2}

tk.Button(root, text="Introduction", command=show_intro, **button_style).pack(pady=5)
tk.Button(root, text="Preventive Methods", command=show_preventive_methods, **button_style).pack(pady=5)
tk.Button(root, text="Sanitation Awareness", command=show_sanitation, **button_style).pack(pady=5)
tk.Button(root, text="Sanitation Chart", command=sanitation_chart, **button_style).pack(pady=5)
tk.Button(root, text="Water Availability Chart", command=water_availability_chart, **button_style).pack(pady=5)
tk.Button(root, text="Pollution Sources Chart", command=pollution_chart, **button_style).pack(pady=5)
tk.Button(root, text="Quiz Section", command=start_quiz, **button_style).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit, **button_style).pack(pady=5)

root.mainloop()
