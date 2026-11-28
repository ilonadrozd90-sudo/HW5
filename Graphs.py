from PySide6.QtWidgets import QWidget, QComboBox, QPushButton, QVBoxLayout, QHBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
import csv
import os

class Graph(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.graph_setup()

    def graph_setup(self):
        self.setWindowTitle("Graph Window")
        self.resize(700, 500)

        self.body_selector = QComboBox(self)
        self.body_selector.addItems(["Body 1", "Body 2", "Both"])

        self.draw_btn = QPushButton("Draw", self)
        self.draw_btn.clicked.connect(self.draw_graph)

        self.clear_btn = QPushButton("Clear", self)
        self.clear_btn.clicked.connect(self.clear_graph)

        self.export_btn = QPushButton("Export to CSV", self)
        self.export_btn.clicked.connect(self.export_to_csv)

        controls = QHBoxLayout()
        controls.addWidget(self.body_selector)
        controls.addWidget(self.draw_btn)
        controls.addWidget(self.clear_btn)
        controls.addWidget(self.export_btn)

        self.figure = Figure()
        self.axes = self.figure.add_subplot(111)
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.axes.set_title("Temperature vs. Time")
        self.axes.grid(True)
        self.canvas = FigureCanvasQTAgg(self.figure)

        layout = QVBoxLayout(self)
        layout.addLayout(controls)
        layout.addWidget(self.canvas)

    def draw_graph(self):
        time = self.main_window.time_history
        t1_value = self.main_window.body1_temp_history
        t2_value = self.main_window.body2_temp_history
        selection = self.body_selector.currentText()

        self.axes.clear()

        if selection == "Body 1":
            self.axes.plot(time, t1_value, label="Body 1")
        elif selection == "Body 2":
            self.axes.plot(time, t2_value, label="Body 2")
        else:
            self.axes.plot(time, t1_value, label="Body 1")
            self.axes.plot(time, t2_value, label="Body 2")

        self.axes.set_title("Temperature vs. Time")
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.axes.grid(True)
        self.axes.legend()
        self.figure.tight_layout()
        self.canvas.draw()

    def clear_graph(self):
        self.axes.clear()
        self.axes.set_title("Temperature vs. Time")
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.axes.grid(True)
        self.canvas.draw()

    def export_to_csv(self):
        with open("results.csv", "w") as f:
            writer = csv.writer(f)
            writer.writerow(["Time", "Temperature 1", "Temperature 2"])
            for row in range(len(self.main_window.time_history)):
                t = self.main_window.time_history[row]
                t1 = self.main_window.body1_temp_history[row]
                t2 = self.main_window.body2_temp_history[row]
                writer.writerow([t, t1, t2])
        os.startfile(os.path.abspath("results.csv"))