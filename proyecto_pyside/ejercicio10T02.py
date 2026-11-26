
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QSlider
)
from PySide6.QtCore import Qt, Slot


class VentanaVolumen(QWidget):

    def __init__(self):
        super().__init__()

        # Crear el QSlider horizontal
        self.slider = QSlider(Qt.Orientation.Horizontal)

        # Establecer el intervalo
        self.slider.setRange(0, 100)

        # Establecer el valor inicial
        self.slider.setValue(50)

        # Crear el diseño
        layout = QVBoxLayout()
        layout.addWidget(self.slider)
        self.setLayout(layout)

        # Conectar la señal valueChanged
        self.slider.valueChanged.connect(
            self.actualizar_volumen
        )

        # Actualizar el título inicial
        self.actualizar_volumen(self.slider.value())

        # Configurar la ventana
        self.resize(400, 120)

    @Slot(int)
    def actualizar_volumen(self, valor):
        self.setWindowTitle(
            f"Volumen: {valor}%"
        )

        print(f"Volumen seleccionado: {valor}%")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaVolumen()
    ventana.show()

    sys.exit(app.exec())
