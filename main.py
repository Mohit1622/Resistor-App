from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.utils import get_color_from_hex

class ResistorApp(App):
    def build(self):
        # Dictionary for colors and hex codes for drawing
        self.color_map = {
            "Black": "#000000", "Brown": "#8B4513", "Red": "#FF0000", 
            "Orange": "#FFA500", "Yellow": "#FFFF00", "Green": "#008000", 
            "Blue": "#0000FF", "Violet": "#EE82EE", "Gray": "#808080", "White": "#FFFFFF"
        }
        self.tolerance_map = {"Gold": "#FFD700", "Silver": "#C0C0C0", "Brown": "#8B4513"}
        
        # Values logic
        self.values = {"Black": 0, "Brown": 1, "Red": 2, "Orange": 3, "Yellow": 4, "Green": 5, "Blue": 6, "Violet": 7, "Gray": 8, "White": 9}
        self.mults = {"Black": 1, "Brown": 10, "Red": 100, "Orange": 1000, "Yellow": 10000, "Green": 100000, "Blue": 1000000, "Gold": 0.1, "Silver": 0.01}
        self.tols = {"Gold": "5%", "Silver": "10%", "Brown": "1%"}

        # Main Root Layout (White Background)
        root = BoxLayout(orientation='vertical', padding=20, spacing=20)
        with root.canvas.before:
            Color(1, 1, 1, 1) # White
            self.rect = Rectangle(size=(2000, 2000), pos=root.pos)

        # 1. Resistor Visual Area
        self.resistor_canvas = BoxLayout(size_hint=(1, 0.4))
        with self.resistor_canvas.canvas:
            # Drawing Resistor Body (Tan Color)
            Color(0.9, 0.8, 0.6, 1) 
            Rectangle(pos=(150, 750), size=(500, 100))
            # Bands (Default Black)
            self.band1_color = Color(0, 0, 0, 1)
            self.b1_rect = Rectangle(pos=(200, 750), size=(30, 100))
            self.band2_color = Color(0, 0, 0, 1)
            self.b2_rect = Rectangle(pos=(280, 750), size=(30, 100))
            self.band3_color = Color(0, 0, 0, 1)
            self.b3_rect = Rectangle(pos=(360, 750), size=(30, 100))
            self.band4_color = Color(0.8, 0.7, 0, 1) # Gold default
            self.b4_rect = Rectangle(pos=(550, 750), size=(30, 100))

        root.add_widget(self.resistor_canvas)

        # 2. Selectors Line (Horizontal)
        selector_layout = GridLayout(cols=4, spacing=5, size_hint=(1, 0.2))
        self.s1 = Spinner(text="B1", values=list(self.values.keys()))
        self.s2 = Spinner(text="B2", values=list(self.values.keys()))
        self.s3 = Spinner(text="Mult", values=list(self.mults.keys()))
        self.s4 = Spinner(text="Tol", values=list(self.tols.keys()))
        
        # Bind color changes to visual
        self.s1.bind(text=self.update_colors)
        self.s2.bind(text=self.update_colors)
        self.s3.bind(text=self.update_colors)
        self.s4.bind(text=self.update_colors)

        for s in [self.s1, self.s2, self.s3, self.s4]:
            selector_layout.add_widget(s)
        root.add_widget(selector_layout)

        # 3. Result Label
        self.result = Label(text="Resistance: --", color=(0,0,0,1), font_size='24sp', bold=True)
        root.add_widget(self.result)

        # 4. Calculate Button with Play Symbol
        calc_btn = Button(text="[b]Calculate[/b]  " + chr(9654), markup=True, size_hint=(1, 0.2), background_color=(0, 0.6, 1, 1))
        calc_btn.bind(on_press=self.perform_calc)
        root.add_widget(calc_btn)

        return root

    def update_colors(self, spinner, text):
        # Update Visual Resistor Bands
        if spinner == self.s1: self.band1_color.rgb = get_color_from_hex(self.color_map[text])
        if spinner == self.s2: self.band2_color.rgb = get_color_from_hex(self.color_map[text])
        if spinner == self.s3: self.band3_color.rgb = get_color_from_hex(self.color_map[text if text in self.color_map else "Gold"])
        if spinner == self.s4: self.band4_color.rgb = get_color_from_hex(self.tolerance_map[text])

    def perform_calc(self, instance):
        try:
            v1, v2 = self.values[self.s1.text], self.values[self.s2.text]
            m = self.mults[self.s3.text]
            t = self.tols[self.s4.text]
            res = (v1 * 10 + v2) * m
            val_str = f"{res/1000} kΩ" if res >= 1000 else f"{res} Ω"
            if res >= 1000000: val_str = f"{res/1000000} MΩ"
            self.result.text = f"Result: {val_str} ±{t}"
        except:
            self.result.text = "Select all bands!"

if __name__ == "__main__":
    ResistorApp().run()
