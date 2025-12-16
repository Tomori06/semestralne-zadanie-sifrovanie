import tkinter as tk
import random
from tkinter import messagebox


def mod26_inv(a):
    a = a % 26
    for i in range(1, 26):
        if (a * i) % 26 == 1:
            return i
    return None


def matrix_mod_inv(matrix):
    n = len(matrix)

    if n == 2:
        a, b = matrix[0]
        c, d = matrix[1]
        det = (a*d - b*c) % 26
        inv_det = mod26_inv(det)
        if inv_det is None:
            return None
        return [
            [(d * inv_det) % 26, (-b * inv_det) % 26],
            [(-c * inv_det) % 26, (a * inv_det) % 26]
        ]

    elif n == 3:
        a, b, c = matrix[0]
        d, e, f = matrix[1]
        g, h, i = matrix[2]
        det = (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % 26
        inv_det = mod26_inv(det)
        if inv_det is None:
            return None

        adj = [
            [(e*i - f*h), -(b*i - c*h), (b*f - c*e)],
            [-(d*i - f*g), (a*i - c*g), -(a*f - c*d)],
            [(d*h - e*g), -(a*h - b*g), (a*e - b*d)]
        ]

        inv_matrix = [[(adj[r][c] * inv_det) % 26 for c in range(3)]
                      for r in range(3)]
        for r in range(3):
            for c in range(3):
                inv_matrix[r][c] = inv_matrix[r][c] % 26
        return inv_matrix
    else:
        messagebox.showerror("Error", "Nepodporovany typ matice")
        return None


def text_to_numbers(text):
    return [ord(c.upper()) - ord('A') for c in text if c.isalpha()]


def numbers_to_text(numbers):
    return ''.join([chr(n + ord('A')) for n in numbers])


def encrypt(plaintext, key_matrix):
    n = len(key_matrix)
    numbers = text_to_numbers(plaintext)
    while len(numbers) % n != 0:
        numbers.append(23)
    ciphertext_numbers = []
    for i in range(0, len(numbers), n):
        block = numbers[i:i+n]
        result_block = [sum(key_matrix[row][col] * block[col]
                            for col in range(n)) % 26 for row in range(n)]
        ciphertext_numbers.extend(result_block)
    return numbers_to_text(ciphertext_numbers)


def decrypt(ciphertext, key_matrix):
    inv_matrix = matrix_mod_inv(key_matrix)
    if inv_matrix is None:
        return "ERROR: Klucova matica nie je invertovatelna"
    n = len(key_matrix)
    numbers = text_to_numbers(ciphertext)
    plaintext_numbers = []
    for i in range(0, len(numbers), n):
        block = numbers[i:i+n]
        result_block = [sum(inv_matrix[row][col] * block[col]
                            for col in range(n)) % 26 for row in range(n)]
        plaintext_numbers.extend(result_block)
    return numbers_to_text(plaintext_numbers)


root = tk.Tk()
root.title("Hill Cipher")

matrix_widgets = []
matrix_size = 2


def create_matrix(n):
    global matrix_widgets, matrix_size
    matrix_size = n
    for row in matrix_widgets:
        for widget in row:
            widget.destroy()
    matrix_widgets = []

    tk.Label(root, text=f"Kluc matice: {n}x{n}").grid(
        row=1, column=0, columnspan=n)

    for i in range(n):
        row_entries = []
        for j in range(n):
            e = tk.Entry(root, width=5)
            e.grid(row=2+i, column=j)
            row_entries.append(e)
        matrix_widgets.append(row_entries)


def randomNum():
    for row in matrix_widgets:
        for widget in row:
            widget.delete(0, tk.END)
            widget.insert(0, random.randint(0, 25))


def run_encrypt():
    try:
        key = [[int(widget.get()) for widget in row] for row in matrix_widgets]
        text = input_text.get("1.0", tk.END).strip()
        result = encrypt(text, key)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result)
    except Exception as e:
        messagebox.showerror("Error", str(e))


def run_decrypt():
    try:
        key = [[int(widget.get()) for widget in row] for row in matrix_widgets]
        text = input_text.get("1.0", tk.END).strip()
        result = decrypt(text, key)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result)
    except Exception as e:
        messagebox.showerror("Error", str(e))


tk.Button(root, text="2x2 Matica",
          command=lambda: create_matrix(2)).grid(row=0, column=0)
tk.Button(root, text="3x3 Matica",
          command=lambda: create_matrix(3)).grid(row=0, column=1)

tk.Button(root, text="Random cisla", command=randomNum).grid(
    row=5, column=0, columnspan=2, pady=5)

tk.Label(root, text="Vstupny text:").grid(row=6, column=0, columnspan=2)
input_text = tk.Text(root, height=4, width=30)
input_text.grid(row=7, column=0, columnspan=2)

tk.Button(root, text="Sifrovat", command=run_encrypt).grid(row=8, column=0)
tk.Button(root, text="Desifrovat", command=run_decrypt).grid(row=8, column=1)

tk.Label(root, text="Vysledok:").grid(row=9, column=0, columnspan=2)
output_text = tk.Text(root, height=4, width=30)
output_text.grid(row=10, column=0, columnspan=2)

create_matrix(2)

root.mainloop()
