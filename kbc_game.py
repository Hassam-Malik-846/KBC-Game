import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import sys

# --- DATA ---
questions = [
    "Which planet is known as the Red Planet?", "Who wrote 'Romeo and Juliet'?", 
    "What is the Capital of Pakistan?", "Who is the most favourite Politician of Pakistanis?",
    "Which character says the iconic line: 'I am inevitable'?", "Who is the 'King of Pop'?",
    "What is Captain America's shield made of?", "Which singer is known as 'Queen Bey'?",
    "In 'Thor: Ragnarok', who is the first person to break Thor's hammer Mjolnir?",
    "Which band sang the famous hit 'Bohemian Rhapsody'?",
    "In 'Endgame', who sacrifices themselves to get the Soul Stone?",
    "Who was the lead singer of the British band 'Nirvana'?",
    "Which Marvel character is the 'Mad Titan'?",
    "Which artist holds the record for the most Grammy wins of all time?",
    "What famous phrase does Peter Parker’s Uncle Ben say before he dies?",
    "Who was the first female artist to be inducted into the Rock and Roll Hall of Fame?",
    "In 'Infinity War', what does Thanos say it cost him after he snaps his fingers?",
    "Which rapper's real name is Marshall Mathers?",
    "Who is the only person other than Vision and Thor who lifts Mjolnir in the MCU?",
    "What was the first music video ever played on MTV?"
]

options = [
    ["Jupiter", "Earth", "Venus", "Mars"], ["Shakespeare", "Dickens", "Hemingway", "Austen"],
    ["Delhi", "Moscow", "Islamabad", "Karachi"], ["Imran Khan", "Maryam Nawaz", "Bilawal Bhutto", "Sparrow USA"],
    ["Iron Man", "Thanos", "Loki", "Ultron"], ["Elvis Presley", "Michael Jackson", "Justin Bieber", "Prince"],
    ["Adamantium", "Steel", "Vibranium", "Titanium"], ["Rihanna", "Adele", "Beyoncé", "Lady Gaga"],
    ["Loki", "Hela", "Odin", "Thanos"], ["The Beatles", "Led Zeppelin", "Queen", "Pink Floyd"],
    ["Iron Man", "Black Widow", "Hawkeye", "Nebula"], ["Kurt Cobain", "Dave Grohl", "Freddie Mercury", "Axl Rose"],
    ["Loki", "Ultron", "Thanos", "Kang"], ["Georg Solti", "Quincy Jones", "Beyoncé", "Stevie Wonder"],
    ["With great power comes great responsibility", "I can do this all day", "I am Iron Man", "Part of the journey is the end"],
    ["Aretha Franklin", "Madonna", "Tina Turner", "Dolly Parton"], ["Nothing", "Everything", "The Universe", "My Life"],
    ["Jay-Z", "Snoop Dogg", "Drake", "Eminem"], ["Hulk", "Captain America", "Black Widow", "Iron Man"],
    ["Thriller", "Take on Me", "Video Killed the Radio Star", "Money for Nothing"]
]

correct = ["D", "A", "C", "A", "B", "B", "C", "C", "B", "C", "B", "A", "C", "C", "A", "A", "B", "D", "B", "C"]

