# -*- coding: utf-8 -*-
"""
Created on Sat Nov 29 09:55:56 2025

@author: priya
"""

import tkinter as tk
from tkinter import simpledialog, messagebox

questions = [
    ("Which method makes water safe to drink?", ["Boiling", "Adding salt", "Shaking", "None"], "Boiling"),
    ("Which mission in India promotes sanitation?", ["Digital India", "Swachh Bharat", "Make in India", "Skill India"], "Swachh Bharat"),
    ("Rainwater harvesting helps in?", ["Water conservation", "Air pollution", "Noise reduction", "None"], "Water conservation"),
    ("Which disease spreads due to contaminated water?", ["Malaria", "Cholera", "Asthma", "Diabetes"], "Cholera"),
    ("Which state is famous for rainwater harvesting structures?", ["Rajasthan", "Kerala", "Punjab", "Goa"], "Rajasthan"),
    ("Handwashing prevents spread of?", ["COVID-19", "Diabetes", "Cancer", "None"], "COVID-19"),
]

def start_quiz():
    score = 0
    root = tk.Tk()
    root.withdraw()

    name = simpledialog.askstring("Quiz", "Enter your name:")

    for q, options, answer in questions:
        choice = simpledialog.askstring("Quiz", f"{q}\nOptions: {', '.join(options)}")
        if choice and choice.strip().lower() == answer.lower():
            score += 1

    result = f"{name} scored {score}/{len(questions)}"
    messagebox.showinfo("Quiz Result", result)

    # Save score to file
    with open("scores.txt", "a") as f:
        f.write(result + "\n")

    root.destroy()
