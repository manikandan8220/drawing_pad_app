import tkinter as tk
from tkinter import ttk, messagebox

class DrawingPadApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Drawing Pad")
        self.root.geometry("800x500")

        # Shape selection
        tk.Label(root, text="Select Shape:").pack(anchor="w", padx=10, pady=2)
        self.shape_var = tk.StringVar()
        self.shape_combo = ttk.Combobox(root, textvariable=self.shape_var, values=["Rectangle", "Oval", "Line"], state="readonly")
        self.shape_combo.current(0)
        self.shape_combo.pack(anchor="w", padx=10, pady=2)

        # Size selection
        tk.Label(root, text="Select Size:").pack(anchor="w", padx=10, pady=2)
        self.size_var = tk.IntVar(value=50)
        self.size_spin = tk.Spinbox(root, from_=10, to=200, textvariable=self.size_var, width=5)
        self.size_spin.pack(anchor="w", padx=10, pady=2)

        # Canvas
        self.canvas = tk.Canvas(root, bg="white", width=500, height=400, relief="solid", borderwidth=1)
        self.canvas.pack(side="left", padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.draw_shape)

        # Listbox + Scrollbar
        frame = tk.Frame(root)
        frame.pack(side="right", fill="y", padx=10, pady=10)

        tk.Label(frame, text="Shapes List").pack()

        self.scrollbar = tk.Scrollbar(frame)
        self.scrollbar.pack(side="right", fill="y")

        self.shape_listbox = tk.Listbox(frame, width=25, yscrollcommand=self.scrollbar.set)
        self.shape_listbox.pack(side="left", fill="y")

        self.scrollbar.config(command=self.shape_listbox.yview)

    def draw_shape(self, event):
        shape = self.shape_var.get()
        size = self.size_var.get()

        if not shape or size <= 0:
            messagebox.showerror("Error", "Please select valid shape and size")
            return

        x, y = event.x, event.y
        half = size // 2

        # Animate: grow effect
        for s in range(5, size + 1, 5):
            self.canvas.delete("temp")
            if shape == "Rectangle":
                self.canvas.create_rectangle(x - s, y - s, x + s, y + s, outline="blue", tags="temp")
            elif shape == "Oval":
                self.canvas.create_oval(x - s, y - s, x + s, y + s, outline="green", tags="temp")
            elif shape == "Line":
                self.canvas.create_line(x - s, y - s, x + s, y + s, fill="red", tags="temp")
            self.root.update()
            self.root.after(20)

        # Final draw (permanent)
        if shape == "Rectangle":
            self.canvas.create_rectangle(x - half, y - half, x + half, y + half, outline="blue", width=2)
        elif shape == "Oval":
            self.canvas.create_oval(x - half, y - half, x + half, y + half, outline="green", width=2)
        elif shape == "Line":
            self.canvas.create_line(x - half, y - half, x + half, y + half, fill="red", width=2)

        # Add to listbox
        self.shape_listbox.insert(tk.END, f"{shape} at ({x},{y}) size {size}")


if __name__ == "__main__":
    root = tk.Tk()
    app = DrawingPadApp(root)
    root.mainloop()
