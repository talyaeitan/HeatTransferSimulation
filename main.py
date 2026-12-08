import os
import sys
from PySide6.QtCore import Qt,  QTimer
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QDoubleSpinBox, QHBoxLayout, QLabel, QPushButton, QSlider, QVBoxLayout, QWidget)
from body import Body
from graph_window import GraphsWindow
from about import AboutWindow



class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()
        self.graphs_window = GraphsWindow()
        self.about_window = AboutWindow()

        self.time_history: list[float] = []
        self.body1_temp_history: list[float] = []
        self.body2_temp_history: list[float] = []

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setFixedSize(620, 460)

        self.body1 = None
        self.body2 = None
        self.dt = 0.1 
        self.elapsed_time = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.about_button = QPushButton("About")
        self.about_button.setFixedSize(75, 28)
        self.about_button.clicked.connect(self.open_about_window)

        top_bar = QHBoxLayout()
        top_bar.addStretch()
        top_bar.addWidget(self.about_button)

        # left side (Body 1)
        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)
        self.left_slider.valueChanged.connect(self.left_temperature_changed)

        self.left_color_box = QLabel()
        self.left_color_box.setFixedSize(110, 190)
        self.left_color_box.setStyleSheet("background-color: rgb(255, 0, 0);")

        left_top_layout = QHBoxLayout()
        left_top_layout.addWidget(self.left_slider)
        left_top_layout.addWidget(self.left_color_box)

        # left temp
        self.left_temp_spinbox = QDoubleSpinBox()
        self.left_temp_spinbox.setRange(0.0, 200.0)
        self.left_temp_spinbox.setDecimals(1)
        self.left_temp_spinbox.setValue(200.0)
        self.left_temp_spinbox.setSuffix(" °C")
        self.left_temp_spinbox.setReadOnly(True)
        self.left_temp_spinbox.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        left_temp_row = QHBoxLayout()
        left_temp_row.addWidget(QLabel("Temp."))
        left_temp_row.addWidget(self.left_temp_spinbox)

        # left mass
        self.left_mass_spinbox = QDoubleSpinBox()
        self.left_mass_spinbox.setRange(0.01, 10000.0)
        self.left_mass_spinbox.setDecimals(2)
        self.left_mass_spinbox.setValue(10.00)
        self.left_mass_spinbox.setSuffix(" kg")

        left_mass_row = QHBoxLayout()
        left_mass_row.addWidget(QLabel("Mass"))
        left_mass_row.addWidget(self.left_mass_spinbox)

        # left hc
        self.left_hcap_spinbox = QDoubleSpinBox()
        self.left_hcap_spinbox.setRange(0.01, 10000.0)
        self.left_hcap_spinbox.setDecimals(2)
        self.left_hcap_spinbox.setValue(0.40)
        self.left_hcap_spinbox.setSuffix(" J/kg°C")

        left_hcap_row = QHBoxLayout()
        left_hcap_row.addWidget(QLabel("H. Cap."))
        left_hcap_row.addWidget(self.left_hcap_spinbox)

        left_layout = QVBoxLayout()
        left_layout.addLayout(left_top_layout)
        left_layout.addSpacing(15)
        left_layout.addLayout(left_temp_row)
        left_layout.addLayout(left_mass_row)
        left_layout.addLayout(left_hcap_row)
        left_layout.addStretch()

        # center (conductivity and buttons)
        cond_label = QLabel("Conductivity")
        cond_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity_spinbox = QDoubleSpinBox()
        self.conductivity_spinbox.setRange(0.01, 10000.0)
        self.conductivity_spinbox.setDecimals(2)
        self.conductivity_spinbox.setValue(1.00)
        self.conductivity_spinbox.setSuffix(" J/s°C")

        self.bridge_box = QLabel()
        self.bridge_box.setFixedSize(130, 24)

        self.time_spinbox = QDoubleSpinBox()
        self.time_spinbox.setRange(0.0, 100000.0)
        self.time_spinbox.setDecimals(2)
        self.time_spinbox.setValue(0.00)
        self.time_spinbox.setSuffix(" s")
        self.time_spinbox.setReadOnly(True)
        self.time_spinbox.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        time_row = QHBoxLayout()
        time_row.addWidget(QLabel("Time"))
        time_row.addWidget(self.time_spinbox)
        self.start_button = QPushButton("Start")
        self.start_button.setCheckable(True)
        self.start_button.toggled.connect(self.start_stop_button_method)
        self.start_button.setFixedSize(110, 40)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setFixedSize(110, 40)
        self.graphs_button.clicked.connect(self.open_graphs_window)

        center_layout = QVBoxLayout()
        center_layout.addSpacing(35)
        center_layout.addWidget(cond_label)
        center_layout.addWidget(self.conductivity_spinbox)
        center_layout.addWidget(self.bridge_box)
        center_layout.addSpacing(20)
        center_layout.addLayout(time_row)
        center_layout.addSpacing(20)
        center_layout.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignCenter)
        center_layout.addWidget(self.graphs_button, alignment=Qt.AlignmentFlag.AlignCenter)
        center_layout.addStretch()

        # right side (Body 2)
        self.right_color_box = QLabel()
        self.right_color_box.setFixedSize(110, 190)
        self.right_color_box.setStyleSheet("background-color: rgb(0, 0, 0);")

        self.right_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

        right_top_layout = QHBoxLayout()
        right_top_layout.addWidget(self.right_color_box)
        right_top_layout.addWidget(self.right_slider)

        # right temp
        self.right_temp_spinbox = QDoubleSpinBox()
        self.right_temp_spinbox.setRange(0.0, 200.0)
        self.right_temp_spinbox.setDecimals(1)
        self.right_temp_spinbox.setValue(0.0)
        self.right_temp_spinbox.setSuffix(" °C")
        self.right_temp_spinbox.setReadOnly(True)
        self.right_temp_spinbox.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        right_temp_row = QHBoxLayout()
        right_temp_row.addWidget(self.right_temp_spinbox)
        right_temp_row.addWidget(QLabel("Temp."))

        # right mass
        self.right_mass_spinbox = QDoubleSpinBox()
        self.right_mass_spinbox.setRange(0.01, 10000.0)
        self.right_mass_spinbox.setDecimals(2)
        self.right_mass_spinbox.setValue(10.00)
        self.right_mass_spinbox.setSuffix(" kg")

        right_mass_row = QHBoxLayout()
        right_mass_row.addWidget(self.right_mass_spinbox)
        right_mass_row.addWidget(QLabel("Mass"))

        # right hc
        self.right_hcap_spinbox = QDoubleSpinBox()
        self.right_hcap_spinbox.setRange(0.01, 10000.0)
        self.right_hcap_spinbox.setDecimals(2)
        self.right_hcap_spinbox.setValue(0.40)
        self.right_hcap_spinbox.setSuffix(" J/kg°C")

        right_hcap_row = QHBoxLayout()
        right_hcap_row.addWidget(self.right_hcap_spinbox)
        right_hcap_row.addWidget(QLabel("H. Cap."))

        right_layout = QVBoxLayout()
        right_layout.addLayout(right_top_layout)
        right_layout.addSpacing(15)
        right_layout.addLayout(right_temp_row)
        right_layout.addLayout(right_mass_row)
        right_layout.addLayout(right_hcap_row)
        right_layout.addStretch()

        columns_layout = QHBoxLayout()
        columns_layout.setSpacing(20)
        columns_layout.addLayout(left_layout)
        columns_layout.addLayout(center_layout)
        columns_layout.addLayout(right_layout)

        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(20, 12, 20, 20)
        outer_layout.setSpacing(10)
        outer_layout.addLayout(top_bar)
        outer_layout.addLayout(columns_layout)

        self.setLayout(outer_layout)

    def timer_method(self):
        self.elapsed_time += self.dt
        self.time_spinbox.setValue(self.elapsed_time)

    def update_body_color(self, label: QLabel, temperature: float):
        red = int(temperature * 255 / 200)
        red = max(0, min(255, red))
        label.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def left_temperature_changed(self):
        temp = float(self.left_slider.value())
        self.left_temp_spinbox.setValue(temp)
        self.update_body_color(self.left_color_box, temp)

    def right_temperature_changed(self):
        temp = float(self.right_slider.value())
        self.right_temp_spinbox.setValue(temp)
        self.update_body_color(self.right_color_box, temp)

    def set_controls_enabled(self, enabled: bool):
        self.left_slider.setEnabled(enabled)
        self.right_slider.setEnabled(enabled)
        self.left_mass_spinbox.setEnabled(enabled)
        self.left_hcap_spinbox.setEnabled(enabled)
        self.right_mass_spinbox.setEnabled(enabled)
        self.right_hcap_spinbox.setEnabled(enabled)
        self.conductivity_spinbox.setEnabled(enabled)

    def start_stop_button_method(self, checked: bool):
        if checked:
            self.start_button.setText("Stop")
            self.elapsed_time = 0.0
            self.time_spinbox.setValue(0.0)

            self.body1 = Body(
                self.left_mass_spinbox.value(),
                self.left_hcap_spinbox.value(),
                self.left_temp_spinbox.value(),
                )
            self.body2 = Body(
                self.right_mass_spinbox.value(),
                self.right_hcap_spinbox.value(),
                self.right_temp_spinbox.value(),
                )
            self.time_history = [0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]
            self.set_controls_enabled(False)
            self.timer.start(int(self.dt * 1000))
        else:
            self.start_button.setText("Start")
            self.timer.stop()
            self.set_controls_enabled(True)

    def timer_method(self):
        self.elapsed_time += self.dt
        self.time_spinbox.setValue(self.elapsed_time)

        k = self.conductivity_spinbox.value()
        q = k * (self.body1.temperature - self.body2.temperature) * self.dt

        t1 = self.body1.add_heat(-q)
        t2 = self.body2.add_heat(q)

        self.time_history.append(self.elapsed_time)
        self.body1_temp_history.append(t1)
        self.body2_temp_history.append(t2)

        self.left_temp_spinbox.setValue(t1)
        self.right_temp_spinbox.setValue(t2)
        self.update_body_color(self.left_color_box, t1)
        self.update_body_color(self.right_color_box, t2)

        self.left_slider.blockSignals(True)
        self.left_slider.setValue(round(t1))
        self.left_slider.blockSignals(False)

        self.right_slider.blockSignals(True)
        self.right_slider.setValue(round(t2))
        self.right_slider.blockSignals(False)

        if round(t1, 1) == round(t2, 1):
            self.start_button.setChecked(False)
    
    def open_graphs_window(self):
        self.graphs_window.set_data(
            self.time_history,
            self.body1_temp_history,
            self.body2_temp_history,
        )
        self.graphs_window.show()
        self.graphs_window.raise_()
    
    def open_about_window(self) -> None:
        self.about_window.show()
        self.about_window.raise_()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())