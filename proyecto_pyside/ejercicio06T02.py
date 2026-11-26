
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QCheckBox,
    QVBoxLayout
)
from PySide6.QtCore import Slot


class VentanaNotificaciones(QWidget):

    def __init__(self):
        super().__init__()

        # Crear la casilla de verificación
        self.checkbox = QCheckBox("Activar notificaciones")

        # Inicialmente desmarcada
        self.checkbox.setChecked(False)

        # Crear el diseño
        layout = QVBoxLayout()
        layout.addWidget(self.checkbox)
        self.setLayout(layout)

        # Conectar la señal toggled
        self.checkbox.toggled.connect(
            self.actualizar_notificaciones
        )

        # Establecer el título inicial
        self.actualizar_notificaciones(
            self.checkbox.isChecked()
        )

        self.resize(350, 120)

    @Slot(bool)
    def actualizar_notificaciones(self, activadas):
        if activadas:
            self.setWindowTitle("Notificaciones activadas")
            print("Notificaciones activadas")
        else:
            self.setWindowTitle("Notificaciones desactivadas")
            print("Notificaciones desactivadas")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaNotificaciones()
    ventana.show()

    sys.exit(app.exec())
