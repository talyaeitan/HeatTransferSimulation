import csv
import os
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class GraphsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.time_history: list[float] = []
        self.body1_temp_history: list[float] = []
        self.body2_temp_history: list[float] = []
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.setFixedSize(650, 400)

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.style_axes()

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.draw_button.clicked.connect(self.draw_plot)

        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_plot)

        self.export_button = QPushButton("Export to CSV")
        self.export_button.clicked.connect(self.export_to_csv)

        controls_layout = QVBoxLayout()
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch()

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)
        main_layout.addWidget(self.canvas, stretch=3)
        main_layout.addLayout(controls_layout, stretch=1)

        self.setLayout(main_layout)

    def style_axes(self):
        self.ax.set_xlabel("Time (s)", fontsize=10, fontweight="bold")
        self.ax.set_ylabel("Temperature (\u00b0C)", fontsize=10, fontweight="bold")
        self.ax.set_title("Temperature vs. Time", fontsize=11, fontweight="bold")
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.figure.tight_layout()

    def set_data(
        self,
        time_history: list[float],
        body1_temp_history: list[float],
        body2_temp_history: list[float],
    ):
        self.time_history = time_history
        self.body1_temp_history = body1_temp_history
        self.body2_temp_history = body2_temp_history

    def draw_plot(self):
        if not self.time_history:
            QMessageBox.information(self, "No Data", "Run a simulation first to collect data.")
            return

        selected_body = self.body_combo.currentText()

        existing_labels = [line.get_label() for line in self.ax.get_lines()]
        if selected_body in existing_labels:
            return

        if selected_body == "Body 1":
            self.ax.plot(
                self.time_history,
                self.body1_temp_history,
                color="#EF4444",
                linewidth=2,
                label="Body 1",
            )
        else:
            self.ax.plot(
                self.time_history,
                self.body2_temp_history,
                color="#3B82F6",
                linewidth=2,
                label="Body 2",
            )

        self.style_axes()
        self.ax.legend(loc="upper right")
        self.canvas.draw()

    def clear_plot(self):
        self.ax.clear()
        self.style_axes()
        self.canvas.draw()

    def export_to_csv(self):
        if not self.time_history:
            QMessageBox.information(self, "No Data", "No simulation data available to export.")
            return

        csv_path = os.path.join(os.path.dirname(__file__), "heat_transfer_results.csv")
        with open(csv_path, mode="w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(["Time (s)", "Body 1 Temperature (C)", "Body 2 Temperature (C)"])
            for t, t1, t2 in zip(
                self.time_history, self.body1_temp_history, self.body2_temp_history
            ):
                writer.writerow([round(t, 3), round(t1, 3), round(t2, 3)])

        os.startfile(csv_path)