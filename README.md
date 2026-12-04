# Assignment2
import tkinter as tk
from tkinter import ttk

# YORUBA DICTIONARY
yoruba = {
    "bawo ni": "hello / how are you",
    "e kaaro": "good morning",
    "e kaasan": "good evening",
    "e ku irole": "good evening",
    "e se": "thank you",
    "jowo": "please",
    "beeni": "yes",
    "bee ko": "no",
    "omi": "water",
    "ounje": "food",
    "ile": "house",
    "ore": "friend",
    "ebi": "family",
    "ife": "love",
    "eniyan": "person",
    "obinrin": "woman",
    "okunrin": "man",
    "omo": "child",
}

# EFIK DICTIONARY
efik = {
    "mokom": "hello",
    "emedi": "welcome",
    "emesiere": "good morning",
    "idem fo": "how are you",
    "idem mi oson": "i am fine",
    "ekere didie": "what is your name?",
    "enyin mi edi": "my name is",
    "mbok": "please",
    "sosono": "thank you",
    "ofon o": "you are welcome",
    "inin": "sorry",
    "ka di": "goodbye",
    "ikut enyin": "long time no see",
    "enem mi ndi kut fi": "pleased to meet you",
    "daga": "go away",
    "sana mi yak": "leave me alone",
    "mbok nwam mi": "help me",
    "ikan": "fire",
    "tire": "stop",
    "ufan": "friend",
}

# IGBO DICTIONARY
igbo = {
    "ndewo": "hello",
    "ututu oma": "good morning",
    "ehihie oma": "good afternoon",
    "mgbede oma": "good evening",
    "daalu": "thank you",
    "biko": "please",
    "ee": "yes",
    "mba": "no",
    "mmiri": "water",
    "nri": "food",
    "ulo": "house",
    "akwukwo": "book",
    "ulo akwukwo": "school",
    "enyi": "friend",
    "ezinulo": "family",
    "ihunanya": "love",
    "mmadu": "person",
    "nwanyi": "woman",
    "nwoke": "man",
    "nwa": "child",
}

# IGALA DICTIONARY
igala = {
    "eti": "ear",
    "eju": "eye",
    "afu": "spirit",
    "ojo": "God",
    "ere": "leg",
    "ane": "evening",
    "ugba": "plate",
    "aja": "market",
    "egwa": "beans",
    "akpa": "maize",
    "ebra": "dog",
    "ewo": "goat",
    "oko": "farm",
    "eda": "shoe",
    "ate": "bed",
    "odudu": "name",
    "omi": "water",
    "ogugu": "owl",
}

# MWAGHAVUL DICTIONARY
mwaghavul = {
    "kam": "to teach or learn",
    "cim": "monitor lizard",
    "cilem": "fever",
    "cileng": "leftover food or drink",
    "cin": "to give",
    "dang": "to beg",
    "dar": "good yield",
    "furum": "knee",
    "poo": "mouth",
    "plangdes": "thank you",
    "yit": "eye",
    "baal": "arm/hand",
    "aak": "pregnancy",
    "aar": "to scratch",
    "sul": "to pierce",
    "kun": "three",
    "azeen": "it is true",
    "aas": "egg",
    "dik": "to trick or receive",
    "daas": "brave man",
}

# ALL LANGUAGES
languages = {
    "Yoruba": yoruba,
    "Efik": efik,
    "Igbo": igbo,
    "Igala": igala,
    "Mwaghavul": mwaghavul
}


# TRANSLATION FUNCTION
def translate():
    word = word_entry.get().lower().strip()
    selected_language = language_box.get()

    if not word:
        result_label.config(text="Please enter a word!")
        return

    if not selected_language:
        result_label.config(text="Please select a language!")
        return

    dictionary = languages[selected_language]

    # Reverse the dictionary to translate English to the selected language
    reverse_dictionary = {}

    for native_word, english_word in dictionary.items():
        translations = english_word.lower().split(" / ")

        for translation in translations:
            reverse_dictionary[translation.strip()] = native_word

    if word in reverse_dictionary:
        result_label.config(
            text="Translation: " + reverse_dictionary[word]
        )
    else:
        result_label.config(
            text="Word not found in " + selected_language + " dictionary!"
        )


# MAIN WINDOW
root = tk.Tk()
root.title("Nigerian Languages Translator")
root.geometry("450x400")
root.resizable(False, False)


# HEADING
heading = tk.Label(
    root,
    text="NIGERIAN LANGUAGES TRANSLATOR",
    font=("Arial", 16, "bold")
)
heading.pack(pady=25)


# WORD INPUT
word_label = tk.Label(
    root,
    text="Enter English Word:",
    font=("Arial", 12)
)
word_label.pack(pady=5)

word_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=30
)
word_entry.pack(pady=5)


# LANGUAGE DROPDOWN
language_label = tk.Label(
    root,
    text="Select Language:",
    font=("Arial", 12)
)
language_label.pack(pady=10)

language_box = ttk.Combobox(
    root,
    values=list(languages.keys()),
    font=("Arial", 12),
    state="readonly",
    width=25
)

language_box.pack(pady=5)


# TRANSLATE BUTTON
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    command=translate,
    bg="lightblue"
)
translate_button.pack(pady=20)


# RESULT DISPLAY
result_label = tk.Label(
    root,
    text="Translation will appear here",
    font=("Arial", 12, "bold"),
    fg="green"
)
result_label.pack(pady=10)


# RUN APPLICATION
root.mainloop()