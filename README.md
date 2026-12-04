# Assignment2

import tkinter as tk
from tkinter import messagebox

# ENGLISH TO YORUBA DICTIONARY

yoruba_dictionary = {
    "hello": "Bawo",
    "good morning": "E kaaro",
    "good afternoon": "E kaasan",
    "good evening": "E kurole",
    "thank you": "E se",
    "water": "Omi",
    "food": "Ounje",
    "house": "Ile",
    "book": "Iwe",
    "school": "Ile-iwe",
    "love": "Ife",
    "friend": "Ore",
    "mother": "Iya",
    "father": "Baba",
    "child": "Omo",
    "money": "Owo",
    "market": "Oja",
    "beautiful": "Lewa",
    "come": "Wa",
    "go": "Lo"
}

# TRANSLATION FUNCTION

def translate_word():
    word = word_entry.get().lower().strip()

    if word == "":
        messagebox.showwarning(
            "Input Error",
            "Please enter an English word."
        )
        return

    if word in yoruba_dictionary:
        result_label.config(
            text=yoruba_dictionary[word],
            fg="green"
        )
    else:
        result_label.config(
            text="Word not found!",
            fg="red"
        )

# CLEAR FUNCTION

def clear_text():
    word_entry.delete(0, tk.END)
    result_label.config(
        text="Translation appears here",
        fg="black"
    )

# CREATE MAIN WINDOW

window = tk.Tk()
window.title("NAIJA TRANSLATION")
window.geometry("500x450")
window.resizable(False, False)
window.config(bg="#e8f0e8")

# HEADING

title_label = tk.Label(
    window,
    text="NAIJA TRANSLATION",
    font=("Arial", 22, "bold"),
    bg="#e8f0e8",
    fg="darkgreen"
)
title_label.pack(pady=20)

# LANGUAGE DISPLAY

language_label = tk.Label(
    window,
    text="English to Yoruba Dictionary",
    font=("Arial", 13, "bold"),
    bg="#e8f0e8"
)
language_label.pack(pady=10)

# INPUT SECTION

input_label = tk.Label(
    window,
    text="Enter an English Word:",
    font=("Arial", 12),
    bg="#e8f0e8"
)
input_label.pack(pady=5)

word_entry = tk.Entry(
    window,
    font=("Arial", 14),
    width=30
)
word_entry.pack(pady=10)

# TRANSLATION RESULT

result_title = tk.Label(
    window,
    text="Translated Yoruba Word:",
    font=("Arial", 12, "bold"),
    bg="#e8f0e8"
)
result_title.pack(pady=10)

result_label = tk.Label(
    window,
    text="Translation appears here",
    font=("Arial", 16, "bold"),
    bg="white",
    fg="black",
    width=30,
    height=2
)
result_label.pack(pady=5)

# TRANSLATE BUTTON

translate_button = tk.Button(
    window,
    text="TRANSLATE",
    command=translate_word,
    font=("Arial", 12, "bold"),
    bg="darkgreen",
    fg="white",
    width=20
)
translate_button.pack(pady=15)

# CLEAR BUTTON

clear_button = tk.Button(
    window,
    text="CLEAR",
    command=clear_text,
    font=("Arial", 11),
    width=15
)
clear_button.pack(pady=5)

# RUN APPLICATION

window.mainloop()