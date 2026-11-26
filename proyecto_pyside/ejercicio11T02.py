
import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QSlider,
    QProgressBar
)
from PySide6.QtCore import Qt


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Actividad 11 - Simulador de progreso")
        self.resize(400, 150)

        # Crear el deslizador horizontal
        self.deslizador = QSlider(Qt.Orientation.Horizontal)
        self.deslizador.setRange(0, 100)
        self.deslizador.setValue(0)

        # Crear la barra de progreso
        self.progreso = QProgressBar()
        self.progreso.setRange(0, 100)
        self.progreso.setValue(0)

        # Configurar el formato de la barra
        self.progreso.setFormat("Progreso: %p %")

        # Conectar la señal del deslizador con la barra
        self.deslizador.valueChanged.connect(
            self.progreso.setValue
        )

        # Organizar los widgets verticalmente
        central = QWidget()
        layout = QVBoxLayout(central)

        layout.addWidget(self.deslizador)
        layout.addWidget(self.progreso)

        self.setCentralWidget(central)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec())
