
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QDateEdit
)
from PySide6.QtCore import QDate, Slot


class VentanaProyecto(QWidget):

    def __init__(self):
        super().__init__()

        # Crear el QDateEdit
        self.fecha_entrega = QDateEdit()

        # Establecer la fecha actual del sistema
        self.fecha_entrega.setDate(QDate.currentDate())

        # Activar el calendario desplegable
        self.fecha_entrega.setCalendarPopup(True)

        # Establecer el formato de fecha
        self.fecha_entrega.setDisplayFormat("dd/MM/yyyy")

        # Etiqueta informativa
        etiqueta = QLabel("Fecha de entrega del proyecto:")

        # Crear el diseño
        layout = QVBoxLayout()
        layout.addWidget(etiqueta)
        layout.addWidget(self.fecha_entrega)

        self.setLayout(layout)

        # Conectar la señal dateChanged
        self.fecha_entrega.dateChanged.connect(
            self.actualizar_fecha
        )

        # Actualizar el título inicialmente
        self.actualizar_fecha(
            self.fecha_entrega.date()
        )

    @Slot(QDate)
    def actualizar_fecha(self, fecha):
        fecha_texto = fecha.toString("dd/MM/yyyy")

        self.setWindowTitle(
            f"Fecha de entrega: {fecha_texto}"
        )

        print(f"Nueva fecha de entrega: {fecha_texto}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaProyecto()
    ventana.show()

    sys.exit(app.exec())
