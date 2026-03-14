from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

translator = GoogleTranslator(source='auto', target='en')
LANGUAGES = translator.get_supported_languages(as_dict=True)

def change(text="Type", src="English", dest="Hindi"):
    try:
        src_code = LANGUAGES.get(src.lower(), "auto")
        dest_code = LANGUAGES.get(dest.lower(), "en")
        translated = GoogleTranslator(source=src_code, target=dest_code).translate(text)
        return translated
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

def data():
    s = comb_sor.get()
    d = comb_dest.get()
    msg = Sor_txt.get(1.0, END).strip()
    dest_txt.delete(1.0, END)
    if not msg:
        dest_txt.insert(END, "⚠️ Please enter text to translate.")
        return
    translated = change(text=msg, src=s, dest=d)
    dest_txt.insert(END, translated)

def swap_languages():
    src = comb_sor.get()
    dest = comb_dest.get()
    comb_sor.set(dest)
    comb_dest.set(src)

def clear_text():
    Sor_txt.delete(1.0, END)
    dest_txt.delete(1.0, END)

root = Tk()
root.title("🌐 Souvik's Translator")
root.geometry("520x720")
root.state("zoomed")
root.config(bg="#f4f6f9")
root.resizable(True, True)

style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox", fieldbackground="#ffffff", background="#ffffff", padding=5)

title_frame = Frame(root, bg="#1e3c72")
title_frame.place(relx=0, rely=0, relwidth=1, height=100)
Label(title_frame, text="🌍  Souvik's Translator", font=("Segoe UI", 28, "bold"),
      fg="white", bg="#1e3c72").pack(pady=25)

Label(root, text="Source Text", font=("Segoe UI", 16, "bold"),
      fg="#1e3c72", bg="#f4f6f9").place(relx=0.04, rely=0.13)

Sor_txt = Text(root, font=("Segoe UI", 14), wrap=WORD, bd=2, relief=GROOVE,
               bg="#ffffff", fg="#333333")
Sor_txt.place(relx=0.04, rely=0.17, relwidth=0.92, relheight=0.22)

lang_frame = Frame(root, bg="#f4f6f9")
lang_frame.place(relx=0.04, rely=0.43, relwidth=0.92, height=60)

lang_list = sorted([lang.capitalize() for lang in LANGUAGES.keys()])

comb_sor = ttk.Combobox(lang_frame, values=lang_list,
                        font=("Segoe UI", 12), width=14, state="readonly")
comb_sor.set("English")
comb_sor.place(relx=0.0, rely=0.1, relwidth=0.3)

swap_btn = Button(lang_frame, text="⇄ Swap", font=("Segoe UI", 12, "bold"),
                  bg="#1e3c72", fg="white", bd=0, activebackground="#2a5298",
                  activeforeground="white", cursor="hand2", command=swap_languages)
swap_btn.place(relx=0.4, rely=0.1, relwidth=0.2, height=35)

comb_dest = ttk.Combobox(lang_frame, values=lang_list,
                         font=("Segoe UI", 12), width=14, state="readonly")
comb_dest.set("Hindi")
comb_dest.place(relx=0.7, rely=0.1, relwidth=0.3)

translate_btn = Button(root, text="Translate Now", font=("Segoe UI", 14, "bold"),
                       bg="#2a5298", fg="white", activebackground="#1e3c72",
                       activeforeground="white", bd=0, relief=FLAT, cursor="hand2",
                       command=data)
translate_btn.place(relx=0.22, rely=0.54, relwidth=0.26, height=50)

clear_btn = Button(root, text="Clear", font=("Segoe UI", 14, "bold"),
                   bg="#cccccc", fg="#333", activebackground="#bbbbbb",
                   activeforeground="#000", bd=0, relief=FLAT, cursor="hand2",
                   command=clear_text)
clear_btn.place(relx=0.54, rely=0.54, relwidth=0.26, height=50)

Label(root, text="Translated Text", font=("Segoe UI", 16, "bold"),
      fg="#1e3c72", bg="#f4f6f9").place(relx=0.04, rely=0.63)

dest_txt = Text(root, font=("Segoe UI", 14), wrap=WORD, bd=2, relief=GROOVE,
                bg="#ffffff", fg="#333333")
dest_txt.place(relx=0.04, rely=0.67, relwidth=0.92, relheight=0.22)

Label(root, text="                       Powered by Souvik", font=("Segoe UI", 10),
      fg="#888888", bg="#f4f6f9").place(relx=0.37, rely=0.93)

root.bind("<Return>", lambda event: data())

root.mainloop()
