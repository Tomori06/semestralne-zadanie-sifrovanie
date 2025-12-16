import tkinter as tk
from tkinter import messagebox


def vigenere_encrypt(plaintext: str, key: str):
    result = []
    key = key.lower()

    if not key.isalpha():
        raise ValueError("Kluc musi obsahovat iba pismena.")

    key_index = 0
    key_length = len(key)

    for ch in plaintext:
        if ch.isalpha():
            shift = ord(key[key_index % key_length]) - ord('a')

            if ch.isupper():
                base = ord('A')
                new_char = chr((ord(ch) - base + shift) % 26 + base)
            else:
                base = ord('a')
                new_char = chr((ord(ch) - base + shift) % 26 + base)

            result.append(new_char)
            key_index += 1
        else:
            result.append(ch)

    return "".join(result)


def vigenere_decrypt(ciphertext: str, key: str):
    result = []
    key = key.lower()

    if not key.isalpha():
        raise ValueError("Kluc musi obsahovat iba pismena.")

    key_index = 0
    key_length = len(key)

    for ch in ciphertext:
        if ch.isalpha():
            shift = ord(key[key_index % key_length]) - ord('a')

            if ch.isupper():
                base = ord('A')
                new_char = chr((ord(ch) - base - shift) % 26 + base)
            else:
                base = ord('a')
                new_char = chr((ord(ch) - base - shift) % 26 + base)

            result.append(new_char)
            key_index += 1
        else:
            result.append(ch)

    return "".join(result)


def on_encrypt():
    text = entry_text.get("1.0", tk.END).rstrip("\n")
    key = entry_key.get()

    try:
        encrypted = vigenere_encrypt(text, key)
    except ValueError as e:
        messagebox.showerror("Chyba", str(e))
        return

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, encrypted)
    output_text.config(state="disabled")


def on_decrypt():
    text = entry_text.get("1.0", tk.END).rstrip("\n")
    key = entry_key.get()

    try:
        decrypted = vigenere_decrypt(text, key)
    except ValueError as e:
        messagebox.showerror("Chyba", str(e))
        return

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, decrypted)
    output_text.config(state="disabled")


root = tk.Tk()
root.title("Vigenerova Sifra")


label_text = tk.Label(root, text="Vstupny text:")
label_text.pack(padx=10, pady=(10, 0), anchor="w")

entry_text = tk.Text(root, height=5, width=50)
entry_text.pack(padx=10, pady=5)


frame_key = tk.Frame(root)
frame_key.pack(padx=10, pady=5, anchor="w")

label_key = tk.Label(frame_key, text="Kluc:")
label_key.pack(side=tk.LEFT)

entry_key = tk.Entry(frame_key, width=15)
entry_key.pack(side=tk.LEFT, padx=(5, 0))


frame_buttons = tk.Frame(root)
frame_buttons.pack(padx=10, pady=10)

btn_encrypt = tk.Button(frame_buttons, text="Sifrovat",
                        width=15, command=on_encrypt)
btn_encrypt.pack(side=tk.LEFT, padx=5)

btn_decrypt = tk.Button(frame_buttons, text="Desifrovat",
                        width=15, command=on_decrypt)
btn_decrypt.pack(side=tk.LEFT, padx=5)


label_output = tk.Label(root, text="Vysledok:")
label_output.pack(padx=10, pady=(10, 0), anchor="w")

output_text = tk.Text(root, height=5, width=50, state="disabled")
output_text.pack(padx=10, pady=(5, 10))


root.mainloop()
