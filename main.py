from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from PIL import Image
import zipfile
import os

# =========================
# JADE STICKERS CONFIG
# =========================

APP_NAME = "Jade Stickers"
OUTPUT_DIR = "/sdcard/JadeStickers"
MAX_SIZE = 100 * 1024  # 100 KB limit

# 🌙 Dark Mode Colors
BG_COLOR = (0.07, 0.08, 0.09, 1)
BTN_COLOR = (0.0, 0.66, 0.42, 1)  # Jade green
TEXT_COLOR = (1, 1, 1, 1)

Window.clearcolor = BG_COLOR

# =========================
# BASE DARK LAYOUT
# =========================

class DarkBox(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*BG_COLOR)
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self.update_rect, pos=self.update_rect)

    def update_rect(self, *args):
        self.rect.size = self.size
        self.rect.pos = self.pos

# =========================
# STICKER LOGIC
# =========================

class StickerMaker(DarkBox):

    def open_picker(self):
        chooser = FileChooserIconView(
            path="/sdcard",
            filters=["*.zip"],
            size_hint=(1, 1)
        )
        popup = Popup(
            title="Select ZIP File",
            content=chooser,
            size_hint=(0.9, 0.9)
        )
        chooser.bind(
            on_submit=lambda _, sel, __: (
                popup.dismiss(),
                self.convert_zip(sel[0])
            )
        )
        popup.open()

    def convert_zip(self, zip_path):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        extract_dir = os.path.join(OUTPUT_DIR, "extracted")
        os.makedirs(extract_dir, exist_ok=True)

        with zipfile.ZipFile(zip_path, 'r') as z:
            z.extractall(extract_dir)

        count = 1
        for file in os.listdir(extract_dir):
            if file.lower().endswith((".png", ".jpg", ".jpeg")):
                img = Image.open(os.path.join(extract_dir, file)).convert("RGBA")
                img = img.resize((512, 512))
                output_file = os.path.join(
                    OUTPUT_DIR, f"sticker_{count}.webp"
                )
                img.save(output_file, "WEBP", lossless=True)
                count += 1

        Popup(
            title="Done",
            content=Label(
                text=f"{count - 1} stickers created\nSaved to:\n{OUTPUT_DIR}",
                color=TEXT_COLOR
            ),
            size_hint=(0.8, 0.4)
        ).open()

    def show_credits(self):
        credits_text = (
            "Jade Stickers\n\n"
            "Concept & Product Owner:\n"
            "Jolene Prince\n\n"
            "Application Design, Architecture,\n"
            "Python Logic, Android Build System,\n"
            "Dark Mode UI, and Technical Guidance:\n"
            "ChatGPT (OpenAI)\n\n"
            "Built with:\n"
            "• Python\n"
            "• Kivy Framework\n"
            "• Pillow Imaging Library\n\n"
            "All processing is local. No data is collected.\n\n"
            "© 2026 Jade Stickers"
        )
        Popup(
            title="Credits",
            content=Label(text=credits_text, color=TEXT_COLOR, halign="center"),
            size_hint=(0.9, 0.9)
        ).open()

# =========================
# WHATSAPP BRIDGE
# =========================

from jnius import autoclass

def add_to_whatsapp():
    PythonActivity = autoclass('org.kivy.android.PythonActivity')
    activity = PythonActivity.mActivity
    activity.addToWhatsApp()

# =========================
# APP ENTRY
# =========================

class JadeStickersApp(App):
    def build(self):
        layout = StickerMaker(
            orientation="vertical",
            padding=20,
            spacing=20
        )

        title = Label(
            text=APP_NAME,
            font_size="28sp",
            color=TEXT_COLOR,
            size_hint=(1, 0.2)
        )

        btn_convert = Button(
            text="Select ZIP & Create Stickers",
            background_normal="",
            background_color=BTN_COLOR,
            color=TEXT_COLOR,
            size_hint=(1, 0.2)
        )
        btn_convert.bind(on_press=lambda x: layout.open_picker())

        btn_whatsapp = Button(
            text="Add to WhatsApp",
            background_normal="",
            background_color=(0.0, 0.5, 0.3, 1),
            color=TEXT_COLOR,
            size_hint=(1, 0.15)
        )
        btn_whatsapp.bind(on_press=lambda x: add_to_whatsapp())

        btn_credits = Button(
            text="Credits",
            background_normal="",
            background_color=(0.2, 0.2, 0.2, 1),
            color=TEXT_COLOR,
            size_hint=(1, 0.15)
        )
        btn_credits.bind(on_press=lambda x: layout.show_credits())

        layout.add_widget(title)
        layout.add_widget(btn_convert)
        layout.add_widget(btn_whatsapp)
        layout.add_widget(btn_credits)

        return layout

if __name__ == "__main__":
    JadeStickersApp().run()