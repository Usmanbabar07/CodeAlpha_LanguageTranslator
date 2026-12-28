
import tkinter as tk
from tkinter import ttk, messagebox
import requests
import os

API_KEY = os.getenv("GOOGLE_TRANSLATE_API_KEY")

def translate_text():

    text = input_box.get("1.0", tk.END).strip()

    source = source_language.get()
    target = target_language.get()

    if not text:
        messagebox.showwarning("Warning", "Enter some text!")
        return

    if not API_KEY:
        messagebox.showerror(
            "API Error",
            "Google API key is not configured!"
        )
        return

    url = "https://translation.googleapis.com/language/translate/v2"

    try:
        response = requests.post(
            url,
            params={"key": API_KEY},
            json={
                "q": text,
                "source": source,
                "target": target,
                "format": "text"
            }
        )

        response.raise_for_status()

        result = response.json()
        translated = result["data"]["translations"][0]["translatedText"]

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def copy_text():

    translated = output_box.get("1.0", tk.END).strip()

    window.clipboard_clear()
    window.clipboard_append(translated)

    messagebox.showinfo("Success", "Text copied!")


window = tk.Tk()
window.title("AI Language Translator")
window.geometry("550x550")
window.configure(bg="#f0f0f0")

title = tk.Label(
    window,
    text="AI Language Translator",
    font=("Arial", 20, "bold"),
    bg="#f0f0f0"
)
title.pack(pady=15)

tk.Label(window, text="Enter Your Text").pack()

input_box = tk.Text(window, height=6, width=55)
input_box.pack(pady=10)

languages = {
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese": "zh-CN",
    "Hindi": "hi"
}

tk.Label(window, text="Source Language").pack()

source_language = ttk.Combobox(
    window,
    values=list(languages.keys()),
    state="readonly"
)
source_language.set("English")
source_language.pack(pady=5)

tk.Label(window, text="Target Language").pack()

target_language = ttk.Combobox(
    window,
    values=list(languages.keys()),
    state="readonly"
)
target_language.set("Urdu")
target_language.pack(pady=5)

# Convert selected language names to API codes
def get_source():
    return languages[source_language.get()]

def get_target():
    return languages[target_language.get()]

# Update translation function
def translate_text():

    text = input_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Enter some text!")
        return

    try:
        url = "https://translation.googleapis.com/language/translate/v2"

        response = requests.post(
            url,
            params={"key": API_KEY},
            json={
                "q": text,
                "source": get_source(),
                "target": get_target(),
                "format": "text"
            }
        )

        response.raise_for_status()

        translated = response.json()["data"]["translations"][0]["translatedText"]

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


tk.Button(
    window,
    text="Translate",
    command=translate_text,
    bg="blue",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=12)

tk.Label(window, text="Translated Text").pack()

output_box = tk.Text(window, height=6, width=55)
output_box.pack(pady=10)

tk.Button(
    window,
    text="Copy Translation",
    command=copy_text,
    bg="green",
    fg="white"
).pack(pady=10)

window.mainloop()
