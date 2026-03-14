# ...existing code...
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class MainApp(App):
    def build(self):
        self.operators = ["/", "*", "+", "-"]
        self.last_was_operator = False

        main_layout = BoxLayout(orientation="vertical")
        self.solution = TextInput(
            multiline=False,
            readonly=True,
            font_size=55
        )  # removed halign="right" (can crash on some versions)
        main_layout.add_widget(self.solution)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "+"],
            [".", "0", "C", "-"]
        ]

        for row in buttons:
            h_layout = BoxLayout()
            for label in row:
                button = Button(text=label, font_size=32)
                button.bind(on_press=self.on_button_press)
                h_layout.add_widget(button)
            main_layout.add_widget(h_layout)

        equal_button = Button(text="=", font_size=32)
        equal_button.bind(on_press=self.on_solution)
        main_layout.add_widget(equal_button)

        return main_layout

    def on_button_press(self, instance):
        current = self.solution.text
        button_text = instance.text

        if button_text == "C":
            self.solution.text = ""
            self.last_was_operator = False
            return

        if current == "Error":
            current = ""
            self.solution.text = ""

        if current and self.last_was_operator and button_text in self.operators:
            return
        if current == "" and button_text in self.operators:
            return

        self.solution.text = current + button_text
        self.last_was_operator = button_text in self.operators

    def on_solution(self, instance):
        text = self.solution.text.strip()
        if not text or text[-1] in self.operators:
            return

        try:
            self.solution.text = str(eval(text, {"__builtins__": {}}, {}))
        except Exception:
            self.solution.text = "Error"
        finally:
            self.last_was_operator = False


if __name__ == "__main__":
    MainApp().run()
# ...existing code...