
import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

class Ventana(QWidget):

    def __init__(self):
        super().__init__()

        # Crear el botón
        self.boton = QPushButton("Pulsar")

        # El botón no será conmutable
        self.boton.setCheckable(False)

        # Conectar las señales
        self.boton.pressed.connect(self.boton_presionado)
        self.boton.released.connect(self.boton_liberado)

        # Crear el diseño
        layout = QVBoxLayout()
        layout.addWidget(self.boton)
        self.setLayout(layout)

        # Configurar la ventana
        self.setWindowTitle("Detectar pulsación y liberación")
        self.resize(300, 150)

    def boton_presionado(self):
        self.boton.setText("Soltar")
        print("Botón presionado")

    def boton_liberado(self):
        self.boton.setText("Pulsar")
        print("Botón liberado")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = Ventana()
    ventana.show()

    sys.exit(app.exec())
