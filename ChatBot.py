import tkinter as tk
from tkinter import scrolledtext
import google.generativeai as genai

# GEMINI API CONFIGURATION
genai.configure(api_key="YOUR_API_KEY")

generation_config = {
    "temperature": 0.9,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 2048,
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-pro",
    generation_config=generation_config,
)

history = []


class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gemini AI Chatbot")
        self.root.geometry("900x650")
        self.root.configure(bg="#1e1e1e")

        # Header
        header = tk.Label(
            root,
            text="🤖 Gemini AI Chatbot",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="white",
            pady=10
        )
        header.pack()

        # Chat Area
        self.chat_area = scrolledtext.ScrolledText(
            root,
            wrap=tk.WORD,
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="white",
            insertbackground="white",
            state=tk.DISABLED
        )

        self.chat_area.pack(
            padx=15,
            pady=10,
            fill=tk.BOTH,
            expand=True
        )

        # Message styles
        self.chat_area.tag_config(
            "user",
            foreground="#4FC3F7",
            font=("Arial", 11, "bold")
        )

        self.chat_area.tag_config(
            "bot",
            foreground="#81C784",
            font=("Arial", 11)
        )

        self.chat_area.tag_config(
            "error",
            foreground="red"
        )

        # Bottom Frame
        bottom_frame = tk.Frame(root, bg="#1e1e1e")
        bottom_frame.pack(fill=tk.X, padx=10, pady=10)

        self.entry_msg = tk.StringVar()

        self.entry_box = tk.Entry(
            bottom_frame,
            textvariable=self.entry_msg,
            font=("Arial", 12),
            bg="#2d2d2d",
            fg="white",
            insertbackground="white"
        )

        self.entry_box.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=(0, 10)
        )

        self.entry_box.bind("<Return>", self.send_msg)

        self.send_button = tk.Button(
            bottom_frame,
            text="Send",
            command=self.send_msg,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20
        )

        self.send_button.pack(side=tk.RIGHT)

        # Status Bar
        self.status = tk.Label(
            root,
            text="Ready",
            anchor="w",
            bg="#121212",
            fg="lightgreen"
        )

        self.status.pack(fill=tk.X)

    def add_message(self, sender, message, tag):

        self.chat_area.config(state=tk.NORMAL)

        self.chat_area.insert(
            tk.END,
            f"{sender}\n",
            tag
        )

        self.chat_area.insert(
            tk.END,
            f"{message}\n\n"
        )

        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.yview(tk.END)

    def send_msg(self, event=None):

        msg = self.entry_msg.get().strip()

        if not msg:
            return

        self.add_message("👤 You:", msg, "user")

        self.entry_msg.set("")
        self.status.config(text="Gemini is typing...")
        self.root.update()

        try:
            global history

            chat_session = model.start_chat(
                history=history
            )

            response = chat_session.send_message(msg)

            bot_reply = response.text

            self.add_message(
                "🤖 Gemini:",
                bot_reply,
                "bot"
            )

            history.append(
                {
                    "role": "user",
                    "parts": [msg]
                }
            )

            history.append(
                {
                    "role": "model",
                    "parts": [bot_reply]
                }
            )

            self.status.config(text="Ready")

        except Exception as e:

            self.add_message(
                "⚠ Error:",
                str(e),
                "error"
            )

            self.status.config(text="Error")


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()