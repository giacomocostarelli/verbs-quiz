import tkinter as tk
from tkinter import ttk
import csv
import random

import sys
import os

if getattr(sys, 'frozen', False):
    # Se è eseguibile PyInstaller
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILE_CSV = os.path.join(BASE_DIR, "verbi_passato_remoto.csv")

BG_COLOR = "#0f172a"
CARD_COLOR = "#1e293b"
TEXT_COLOR = "#f1f5f9"
ACCENT = "#3b82f6"
SUCCESS = "#10b981"
ERROR = "#ef4444"
ACCENT_LIGHT = "#60a5fa"

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Passato Remoto Quiz")
        self.root.geometry("800x700")
        self.root.configure(bg=BG_COLOR)
        
        self.waiting_for_click = False

        self.load_data()
        self.build_ui()
        self.start_quiz()

    def load_data(self):
        self.data = []
        with open(FILE_CSV, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                verbo = row["verbo"]
                for pronome in ["io", "tu", "lui/lei", "noi", "voi", "loro"]:
                    risposta = row[pronome].split("/")[0].strip()
                    self.data.append((verbo, pronome, risposta))

    def build_ui(self):
        # Header con contatore
        self.header = tk.Frame(self.root, bg=BG_COLOR)
        self.header.pack(pady=8, padx=20, fill="x")
        
        self.label_counter = tk.Label(
            self.header, text="", font=("Segoe UI", 12, "bold"),
            bg=BG_COLOR, fg=ACCENT_LIGHT
        )
        self.label_counter.pack()
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress = ttk.Progressbar(
            self.root, variable=self.progress_var, maximum=15, 
            length=400, mode='determinate'
        )
        self.progress.pack(pady=(0, 8), padx=20, fill="x")
        
        # Card principale
        self.card = tk.Frame(self.root, bg=CARD_COLOR, padx=30, pady=30)
        self.card.pack(fill="both", expand=True, padx=15, pady=15)

        self.label_verbo = tk.Label(
            self.card, text="", font=("Segoe UI", 28, "bold"),
            bg=CARD_COLOR, fg=ACCENT
        )
        self.label_verbo.pack(pady=15)

        self.label_pronome = tk.Label(
            self.card, text="", font=("Segoe UI", 18),
            bg=CARD_COLOR, fg=TEXT_COLOR
        )
        self.label_pronome.pack(pady=10)

        self.entry = tk.Entry(
            self.card, font=("Segoe UI", 16),
            justify="center", bg="#334155", fg=TEXT_COLOR,
            insertbackground=ACCENT, border=0
        )
        self.entry.pack(pady=15, ipady=8, fill="x")
        self.entry.bind("<Return>", lambda e: self.check_answer())

        # Pulsanti
        self.buttons_frame = tk.Frame(self.card, bg=CARD_COLOR)
        self.buttons_frame.pack(pady=10, fill="x")

        self.btn_submit = tk.Button(
            self.buttons_frame, text="Invia", bg=ACCENT, fg="white",
            font=("Segoe UI", 12, "bold"), command=self.check_answer,
            border=0, padx=20, pady=8, cursor="hand2"
        )
        self.btn_submit.pack(side="left", padx=5, fill="x", expand=True)

        self.btn_skip = tk.Button(
            self.buttons_frame, text="Non lo so", bg="#475569", fg="white",
            font=("Segoe UI", 12, "bold"), command=self.skip,
            border=0, padx=20, pady=8, cursor="hand2"
        )
        self.btn_skip.pack(side="left", padx=5, fill="x", expand=True)

        self.feedback = tk.Label(
            self.card, text="", font=("Segoe UI", 14, "bold"),
            bg=CARD_COLOR
        )
        self.feedback.pack(pady=15)

        self.btn_continue = tk.Button(
            self.card, text="Continua →", bg=ACCENT, fg="white",
            font=("Segoe UI", 12, "bold"), command=self.continue_to_next,
            border=0, padx=20, pady=8, cursor="hand2"
        )
        self.btn_continue.pack(pady=5, fill="x")
        self.btn_continue.pack_forget()

        self.btn_restart = tk.Button(
            self.card, text="Ricomincia", bg=ACCENT, fg="white",
            font=("Segoe UI", 12, "bold"), command=self.start_quiz,
            border=0, padx=20, pady=8, cursor="hand2"
        )
        self.btn_restart.pack(pady=10, fill="x")
        self.btn_restart.pack_forget()

    def start_quiz(self):
        self.questions = random.sample(self.data, 15)
        self.index = 0
        self.score = 0
        self.btn_restart.pack_forget()
        self.next_question()

    def next_question(self):
        if self.index >= len(self.questions):
            self.end_quiz()
            return

        self.current = self.questions[self.index]
        verbo, pronome, _ = self.current

        self.label_verbo.config(text=verbo)
        self.label_pronome.config(text=pronome)
        self.label_counter.config(text=f"Domanda {self.index + 1} / 15")
        self.progress_var.set(self.index)
        
        self.entry.delete(0, tk.END)
        self.feedback.config(text="", fg=TEXT_COLOR)
        self.entry.config(state="normal")
        self.btn_submit.config(state="normal")
        self.btn_skip.config(state="normal")
        self.btn_continue.pack_forget()
        self.buttons_frame.pack(pady=10, fill="x")
        self.waiting_for_click = False
        self.entry.focus()

    def check_answer(self):
        if self.waiting_for_click:
            return
            
        user = self.entry.get().strip().lower()
        correct = self.current[2].lower()

        if user == correct:
            self.score += 1
            self.feedback.config(text="✓ Corretto!", fg=SUCCESS)
        else:
            self.feedback.config(text=f"✗ Sbagliato → {correct}", fg=ERROR)

        self.entry.config(state="disabled")
        self.btn_submit.config(state="disabled")
        self.btn_skip.config(state="disabled")
        self.buttons_frame.pack_forget()
        self.btn_continue.pack(pady=5, fill="x")
        self.waiting_for_click = True

    def skip(self):
        if self.waiting_for_click:
            return
            
        correct = self.current[2]
        self.feedback.config(text=f"Risposta: {correct}", fg=ACCENT_LIGHT)
        
        self.entry.config(state="disabled")
        self.btn_submit.config(state="disabled")
        self.btn_skip.config(state="disabled")
        self.buttons_frame.pack_forget()
        self.btn_continue.pack(pady=5, fill="x")
        self.waiting_for_click = True

    def continue_to_next(self):
        self.index += 1
        self.next_question()

    def end_quiz(self):
        voto = round((self.score / 15) * 10, 1)
        self.label_counter.config(text="Quiz Completato!")
        self.progress_var.set(15)
        self.label_verbo.config(text="Fine!")
        self.label_pronome.config(text=f"Voto: {voto} / 10")
        self.feedback.config(text=f"Hai risposto correttamente {self.score} / 15 domande", fg=SUCCESS)
        self.entry.pack_forget()
        self.buttons_frame.pack_forget()
        self.btn_continue.pack_forget()
        self.btn_restart.pack(pady=10, fill="x")

root = tk.Tk()
app = QuizApp(root)
root.mainloop()