
import tkinter as tk
from tkinter import ttk


class UnderwaterRefractionToy:
    def __init__(self, root):
        self.root = root
        self.root.title("Underwater Glass Refraction Toy")
        self.root.geometry("1000x720")
        self.root.configure(bg="#e8f5f9")
        self.root.resizable(False, False)

        self.object_position = tk.IntVar(value=50)
        self.distortion = tk.IntVar(value=15)

        self.create_header()
        self.create_controls()
        self.create_preview()
        self.create_status()
        self.draw_scene()

    def create_header(self):
        header = tk.Frame(self.root, bg="#e8f5f9")
        header.pack(fill="x", pady=15)

        tk.Label(
            header,
            text="🌊 Underwater Glass Refraction Toy",
            font=("Arial", 23, "bold"),
            bg="#e8f5f9",
            fg="#075985"
        ).pack()

        tk.Label(
            header,
            text="Explore how objects appear through a glass-water boundary",
            font=("Arial", 11),
            bg="#e8f5f9",
            fg="#47758a"
        ).pack(pady=5)

    def create_controls(self):
        control = tk.Frame(
            self.root,
            bg="white",
            padx=20,
            pady=12,
            highlightbackground="#b5dce8",
            highlightthickness=1
        )
        control.pack(fill="x", padx=35, pady=8)

        tk.Label(
            control,
            text="Object Position",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#075985"
        ).grid(row=0, column=0, sticky="w")

        self.position_slider = ttk.Scale(
            control,
            from_=0,
            to=100,
            variable=self.object_position,
            command=self.slider_changed,
            length=330
        )
        self.position_slider.grid(
            row=0, column=1, padx=15, pady=8
        )

        self.position_value = tk.Label(
            control,
            text="50%",
            bg="white",
            fg="#075985",
            font=("Arial", 10, "bold")
        )
        self.position_value.grid(row=0, column=2)

        tk.Label(
            control,
            text="Refraction Distortion",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#075985"
        ).grid(row=1, column=0, sticky="w")

        self.distortion_slider = ttk.Scale(
            control,
            from_=0,
            to=40,
            variable=self.distortion,
            command=self.slider_changed,
            length=330
        )
        self.distortion_slider.grid(
            row=1, column=1, padx=15, pady=8
        )

        self.distortion_value = tk.Label(
            control,
            text="15",
            bg="white",
            fg="#075985",
            font=("Arial", 10, "bold")
        )
        self.distortion_value.grid(row=1, column=2)

        tk.Button(
            control,
            text="Reset",
            command=self.reset,
            bg="#0284c7",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=20,
            pady=7,
            cursor="hand2"
        ).grid(row=0, column=3, rowspan=2, padx=20)

    def create_preview(self):
        self.canvas = tk.Canvas(
            self.root,
            width=920,
            height=410,
            bg="white",
            highlightthickness=2,
            highlightbackground="#82bfd0"
        )
        self.canvas.pack(pady=12)

    def create_status(self):
        self.status = tk.Label(
            self.root,
            text="Move the sliders to explore the simulated refraction effect.",
            font=("Arial", 11, "bold"),
            bg="#e8f5f9",
            fg="#075985"
        )
        self.status.pack(pady=8)

        tk.Label(
            self.root,
            text="Left: Original View     |     Right: Refracted View",
            font=("Arial", 10),
            bg="#e8f5f9",
            fg="#47758a"
        ).pack()

    def draw_panel(self, x1, title, refracted=False):
        x2 = x1 + 440

        # Panel background
        self.canvas.create_rectangle(
            x1, 10, x2, 400,
            fill="#e8f8fc",
            outline="#7bb7c9",
            width=2
        )

        self.canvas.create_text(
            (x1 + x2) / 2,
            35,
            text=title,
            font=("Arial", 15, "bold"),
            fill="#075985"
        )

        # Air region
        self.canvas.create_rectangle(
            x1 + 2, 55, x2 - 2, 190,
            fill="#dff5fa",
            outline=""
        )

        # Water region
        self.canvas.create_rectangle(
            x1 + 2, 190, x2 - 2, 398,
            fill="#4cb9d4",
            outline=""
        )

        # Water surface
        self.canvas.create_line(
            x1 + 2, 190, x2 - 2, 190,
            fill="#087eaa",
            width=4
        )

        self.canvas.create_text(
            x1 + 55, 95,
            text="AIR",
            font=("Arial", 10, "bold"),
            fill="#47758a"
        )

        self.canvas.create_text(
            x1 + 55, 220,
            text="WATER",
            font=("Arial", 10, "bold"),
            fill="white"
        )

        # Glass boundary
        self.canvas.create_rectangle(
            x1 + 2, 180, x2 - 2, 198,
            fill="#c7f2f4",
            outline="#ffffff",
            width=2
        )

        # Bubbles
        for bx, by in [
            (x1 + 60, 280),
            (x1 + 350, 260),
            (x1 + 300, 330),
            (x1 + 120, 350)
        ]:
            self.canvas.create_oval(
                bx, by, bx + 13, by + 13,
                outline="white",
                width=2
            )

        # Object position
        object_x = x1 + 55 + (
            self.object_position.get() / 100
        ) * 330

        original_y = 285

        offset = self.distortion.get() if refracted else 0

        apparent_y = original_y - offset
        apparent_x = object_x + (offset * 0.6 if refracted else 0)

        # Draw light ray
        self.canvas.create_line(
            object_x,
            original_y,
            object_x,
            190,
            fill="#fff5a5",
            width=2,
            dash=(5, 3)
        )

        if refracted:
            self.canvas.create_line(
                object_x,
                190,
                apparent_x,
                125,
                fill="#fff5a5",
                width=2,
                dash=(5, 3)
            )

            self.canvas.create_text(
                x1 + 220,
                365,
                text="Simulated apparent position",
                font=("Arial", 9),
                fill="white"
            )

        # Draw object
        self.canvas.create_oval(
            object_x - 24,
            original_y - 24,
            object_x + 24,
            original_y + 24,
            fill="#f97316",
            outline="#a33b08",
            width=3
        )

        self.canvas.create_oval(
            object_x - 10,
            original_y - 10,
            object_x - 3,
            original_y - 3,
            fill="white",
            outline=""
        )

        if refracted:
            # Draw apparent object
            self.canvas.create_oval(
                apparent_x - 24,
                apparent_y - 24,
                apparent_x + 24,
                apparent_y + 24,
                outline="#fff2a6",
                width=3,
                dash=(4, 3)
            )

            self.canvas.create_text(
                apparent_x,
                apparent_y,
                text="A",
                font=("Arial", 12, "bold"),
                fill="white"
            )

        else:
            self.canvas.create_text(
                object_x,
                original_y + 42,
                text="Actual Object",
                font=("Arial", 9, "bold"),
                fill="white"
            )

    def draw_scene(self):
        self.canvas.delete("all")

        self.draw_panel(10, "ORIGINAL VIEW", False)
        self.draw_panel(470, "REFRACTED VIEW", True)

        self.canvas.create_line(
            460, 10, 460, 400,
            fill="#ffffff",
            width=3
        )

    def slider_changed(self, value=None):
        self.position_value.config(
            text=f"{self.object_position.get()}%"
        )

        self.distortion_value.config(
            text=str(self.distortion.get())
        )

        self.draw_scene()

        if self.distortion.get() == 0:
            self.status.config(
                text="No distortion: both views show the same position."
            )
        else:
            self.status.config(
                text="Refraction effect updated! Compare both views."
            )

    def reset(self):
        self.object_position.set(50)
        self.distortion.set(15)

        self.position_value.config(text="50%")
        self.distortion_value.config(text="15")

        self.draw_scene()

        self.status.config(
            text="Settings restored to their default values."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = UnderwaterRefractionToy(root)
    root.mainloop()
