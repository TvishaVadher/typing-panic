import tkinter as tk
import random

# ---------------- CONFIG ---------------- #
WIDTH, HEIGHT = 650, 520

BG_COLOR = "#f8fafc"
CANVAS_BG = "#eef2ff"
WORD_COLOR = "#6366f1"
PANIC_COLOR = "#fb7185"
HUD_COLOR = "#475569"
BORDER_COLOR = "#c7d2fe"

TEXT_FONT = ("Poppins", 18, "bold")
HUD_FONT = ("Poppins", 14, "bold")
ENTRY_FONT = ("Poppins", 20, "bold")

SPAWN_DELAY = (900, 1800)
BASE_SPEED = 1.4

WORDS = [
    "go", "run", "hit", "win", "try",
    "tap", "aim", "jet", "fun", "key",
    "jump", "play", "fast", "move", "dash",
    "score", "level", "focus", "match", "power",
    "speed", "round", "start", "timer", "boost"
]

# ---------------- APP ---------------- #
root = tk.Tk()
root.title("Typing Panic")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

# ---------------- CANVAS ---------------- #
canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT - 120,
    bg=CANVAS_BG,
    highlightthickness=0
)
canvas.pack(pady=(0, 10))

canvas.create_rectangle(
    10, 10, WIDTH - 10, HEIGHT - 140,
    outline=BORDER_COLOR,
    width=3
)

# ---------------- HUD ---------------- #
canvas.create_rectangle(
    20, 20, WIDTH - 20, 60,
    fill="#ffffff",
    outline=BORDER_COLOR,
    width=2
)

score_text = canvas.create_text(
    40, 40,
    anchor="w",
    text="Score: 0",
    fill=HUD_COLOR,
    font=HUD_FONT
)

mode_text = canvas.create_text(
    WIDTH - 40, 40,
    anchor="e",
    text="Calm Mode",
    fill="#22c55e",
    font=HUD_FONT
)

# ---------------- TYPING AREA ---------------- #
input_frame = tk.Frame(
    root,
    bg="#ffffff",
    highlightbackground=BORDER_COLOR,
    highlightthickness=2
)
input_frame.pack(pady=8)

tk.Label(
    input_frame,
    text="Type the word before it falls",
    fg=WORD_COLOR,
    bg="#ffffff",
    font=("Poppins", 12, "bold")
).pack(pady=(6, 2))

entry = tk.Entry(
    input_frame,
    font=ENTRY_FONT,
    bg="#f8fafc",
    fg=HUD_COLOR,
    insertbackground=WORD_COLOR,
    width=24,
    justify="center",
    relief="flat",
    state="disabled"   # disabled until start
)
entry.pack(pady=(0, 8))

# ---------------- GAME STATE ---------------- #
active_words = []
score = 0
panic = False
game_started = False

# ---------------- WORD CLASS ---------------- #
class FallingWord:
    def __init__(self, text):
        self.text = text
        self.x = random.randint(80, WIDTH - 80)
        self.y = 80
        self.speed = BASE_SPEED + random.uniform(0.4, 1.6)

        self.id = canvas.create_text(
            self.x, self.y,
            text=self.text,
            fill=WORD_COLOR,
            font=TEXT_FONT
        )

    def move(self):
        self.y += self.speed
        canvas.move(self.id, 0, self.speed)

    def panic_boost(self):
        self.speed += 0.03
        canvas.itemconfig(self.id, fill=PANIC_COLOR)

# ---------------- GAME FUNCTIONS ---------------- #
def spawn_word():
    if not game_started:
        return
    word = FallingWord(random.choice(WORDS))
    active_words.append(word)
    root.after(random.randint(*SPAWN_DELAY), spawn_word)

def activate_panic():
    global panic
    panic = True
    canvas.configure(bg="#ffe4e6")
    canvas.itemconfig(mode_text, text="Panic Mode", fill=PANIC_COLOR)

def game_over():
    canvas.create_rectangle(
        0, 0, WIDTH, HEIGHT,
        fill="#000000",
        stipple="gray50"
    )
    canvas.create_text(
        WIDTH // 2, HEIGHT // 2 - 20,
        text="Game Over",
        fill=PANIC_COLOR,
        font=("Poppins", 32, "bold")
    )
    canvas.create_text(
        WIDTH // 2, HEIGHT // 2 + 25,
        text=f"Final Score: {score}",
        fill="white",
        font=("Poppins", 18)
    )
    entry.config(state="disabled")

def game_loop():
    if not game_started:
        return

    for word in active_words[:]:
        word.move()
        if panic:
            word.panic_boost()

        if word.y > HEIGHT - 150:
            game_over()
            return

    if score >= 10 and not panic:
        activate_panic()

    root.after(40, game_loop)

def check_input(event):
    global score
    typed = entry.get().strip()

    for word in active_words:
        if typed == word.text:
            canvas.delete(word.id)
            active_words.remove(word)
            score += 1
            canvas.itemconfig(score_text, text=f"Score: {score}")
            entry.delete(0, tk.END)
            return

    entry.delete(0, tk.END)

# ---------------- START GAME ---------------- #
def start_game():
    global game_started
    game_started = True
    start_button.destroy()
    entry.config(state="normal")
    entry.focus()
    spawn_word()
    game_loop()

start_button = tk.Button(
    root,
    text="Start Game",
    font=("Poppins", 16, "bold"),
    bg="#6366f1",
    fg="white",
    relief="flat",
    padx=30,
    pady=10,
    cursor="hand2",
    command=start_game
)
start_button.place(relx=0.5, rely=0.5, anchor="center")

# ---------------- BINDINGS ---------------- #
entry.bind("<Return>", check_input)
root.bind("<Button-1>", lambda e: entry.focus())

# ---------------- MAINLOOP ---------------- #
root.mainloop()
