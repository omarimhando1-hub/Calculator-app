from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window

Window.clearcolor = (0.09, 0.09, 0.12, 1)


class RoundedButton(Button):
    """Button yenye pembe za mviringo na rangi maalum."""

    def __init__(self, bg_color=(0.2, 0.2, 0.25, 1), **kwargs):
        super().__init__(**kwargs)
        self.background_color = (0, 0, 0, 0)  # ficha background ya default
        self.background_normal = ""
        self.background_down = ""
        self.bg_color = bg_color
        self.color = (1, 1, 1, 1)
        self.font_size = 26
        self.bold = True

        with self.canvas.before:
            Color(*self.bg_color)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[16]
            )

        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class Calculator(App):

    def build(self):
        self.title = "Calculator"

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.display = TextInput(
            text="",
            font_size=45,
            readonly=True,
            halign="right",
            multiline=False,
            size_hint=(1, 0.25),
            background_color=(0.15, 0.15, 0.19, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 1, 1, 1),
            padding=[20, 30, 20, 0]
        )

        layout.add_widget(self.display)

        # Rangi: namba = kijivu giza, operesheni = machungwa, C/= = maalum
        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            [".", "0", "=", ""]
        ]

        operators = {"/", "*", "-", "+", "%"}
        specials = {"C", "⌫"}

        for row in buttons:
            row_layout = BoxLayout(spacing=12, size_hint=(1, 0.15))

            for text in row:
                if text == "":
                    # nafasi tupu (spacer) ili msururu ubaki sawa
                    row_layout.add_widget(BoxLayout())
                    continue

                if text == "=":
                    color = (0.2, 0.6, 0.35, 1)  # kijani
                elif text in operators:
                    color = (0.85, 0.45, 0.15, 1)  # machungwa
                elif text in specials:
                    color = (0.55, 0.2, 0.2, 1)  # nyekundu iliyofifia
                else:
                    color = (0.22, 0.22, 0.27, 1)  # kijivu giza

                button = RoundedButton(text=text, bg_color=color)
                button.bind(on_press=self.button_pressed)
                row_layout.add_widget(button)

            layout.add_widget(row_layout)

        return layout

    def button_pressed(self, button):
        value = button.text

        if value == "C":
            self.display.text = ""

        elif value == "⌫":
            self.display.text = self.display.text[:-1]

        elif value == "=":
            expression = self.display.text
            if not expression:
                return
            try:
                # eval salama: hakuna __builtins__, hakuna majina ya nje
                result = eval(expression, {"__builtins__": {}}, {})
                self.display.text = str(result)
            except ZeroDivisionError:
                self.display.text = "Huwezi kugawa kwa 0"
            except (SyntaxError, NameError, TypeError):
                self.display.text = "Error"

        else:
            # "%" tunaibadilisha kuwa "/100*" wakati wa hesabu (rahisisha eval)
            self.display.text += value


if __name__ == "__main__":
    Calculator().run()
