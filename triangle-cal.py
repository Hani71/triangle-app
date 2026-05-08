import tkinter as tk
from tkinter import messagebox
import math


class TriangleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Triangle Area App")
        self.root.geometry("400x400")

        self.method = tk.StringVar(value="base")

        tk.Label(root, text="Triangle Area Calculator", font=("Arial", 16, "bold")).pack(pady=10)

        # Method selection
        tk.Radiobutton(root, text="Base & Height", variable=self.method, value="base", command=self.draw_inputs).pack()
        tk.Radiobutton(root, text="3 Sides (Heron)", variable=self.method, value="heron", command=self.draw_inputs).pack()

        self.frame = tk.Frame(root)
        self.frame.pack(pady=10)

        self.entries = {}

        tk.Button(root, text="Calculate", command=self.calculate).pack(pady=10)

        self.result = tk.Label(root, text="Result: ", font=("Arial", 14))
        self.result.pack(pady=10)

        self.draw_inputs()

    def draw_inputs(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

        self.entries.clear()

        if self.method.get() == "base":
            self.create_field("Base")
            self.create_field("Height")

        elif self.method.get() == "heron":
            self.create_field("Side A")
            self.create_field("Side B")
            self.create_field("Side C")

    def create_field(self, name):
        tk.Label(self.frame, text=name).pack()
        entry = tk.Entry(self.frame)
        entry.pack()
        self.entries[name] = entry

    def calculate(self):
        try:
            if self.method.get() == "base":
                b = float(self.entries["Base"].get())
                h = float(self.entries["Height"].get())

                if b <= 0 or h <= 0:
                    raise ValueError

                area = 0.5 * b * h

            else:
                a = float(self.entries["Side A"].get())
                b = float(self.entries["Side B"].get())
                c = float(self.entries["Side C"].get())

                if a <= 0 or b <= 0 or c <= 0:
                    raise ValueError

                # triangle validity check
                if a + b <= c or a + c <= b or b + c <= a:
                    messagebox.showerror("Error", "Invalid triangle sides")
                    return

                s = (a + b + c) / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))

            self.result.config(text=f"Result: {area:.2f}")

        except:
            messagebox.showerror("Error", "Enter valid numbers only")


root = tk.Tk()
app = TriangleApp(root)
root.mainloop()