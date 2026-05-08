import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import random


# =====================================================
# GLOBAL VARIABLE
# =====================================================

user_name = ""


# =====================================================
# CHATBOT RESPONSES
# =====================================================

responses = {

    "hello": [
        "Hello! 👋",
        "Hi there!",
        "Hey! How can I help you today?"
    ],

    "hi": [
        "Hi!",
        "Hello!",
        "Hey there!"
    ],

    "how are you": [
        "I'm functioning perfectly! 😄",
        "Doing great!",
        "All systems operational."
    ],

    "your name": [
        "I am a Rule-Based AI Chatbot.",
        "You can call me AI Assistant."
    ],

    "python": [
        "Python is a high-level programming language.",
        "Python is widely used in AI and Data Science."
    ],

    "java": [
        "Java is an object-oriented programming language.",
        "Java is commonly used for backend development."
    ],

    "ai": [
        "Artificial Intelligence simulates human intelligence.",
        "AI helps machines learn and make decisions."
    ],

    "machine learning": [
        "Machine Learning enables systems to learn from data.",
        "ML is a subset of Artificial Intelligence."
    ],

    "study": [
        "Consistency is more important than motivation.",
        "Practice daily for better learning."
    ],

    "project": [
        "Building projects improves real-world skills.",
        "Projects strengthen your resume and portfolio."
    ],

    "internship": [
        "Internships help you gain practical experience.",
        "Real projects matter more than certificates alone."
    ],

    "weather": [
        "I cannot check live weather currently.",
        "Weather API integration can be added later."
    ],

    "bye": [
        "Goodbye! 👋",
        "See you soon!",
        "Have a wonderful day!"
    ]
}


# =====================================================
# GET RESPONSE
# =====================================================

def get_response(user_message):

    global user_name

    user_message = user_message.lower()

    # ==========================================
    # NAME DETECTION
    # ==========================================

    if "my name is" in user_message:

        name = user_message.replace(
            "my name is",
            ""
        ).strip()

        user_name = name.title()

        return f"Nice to meet you, {user_name}! 😊"

    # ==========================================
    # GREETING USING NAME
    # ==========================================

    if user_name != "":

        if "hello" in user_message or "hi" in user_message:

            return f"Hello {user_name}! 👋"

    # ==========================================
    # RULE BASED LOGIC SECTION+
    # ==========================================

    for keyword in responses:

        if keyword in user_message:

            reply = random.choice(
                responses[keyword]
            )

            if user_name != "":

                return f"{reply} {user_name}"

            return reply

    return "Sorry, I didn't understand that."


# =====================================================
# SEND MESSAGE
# =====================================================

def send_message():

    user_message = user_input.get()

    if user_message.strip() == "":
        return

    current_time = datetime.now().strftime("%H:%M")

    chat_area.config(state=tk.NORMAL)

    # ==========================================
    # USER MESSAGE
    # ==========================================

    chat_area.insert(
        tk.END,
        f"\nYou ({current_time}): {user_message}\n",
        "user"
    )

    # ==========================================
    # BOT REPLY
    # ==========================================

    bot_reply = get_response(user_message)

    chat_area.insert(
        tk.END,
        f"Bot ({current_time}): {bot_reply}\n",
        "bot"
    )

    chat_area.config(state=tk.DISABLED)

    chat_area.yview(tk.END)

    user_input.delete(0, tk.END)


# =====================================================
# MAIN WINDOW
# =====================================================

root = tk.Tk()

root.title("Professional AI Chatbot")

root.geometry("700x600")

root.configure(bg="#0f172a")


# =====================================================
# HEADER
# =====================================================

header = tk.Label(
    root,
    text="AI Student Assistant Chatbot",
    bg="#0f172a",
    fg="white",
    font=("Helvetica", 20, "bold"),
    pady=15
)

header.pack()


# =====================================================
# CHAT AREA
# =====================================================

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    padx=10,
    pady=10
)

chat_area.pack(
    padx=20,
    pady=10,
    fill=tk.BOTH,
    expand=True
)

chat_area.config(state=tk.DISABLED)

chat_area.tag_config(
    "user",
    foreground="#38bdf8"
)

chat_area.tag_config(
    "bot",
    foreground="#22c55e"
)


# =====================================================
# INPUT FRAME
# =====================================================

input_frame = tk.Frame(
    root,
    bg="#144bcd"
)

input_frame.pack(
    fill=tk.X,
    padx=20,
    pady=10
)


# =====================================================
# USER INPUT
# =====================================================

user_input = tk.Entry(
    input_frame,
    font=("Arial", 14),
    bg="#334155",
    fg="white",
    insertbackground="white"
)

user_input.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=(0, 10),
    ipady=8
)


# =====================================================
# SEND BUTTON
# =====================================================

send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#22c55e",
    fg="white",
    padx=20,
    pady=8,
    command=send_message,
    borderwidth=0,
    cursor="hand2"
)

send_button.pack(side=tk.RIGHT)


# =====================================================
# ENTER KEY SUPPORT
# =====================================================

root.bind(
    "<Return>",
    lambda event: send_message()
)


# =====================================================
# WELCOME MESSAGE
# =====================================================

chat_area.config(state=tk.NORMAL)

chat_area.insert(
    tk.END,
    "Bot: Hello! 👋 What is your name?\n",
    "bot"
)

chat_area.config(state=tk.DISABLED)


# =====================================================
# RUN APPLICATION
# =====================================================

root.mainloop()