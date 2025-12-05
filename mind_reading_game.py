import tkinter as tk
from tkinter import messagebox

steps = [
    "Think any number in your mind.\n\nTap NEXT when you are ready.",
    "Now imagine your friend Mr. A gives you the SAME number.\n\nTap NEXT after you imagine it.",
    "Add the number you got from Mr. A to your own number.\n\n(Total = YOU + MR A)\n\nTap NEXT when done.",
    "Now add 12 from me to that total.\n\nTap NEXT when done.",
    "Now you have a total of YOU + MR A + ME.\n\nMake HALF of that total.\n\nTap NEXT when done.",
    "Now throw away (forget) half of the total.\n\nTap NEXT when done.",
    "Now give back Mr. A's part that you took from him.\n\nTap NEXT when done.",
]

class MindReadingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mind Reading Game")
        self.root.geometry("400x350")

        self.step_index = -1  # -1 means start screen

        self.title_label = tk.Label(
            root,
            text="MIND READING GAME\nI CAN READ YOUR MIND",
            font=("Arial", 14, "bold"),
            justify="center"
        )
        self.title_label.pack(pady=10)

        self.text_label = tk.Label(
            root,
            text="Press START to begin.",
            font=("Arial", 11),
            wraplength=360,
            justify="left"
        )
        self.text_label.pack(pady=20)

        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=10)

        self.start_button = tk.Button(
            self.button_frame,
            text="START",
            width=10,
            command=self.start_game
        )
        self.start_button.grid(row=0, column=0, padx=5)

        self.next_button = tk.Button(
            self.button_frame,
            text="NEXT",
            width=10,
            state="disabled",
            command=self.next_step
        )
        self.next_button.grid(row=0, column=1, padx=5)

        self.exit_button = tk.Button(
            root,
            text="EXIT",
            width=10,
            command=root.quit
        )
        self.exit_button.pack(pady=10)

    def start_game(self):
        self.step_index = 0
        self.text_label.config(text=steps[self.step_index])
        self.start_button.config(state="disabled")
        self.next_button.config(state="normal")

    def next_step(self):
        self.step_index += 1

        if self.step_index < len(steps):
            self.text_label.config(text=steps[self.step_index])
        else:
            # Final mind-reading message
            messagebox.showinfo(
                "Result",
                "The number you have left is 6 😁"
            )
            ask = messagebox.askyesno(
                "Was I right?",
                "Was I correct? Is your number 6?"
            )
            if ask:
                messagebox.showinfo("Thank you", "Thank you! Have a good day 😊")
            else:
                messagebox.showinfo("Oops", "No problem, you can retry the game!")
            # Reset to start screen
            self.reset_game()

    def reset_game(self):
        self.step_index = -1
        self.text_label.config(text="Press START to play again.")
        self.start_button.config(state="normal")
        self.next_button.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = MindReadingGame(root)
    root.mainloop()
