import random
import tkinter as tk


class BouncingOrb:
    def __init__(self, canvas: tk.Canvas, width: int, height: int) -> None:
        self.canvas = canvas
        self.width = width
        self.height = height

        self.radius = random.randint(12, 36)
        x = random.randint(self.radius, self.width - self.radius)
        y = random.randint(self.radius, self.height - self.radius)

        speed = random.uniform(1.5, 4.0)
        self.dx = speed * random.choice((-1, 1))
        self.dy = speed * random.choice((-1, 1))

        color = random.choice(
            ["#ff4d6d", "#ffd166", "#06d6a0", "#4cc9f0", "#b5179e", "#f72585"]
        )
        self.item = canvas.create_oval(
            x - self.radius,
            y - self.radius,
            x + self.radius,
            y + self.radius,
            fill=color,
            outline="",
        )

    def move(self) -> None:
        x1, y1, x2, y2 = self.canvas.coords(self.item)

        if x1 <= 0 or x2 >= self.width:
            self.dx *= -1
        if y1 <= 0 or y2 >= self.height:
            self.dy *= -1

        self.canvas.move(self.item, self.dx, self.dy)


class ScreenSaver:
    def __init__(self, orb_count: int = 18, fps: int = 60) -> None:
        self.root = tk.Tk()
        self.root.title("Python Screensaver")
        self.root.configure(bg="black")
        self.root.attributes("-fullscreen", True)
        self.root.config(cursor="none")

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()

        self.canvas = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg="black",
            highlightthickness=0,
        )
        self.canvas.pack(fill="both", expand=True)

        self.orbs = [BouncingOrb(self.canvas, self.width, self.height) for _ in range(orb_count)]
        self.frame_delay = max(1, int(1000 / fps))

        self.root.bind("<Escape>", self.exit_safely)
        self.root.bind("<Motion>", self.exit_safely)
        self.root.bind("<Button>", self.exit_safely)
        self.root.bind("<Key>", self.exit_safely)

    def animate(self) -> None:
        for orb in self.orbs:
            orb.move()

        self.root.after(self.frame_delay, self.animate)

    def exit_safely(self, _event=None) -> None:
        self.root.destroy()

    def run(self) -> None:
        self.animate()
        self.root.mainloop()


if __name__ == "__main__":
    ScreenSaver(orb_count=24, fps=60).run()
