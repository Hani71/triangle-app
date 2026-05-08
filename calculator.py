import tkinter as tk
import math


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pro Scientific Calculator")
        self.root.geometry("420x650")
        self.root.resizable(False, False)

        # Theme
        self.dark = True
        self.bg_dark = "#1e1e1e"
        self.bg_light = "#f2f2f2"

        self.btn_dark = "#333333"
        self.btn_light = "#dddddd"

        self.text_dark = "white"
        self.text_light = "black"

        self.expression = ""

        self.create_ui()

    # ---------------- UI ----------------
    def create_ui(self):
        self.root.configure(bg=self.bg_dark)

        self.display = tk.Entry(
            self.root,
            font=("Arial", 26),
            bd=0,
            justify="right",
            bg="#2b2b2b",
            fg="white",
            insertbackground="white"
        )
        self.display.pack(fill="both", ipadx=10, ipady=25, padx=10, pady=15)

        # Buttons frame
        self.frame = tk.Frame(self.root, bg=self.bg_dark)
        self.frame.pack()

        buttons = [
            ["sin", "cos", "tan", "C"],
            ["log", "ln", "√", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["π", "0", "e", "="],
            ["Theme"]
        ]

        for r, row in enumerate(buttons):
            for c, btn in enumerate(row):
                self.create_button(btn, r, c)

    # ---------------- BUTTON ----------------
    def create_button(self, text, r, c):
        if text == "Theme":
            btn = tk.Button(
                self.frame,
                text="Toggle Theme",
                font=("Arial", 14),
                command=self.toggle_theme,
                bg="#444444",
                fg="white",
                border=0
            )
            btn.grid(row=r, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)
            return

        btn = tk.Button(
            self.frame,
            text=text,
            font=("Arial", 16),
            width=6,
            height=2,
            border=0,
            command=lambda: self.press(text)
        )

        btn.grid(row=r, column=c, padx=5, pady=5)

        # Hover effect
        btn.bind("<Enter>", lambda e: btn.config(bg="#555555"))
        btn.bind("<Leave>", lambda e: self.apply_theme(btn))

        self.apply_theme(btn)

    # ---------------- THEME ----------------
    def toggle_theme(self):
        self.dark = not self.dark

        bg = self.bg_dark if self.dark else self.bg_light
        fg = self.text_dark if self.dark else self.text_light
        btn = self.btn_dark if self.dark else self.btn_light

        self.root.configure(bg=bg)
        self.frame.configure(bg=bg)

        self.display.config(
            bg=btn,
            fg=fg,
            insertbackground=fg
        )

        for widget in self.frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.config(bg=btn, fg=fg)

    def apply_theme(self, btn):
        color = self.btn_dark if self.dark else self.btn_light
        text = self.text_dark if self.dark else self.text_light
        btn.config(bg=color, fg=text)

    # ---------------- CALCULATIONS ----------------
    def press(self, key):
        try:
            if key == "C":
                self.expression = ""
                self.display.delete(0, tk.END)

            elif key == "=":
                result = eval(self.expression)
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)
                self.expression = str(result)

            elif key == "π":
                self.expression += str(math.pi)

            elif key == "e":
                self.expression += str(math.e)

            elif key == "√":
                self.expression = str(math.sqrt(float(self.expression)))

            elif key == "sin":
                self.expression = str(math.sin(math.radians(float(self.expression))))

            elif key == "cos":
                self.expression = str(math.cos(math.radians(float(self.expression))))

            elif key == "tan":
                self.expression = str(math.tan(math.radians(float(self.expression))))

            elif key == "log":
                self.expression = str(math.log10(float(self.expression)))

            elif key == "ln":
                self.expression = str(math.log(float(self.expression)))

            else:
                self.expression += str(key)

            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)

        except:
            self.expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Error")


# ---------------- RUN APP ----------------
root = tk.Tk()
app = CalculatorApp(root)
root.mainloop()