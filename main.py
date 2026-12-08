import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QDoubleSpinBox, QHBoxLayout, QLabel, QPushButton, QSlider, QVBoxLayout, QWidget)


class HeatTransfer(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setupUI()

    def setupUI(self) -> None:
        self.setWindowTitle("Heat Transfer")
        self.setFixedSize(620, 460)

        # left side (Body 1)
        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)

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
        self.left_temp_spinbox.setStyleSheet("background-color: lightgray;")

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
        self.bridge_box.setStyleSheet("background-color: lightgray;")

        self.start_button = QPushButton("Start")
        self.start_button.setCheckable(True)
        self.start_button.setFixedSize(110, 40)
        self.start_button.setStyleSheet("color: green;")

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setFixedSize(110, 40)

        center_layout = QVBoxLayout()
        center_layout.addSpacing(35)
        center_layout.addWidget(cond_label)
        center_layout.addWidget(self.conductivity_spinbox)
        center_layout.addWidget(self.bridge_box)
        center_layout.addSpacing(45)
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
        self.right_temp_spinbox.setStyleSheet("background-color: lightgray;")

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

        #main layout
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)
        main_layout.addLayout(left_layout)
        main_layout.addLayout(center_layout)
        main_layout.addLayout(right_layout)

        self.setLayout(main_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())