import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit
)
from PyQt5.QtCore import Qt
import requests
ip = '1dff6fd29d6a4e55b043a0202fa11962'
class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        self.city_label = QLabel("Enter city name")
        self.city_input = QLineEdit()
        self.get_weather_button = QPushButton("Get Weather")

        self.temperature_label = QLabel("— °C")
        self.description_label = QLabel("Waiting for data")

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setFixedSize(360, 240)


        main_layout = QVBoxLayout()
        input_layout = QHBoxLayout()


        self.city_label.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)


        self.city_input.setPlaceholderText("e.g. London")


        input_layout.addWidget(self.city_input)
        input_layout.addWidget(self.get_weather_button)

        main_layout.addStretch()
        main_layout.addWidget(self.city_label)
        main_layout.addLayout(input_layout)
        main_layout.addSpacing(15)
        main_layout.addWidget(self.temperature_label)
        main_layout.addWidget(self.description_label)
        main_layout.addStretch()

        self.setLayout(main_layout)


        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6fb;
                font-family: Arial;
            }

            QLabel {
                font-size: 16px;
                color: #333;
            }

            QLineEdit {
                padding: 8px;
                border-radius: 8px;
                border: 1px solid #ccc;
                font-size: 14px;
                color: black ;
            }

            QPushButton {
                padding: 8px 14px;
                border-radius: 8px;
                background-color: #4a7cff;
                color: white;
                font-size: 14px;
            }

            QPushButton:hover {
                background-color: #3a66d6;
            }

            QPushButton:pressed {
                background-color: #2f55b0;
            }

            QLabel#temp {
                font-size: 32px;
                font-weight: bold;
            }
        """)

        self.temperature_label.setObjectName("temp")
        self.get_weather_button.clicked.connect(self.on_button_click)

    def on_button_click(self):
        city = self.city_input.text().strip()
        if city:
            self.fetch_weather(city)
        else:
            self.description_label.setText("Please enter a city")



    def fetch_weather(self, city):  
        url = (
            "https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={ip}&units=metric"
        )

        try:
            res = requests.get(url, timeout=5)

            if res.status_code != 200:
                self.description_label.setText("City not found")
                self.temperature_label.setText("— °C")
                return

            data = res.json()

            temp = data["main"]["temp"]
            description = data["weather"][0]["description"].capitalize()

            self.temperature_label.setText(f"{temp} °C")
            self.description_label.setText(description)

        except requests.exceptions.RequestException:
            self.description_label.setText("Network error")
            self.temperature_label.setText("— °C")

        
            



if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
