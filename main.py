import tkinter as tk
from tkinter import ttk

def simple_hash_32(message):
    """Calcule le hash FNV-1a 32-bit."""
    FNV_OFFSET_BASIS = 2166136261
    FNV_PRIME = 16777619
    MODULO = 2**32

    hash_value = FNV_OFFSET_BASIS
    data = message.encode('utf-8')

    for byte in data:
        hash_value ^= byte
        hash_value = (hash_value * FNV_PRIME) % MODULO
    
    return hash_value

def update_hash(*args):
    """Récupère le texte et met à jour l'affichage."""
    text = entry_var.get()
    h_val = simple_hash_32(text)
    
    # Affichage en décimal et en hexadécimal
    lbl_decimal.config(text=f"Décimal : {h_val}")
    lbl_hex.config(text=f"Hexadécimal : {hex(h_val).upper()}")
    lbl_bin.config(text=f"Binaire : {bin(h_val)[2:].zfill(32)}")

# --- Configuration de la fenêtre principale ---
root = tk.Tk()
root.title("Générateur de Hash 32-bit (FNV-1a)")
root.geometry("500x300")
root.resizable(False, False)

# Style
style = ttk.Style()
style.configure("TLabel", font=("Segoe UI", 10))
style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"))

main_frame = ttk.Frame(root, padding="20")
main_frame.pack(fill="both", expand=True)

# --- Entrée utilisateur ---
ttk.Label(main_frame, text="Entrez votre message :", style="Header.TLabel").pack(pady=(0, 5))
entry_var = tk.StringVar()
entry_var.trace_add("write", update_hash) # Déclenche la mise à jour à chaque touche

entry_box = ttk.Entry(main_frame, textvariable=entry_var, font=("Consolas", 12), width=40)
entry_box.pack(pady=10)
entry_box.focus()

# --- Zone d'affichage des résultats ---
result_frame = ttk.LabelFrame(main_frame, text=" Résultat du Hachage (32 bits) ", padding="10")
result_frame.pack(fill="both", expand=True, pady=10)

lbl_decimal = ttk.Label(result_frame, text="Décimal : -", font=("Consolas", 10))
lbl_decimal.pack(anchor="w", pady=2)

lbl_hex = ttk.Label(result_frame, text="Hexadécimal : -", font=("Consolas", 10), foreground="#0078D7")
lbl_hex.pack(anchor="w", pady=2)

lbl_bin = ttk.Label(result_frame, text="Binaire : -", font=("Consolas", 9), wraplength=400)
lbl_bin.pack(anchor="w", pady=2)

# Initialisation
update_hash()

root.mainloop()