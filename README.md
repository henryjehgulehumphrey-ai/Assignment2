import tkinter as tk
from tkinter import ttk, messagebox

# =====================================
# YORUBA DICTIONARY
# ENGLISH TO YORUBA
# =====================================

yoruba_dictionary = {
    "hello": "Bawo",
    "good morning": "E kaaro",
    "good afternoon": "E kaasan",
    "good evening": "E ku irole",
    "thank you": "E se",
    "please": "Jowo",
    "yes": "Beeni",
    "no": "Bee ko",
    "water": "Omi",
    "food": "Ounje",
    "house": "Ile",
    "friend": "Ore",
    "family": "Ebi",
    "love": "Ife",
    "person": "Eniyan",
    "woman": "Obinrin",
    "man": "Okunrin",
    "child": "Omo"
}


# =====================================
# EFIK DICTIONARY
# ENGLISH TO EFIK
# =====================================

efik_dictionary = {
    "hello": "Mokom",
    "welcome": "Emedi",
    "good morning": "Emesiere",
    "how are you": "Idem fo",
    "i am fine": "Idem mi oson",
    "what is your name?": "Ekere didie",
    "my name is": "Enyin mi edi",
    "please": "Mbok",
    "thank you": "Sosono",
    "you are welcome": "Ofon o",
    "sorry": "Inin",
    "goodbye": "Ka di",
    "long time no see": "Ikut enyin",
    "pleased to meet you": "Enem mi ndi kut fi",
    "go away": "Daga",
    "leave me alone": "Sana mi yak",
    "help me": "Mbok nwam mi",
    "fire": "Ikan",
    "stop": "Tire",
    "friend": "Ufan"
}


# =====================================
# IGBO DICTIONARY
# ENGLISH TO IGBO
# =====================================

igbo_dictionary = {
    "hello": "Ndewo",
    "good morning": "Ututu oma",
    "good afternoon": "Ehihie oma",
    "good evening": "Mgbede oma",
    "thank you": "Daalu",
    "please": "Biko",
    "yes": "Ee",
    "no": "Mba",
    "water": "Mmiri",
    "food": "Nri",
    "house": "Ulo",
    "book": "Akwukwo",
    "school": "Ulo akwukwo",
    "friend": "Enyi",
    "family": "Ezinulo",
    "love": "Ihunanya",
    "person": "Mmadu",
    "woman": "Nwanyi",
    "man": "Nwoke",
    "child": "Nwa"
}


# =====================================
# IGALA DICTIONARY
# ENGLISH TO IGALA
# =====================================

igala_dictionary = {
    "ear": "Eti",
    "eye": "Eju",
    "spirit": "Afu",
    "God": "Ojo",
    "leg": "Ere",
    "evening": "Ane",
    "floor": "Ane",
    "plate": "Ugba",
    "market": "Aja",
    "beans": "Egwa",
    "maize": "Akpa",
    "dog": "Ebra",
    "goat": "Ewo",
    "farm": "Oko",
    "shoe": "Eda",
    "bed": "Ate",
    "name": "Odudu",
    "water": "Omi",
    "owl": "Ogugu"
}


# =====================================
# MWAGHAVUL DICTIONARY
# ENGLISH TO MWAGHAVUL
# =====================================

mwaghavul_dictionary = {
    "to teach or learn": "Kam",
    "monitor lizard": "Cim",
    "fever": "Cilem",
    "leftover food or drink": "Cileng",
    "to give": "Cin",
    "to beg": "Dang",
    "good yield": "Dar",
    "knee": "Furum",
    "mouth": "Poo",
    "thank you": "Plangdes",
    "eye": "Yit",
    "arm/hand": "Baal",
    "pregnancy": "Aak",
    "to scratch": "Aar",
    "to pierce": "Sul",
    "three": "Kun",
    "it is true": "Azeen",
    "egg": "Aas",
    "to trick or receive": "Dik",
    "brave man": "Daas"
}


# =====================================
# ALL LANGUAGES
# =====================================

languages = {
    "Yoruba": yoruba_dictionary,
    "Efik": efik_dictionary,
    "Igbo": igbo_dictionary,
    "Igala": igala_dictionary,
    "Mwaghavul": mwaghavul_dictionary
}


# =====================================
# TRANSLATION FUNCTION
# =====================================

def translate_word():

    word = word_entry.get().lower().strip()

    selected_language = language_box.get()

    if word == "":
        messagebox.showwarning(
            "Input Error",
            "Please enter an English word."
        )
        return

    if selected_language == "":
        messagebox.showwarning(
            "Language Error",
            "Please select a language."
        )
        return

    dictionary = languages[selected_language]

    if word in dictionary:

        result_label.config(
            text=dictionary[word],
            fg="green"
        )

    else:

        result_label.config(
            text="Word not found!",
            fg="red"
        )


# =====================================
# CLEAR FUNCTION
# =====================================

def clear_text():

    word_entry.delete(0, tk.END)

    result_label.config(
        text="Translation appears here",
        fg="black"
    )


# =====================================
# CREATE MAIN WINDOW
# =====================================

window = tk.Tk()

window.title("NAIJA TRANSLATION")

window.geometry("500x500")

window.resizable(False, False)

window.config(bg="#e8f0e8")


# =====================================
# HEADING
# =====================================

title_label = tk.Label(
    window,
    text="NAIJA TRANSLATION",
    font=("Arial", 22, "bold"),
    bg="#e8f0e8",
    fg="darkgreen"
)

title_label.pack(pady=20)


# =====================================
# LANGUAGE SELECTION
# =====================================

language_label = tk.Label(
    window,
    text="Select Language:",
    font=("Arial", 13, "bold"),
    bg="#e8f0e8"
)

language_label.pack(pady=10)


language_box = ttk.Combobox(
    window,
    values=list(languages.keys()),
    font=("Arial", 12),
    state="readonly",
    width=25
)

language_box.pack(pady=5)

# Default language
language_box.set("Yoruba")


# =====================================
# INPUT SECTION
# =====================================

input_label = tk.Label(
    window,
    text="Enter an English Word:",
    font=("Arial", 12),
    bg="#e8f0e8"
)

input_label.pack(pady=10)


word_entry = tk.Entry(
    window,
    font=("Arial", 14),
    width=30
)

word_entry.pack(pady=5)


# =====================================
# TRANSLATION RESULT
# =====================================

result_title = tk.Label(
    window,
    text="Translated Word:",
    font=("Arial", 12, "bold"),
    bg="#e8f0e8"
)

result_title.pack(pady=15)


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


# =====================================
# TRANSLATE BUTTON
# =====================================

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


# =====================================
# CLEAR BUTTON
# =====================================

clear_button = tk.Button(
    window,
    text="CLEAR",
    command=clear_text,
    font=("Arial", 11),
    width=15
)

clear_button.pack(pady=5)


# =====================================
# RUN APPLICATION
# =====================================

window.mainloop()