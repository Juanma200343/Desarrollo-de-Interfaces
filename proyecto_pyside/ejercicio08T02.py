
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QSpinBox
)
from PySide6.QtCore import Slot


class VentanaCurso(QWidget):

    def __init__(self):
        super().__init__()

        # Configuración del QSpinBox
        self.spin_participantes = QSpinBox()
        self.spin_participantes.setRange(1, 30)
        self.spin_participantes.setValue(15)
        self.spin_participantes.setSuffix("personas")

        # Etiqueta informativa
        etiqueta = QLabel("Número de participantes del curso:")

        # Diseño de la ventana
        layout = QVBoxLayout()
        layout.addWidget(etiqueta)
        layout.addWidget(self.spin_participantes)
        self.setLayout(layout)

        # Conectar la señal con el método receptor
        self.spin_participantes.valueChanged.connect(
            self.actualizar_participantes
        )

        # Mostrar el título inicial
        self.actualizar_participantes(
            self.spin_participantes.value()
        )

    @Slot(int)
    def actualizar_participantes(self, valor):
        self.setWindowTitle(
            f"Participantes: {valor}"
        )

        print(f"Número de participantes: {valor}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaCurso()
    ventana.show()

    sys.exit(app.exec())
