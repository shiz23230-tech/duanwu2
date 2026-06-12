from pathlib import Path
import tkinter as tk


BASE_DIR = Path(__file__).parent
IMAGE_DIR = BASE_DIR / "image"

NO_TEXTS = [
    "你再想想嘛",
    "豆沙也可以",
    "那蛋黄肉粽呢",
    "真的不考虑吗",
    "我会馋哭的",
]

NO_IMAGE_BY_COUNT = {
    0: "4.gif",
    1: "1.gif",
    2: "5.gif",
    3: "7.gif",
    4: "3.gif",
}


class ZongziApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("端午节，可以给我买粽子吗？")
        self.root.geometry("520x700")
        self.root.minsize(460, 620)
        self.root.configure(bg="#eef6ea")

        self.no_clicks = 0
        self.current_image = None

        self.container = tk.Frame(root, bg="#eef6ea")
        self.container.pack(fill="both", expand=True, padx=24, pady=24)

        self.card = tk.Frame(
            self.container,
            bg="#fffdf7",
            highlightthickness=1,
            highlightbackground="#d8e7d7",
            bd=0,
        )
        self.card.pack(fill="both", expand=True)

        self.tag_label = tk.Label(
            self.card,
            text="端午节主题",
            font=("Microsoft YaHei", 12, "bold"),
            bg="#dff1de",
            fg="#2f6b3b",
            padx=14,
            pady=6,
        )
        self.tag_label.pack(pady=(24, 12))

        self.title_label = tk.Label(
            self.card,
            text="端午节，可以给我买粽子吗？",
            font=("Microsoft YaHei", 20, "bold"),
            bg="#fffdf7",
            fg="#2d5036",
            wraplength=380,
            justify="center",
        )
        self.title_label.pack(pady=(0, 8))

        self.subtitle_label = tk.Label(
            self.card,
            text="今天想吃一只软软糯糯的粽子，拜托拜托。",
            font=("Microsoft YaHei", 11),
            bg="#fffdf7",
            fg="#55735e",
            wraplength=380,
            justify="center",
        )
        self.subtitle_label.pack(pady=(0, 18))

        self.image_label = tk.Label(self.card, bg="#fffdf7")
        self.image_label.pack(pady=(0, 12))

        self.tip_label = tk.Label(
            self.card,
            text="每点一次“不买”，我都会更努力地争取一下。",
            font=("Microsoft YaHei", 10),
            bg="#fffdf7",
            fg="#55735e",
            wraplength=380,
            justify="center",
        )
        self.tip_label.pack(pady=(0, 20))

        self.button_row = tk.Frame(self.card, bg="#fffdf7")
        self.button_row.pack(pady=(0, 12))

        self.yes_button = tk.Button(
            self.button_row,
            text="买，马上买",
            command=self.on_yes,
            bg="#3f8f53",
            fg="white",
            activebackground="#337744",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=12,
            font=("Microsoft YaHei", 14, "bold"),
        )
        self.yes_button.grid(row=0, column=0, padx=8, pady=8, sticky="ew")

        self.no_button = tk.Button(
            self.button_row,
            text="暂时不买",
            command=self.on_no,
            bg="#9fb2a6",
            fg="white",
            activebackground="#83988a",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=12,
            font=("Microsoft YaHei", 11, "bold"),
        )
        self.no_button.grid(row=0, column=1, padx=8, pady=8, sticky="ew")

        self.button_row.grid_columnconfigure(0, weight=3)
        self.button_row.grid_columnconfigure(1, weight=2)

        self.status_label = tk.Label(
            self.card,
            text="",
            font=("Microsoft YaHei", 10),
            bg="#fffdf7",
            fg="#55735e",
            wraplength=380,
            justify="center",
        )
        self.status_label.pack(pady=(4, 24))

        self.update_ui()

    def image_path_for_clicks(self) -> Path:
        if self.no_clicks >= 5:
            return IMAGE_DIR / "6.gif"
        return IMAGE_DIR / NO_IMAGE_BY_COUNT.get(self.no_clicks, "4.gif")

    def no_text_for_clicks(self) -> str:
        if self.no_clicks <= 0:
            return "暂时不买"
        return NO_TEXTS[min(self.no_clicks, len(NO_TEXTS)) - 1]

    def update_image(self, image_path: Path) -> None:
        self.current_image = tk.PhotoImage(file=str(image_path))
        self.image_label.configure(image=self.current_image)

    def update_ui(self) -> None:
        self.update_image(self.image_path_for_clicks())
        self.no_button.configure(text=self.no_text_for_clicks())

        yes_size = min(14 + self.no_clicks * 2, 26)
        yes_padx = min(18 + self.no_clicks * 8, 56)
        no_size = max(10, 11 - min(self.no_clicks, 2))

        self.yes_button.configure(font=("Microsoft YaHei", yes_size, "bold"), padx=yes_padx)
        self.no_button.configure(font=("Microsoft YaHei", no_size, "bold"))

        yes_weight = min(3 + self.no_clicks, 7)
        no_weight = max(1, 3 - min(self.no_clicks, 2))
        self.button_row.grid_columnconfigure(0, weight=yes_weight)
        self.button_row.grid_columnconfigure(1, weight=no_weight)

        if self.no_clicks == 0:
            self.status_label.configure(text="")
        else:
            self.status_label.configure(
                text=f"已经拒绝了 {self.no_clicks} 次，但我还是觉得粽子值得被认真考虑。"
            )

    def on_no(self) -> None:
        self.no_clicks += 1
        self.update_ui()

    def on_yes(self) -> None:
        self.card.pack_forget()

        success_card = tk.Frame(
            self.container,
            bg="#fffdf7",
            highlightthickness=1,
            highlightbackground="#d8e7d7",
            bd=0,
        )
        success_card.pack(fill="both", expand=True)

        tk.Label(
            success_card,
            text="端午安康",
            font=("Microsoft YaHei", 12, "bold"),
            bg="#dff1de",
            fg="#2f6b3b",
            padx=14,
            pady=6,
        ).pack(pady=(28, 14))

        tk.Label(
            success_card,
            text="好耶，那就一起去买粽子吧！",
            font=("Microsoft YaHei", 22, "bold"),
            bg="#fffdf7",
            fg="#255b31",
            wraplength=380,
            justify="center",
        ).pack(pady=(0, 10))

        tk.Label(
            success_card,
            text="甜粽咸粽都安排上，你负责点头，我负责开心。",
            font=("Microsoft YaHei", 11),
            bg="#fffdf7",
            fg="#4d6d55",
            wraplength=380,
            justify="center",
        ).pack(pady=(0, 18))

        success_image = tk.PhotoImage(file=str(IMAGE_DIR / "8.gif"))
        image_label = tk.Label(success_card, image=success_image, bg="#fffdf7")
        image_label.image = success_image
        image_label.pack(pady=(0, 22))

        tk.Button(
            success_card,
            text="再选一次",
            command=self.restart,
            bg="#3f8f53",
            fg="white",
            activebackground="#337744",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=12,
            font=("Microsoft YaHei", 13, "bold"),
        ).pack(pady=(0, 26))

        self.success_card = success_card

    def restart(self) -> None:
        self.success_card.destroy()
        self.no_clicks = 0
        self.card.pack(fill="both", expand=True)
        self.update_ui()


def main() -> None:
    root = tk.Tk()
    ZongziApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
