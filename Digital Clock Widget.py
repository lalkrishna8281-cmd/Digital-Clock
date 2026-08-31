import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        # 1. Instantiate the label and background timer
        self.time_label = QLabel("12:00:00 AM", self)
        self.timer = QTimer(self)

        self.initUI()

    def initUI(self):
        # 2. Basic window configuration
        self.setWindowTitle("Digital Clock")
        self.setGeometry(700, 300, 350, 150) # Set X, Y coordinates and initial sizing

        # 3. Layout management
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        # 4. Center-align the text label horizontally and vertically
        self.time_label.setAlignment(Qt.AlignCenter)

        # 5. Adding the custom digital font from file
        my_font = QFont("Consolas", 60)
        self.time_label.setFont(my_font)

        # 6. Apply visual CSS-like styling
        self.setStyleSheet("background-color: black;")
        self.time_label.setStyleSheet("color: hsl(120, 100%, 50%);") # Set bright green color

        # 7. Connect the timer's timeout signal to the update_time slot
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000) # Emits signal every 1000 milliseconds (1 second)

        # Trigger an immediate time render upon loading
        self.update_time()

    def update_time(self):
        # 8. Retrieve and format current system clock coordinates
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)

def main():
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())
main()