class KBCGame:
    def __init__(self, root):
        self.root = root
        self.root.title("KBC By Hassam")
        self.root.geometry("800x700")
        self.root.configure(bg="#000033")

        self.index = 0
        self.price = 0
        self.name = ""
        self.lifeline_available = True

        self.setup_name_screen()

    def setup_name_screen(self):
        self.clear_screen()
        
        # Logo Logic
        try:
            img = Image.open("kbc_logo.png")
            img = img.resize((250, 250), Image.Resampling.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(img)
            tk.Label(self.root, image=self.logo_img, bg="#000033").pack(pady=20)
        except:
            tk.Label(self.root, text="[ LOGO ]", fg="white", bg="#000033").pack(pady=20)

        tk.Label(self.root, text="WELCOME TO KBC", font=("Arial", 30, "bold"), fg="gold", bg="#000033").pack()
        tk.Label(self.root, text="Enter Your Name:", font=("Arial", 14), fg="white", bg="#000033").pack(pady=20)
        
        self.name_entry = tk.Entry(self.root, font=("Arial", 16), justify='center')
        self.name_entry.pack(pady=10)
        self.name_entry.focus_set()
        
        tk.Button(self.root, text="START GAME", command=self.start_game, 
                  bg="#008000", fg="white", font=("Arial", 14, "bold"), width=20, height=2).pack(pady=30)

    def start_game(self):
        self.name = self.name_entry.get().strip()
        if not self.name:
            self.name = "Player 1"
        self.display_question()

    def display_question(self):
        self.clear_screen()
        if self.index < len(questions):
            # Question Info
            tk.Label(self.root, text=f"Question {self.index+1} | Current Prize: {self.price}", 
                     fg="white", bg="#000033", font=("Arial", 12)).pack(pady=10)
            
            # The Question
            tk.Label(self.root, text=questions[self.index], fg="yellow", bg="#000033", 
                     font=("Arial", 18, "bold"), wraplength=700).pack(pady=30)

            # Option Buttons
            btn_frame = tk.Frame(self.root, bg="#000033")
            btn_frame.pack(pady=20)

            self.opt_buttons = []
            options_labels = ["A", "B", "C", "D"]
            for i in range(4):
                btn = tk.Button(btn_frame, text=f"{options_labels[i]}) {options[self.index][i]}", 
                                width=35, font=("Arial", 12), pady=10,
                                command=lambda l=options_labels[i]: self.check_answer(l))
                btn.grid(row=i//2, column=i%2, padx=15, pady=15)
                self.opt_buttons.append(btn)

            # Lifeline
            self.help_btn = tk.Button(self.root, text="USE 50:50 LIFELINE", bg="orange", font=("Arial", 12, "bold"),
                                      command=self.use_lifeline, width=20)
            if not self.lifeline_available:
                self.help_btn.config(state="disabled", bg="grey")
            self.help_btn.pack(pady=30)
        else:
            self.end_game()

    def use_lifeline(self):
        self.lifeline_available = False
        self.help_btn.config(state="disabled", bg="grey")
        
        correct_letter = correct[self.index]
        wrong_letters = [l for l in ["A", "B", "C", "D"] if l != correct_letter]
        kept_wrong = random.choice(wrong_letters)
        
        messagebox.showinfo("50:50 Lifeline", f"Hint: The answer is either {correct_letter} or {kept_wrong}")
        
        for btn in self.opt_buttons:
            letter = btn.cget("text")[0]
            if letter != correct_letter and letter != kept_wrong:
                btn.config(state="disabled", text="---", bg="#222244")

    def check_answer(self, choice):
        if choice == correct[self.index]:
            self.price += 1000
            messagebox.showinfo("Result", f"Sahi Jawab! Total: {self.price}")
        else:
            messagebox.showerror("Result", f"Ghalat Jawab! The correct answer was {correct[self.index]}")
        
        self.index += 1
        self.display_question()

    def end_game(self):
        self.clear_screen()
        self.save_score()
        tk.Label(self.root, text="GAME OVER", font=("Arial", 30, "bold"), fg="gold", bg="#000033").pack(pady=40)
        tk.Label(self.root, text=f"Well played, {self.name}!", font=("Arial", 20), fg="white", bg="#000033").pack()
        tk.Label(self.root, text=f"Total Prize Won: {self.price}", font=("Arial", 18, "bold"), fg="green", bg="#000033").pack(pady=20)
        
        tk.Button(self.root, text="VIEW LEADERBOARD", font=("Arial", 12), command=self.show_leaderboard, width=20).pack(pady=10)
        tk.Button(self.root, text="PLAY AGAIN", font=("Arial", 12), command=self.reset_game, width=20).pack(pady=10)
        tk.Button(self.root, text="EXIT", font=("Arial", 12), command=self.root.quit, width=20).pack(pady=10)

    def save_score(self):
        with open("Leaderboard.txt", "a") as file:
            file.write(f"Name: {self.name} | Score: {self.price}\n")

    def show_leaderboard(self):
        try:
            with open("Leaderboard.txt", "r") as file:
                scores = file.read()
            
            top = tk.Toplevel(self.root)
            top.title("Leaderboard")
            top.geometry("400x500")
            txt = tk.Text(top, font=("Arial", 12))
            txt.insert("1.0", scores if scores else "No scores yet!")
            txt.config(state="disabled")
            txt.pack(expand=True, fill="both")
        except FileNotFoundError:
            messagebox.showinfo("Leaderboard", "No data found yet.")

    def reset_game(self):
        self.index = 0
        self.price = 0
        self.lifeline_available = True
        self.setup_name_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = KBCGame(root)
    root.mainloop()