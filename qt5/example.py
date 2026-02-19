#!/usr/bin/env python3
"""
Simple PyQt5 example to verify installation
"""
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 Example")
        self.setGeometry(100, 100, 400, 300)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Add label
        label = QLabel("PyQt5 is working!")
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        
        # Add button
        button = QPushButton("Click Me!")
        button.clicked.connect(self.on_button_click)
        layout.addWidget(button)
        
        self.click_count = 0
        
    def on_button_click(self):
        self.click_count += 1
        print(f"Button clicked {self.click_count} times!")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

