
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton,
    QMessageBox
)


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de tareas")
        self.setGeometry(300, 300, 400, 200)

        # Estado inicial de la tarea
        self.estado_tarea = "Sin cambios"

        # Botón principal
        self.boton = QPushButton("Gestionar tarea")
        self.boton.clicked.connect(self.gestionar_tarea)

        self.setCentralWidget(self.boton)

    def gestionar_tarea(self):

        # Crear el cuadro de diálogo
        mensaje = QMessageBox(self)
        mensaje.setWindowTitle("Gestionar tarea")
        mensaje.setText("¿Qué deseas hacer con la tarea?")
        mensaje.setIcon(QMessageBox.Question)

        # Añadir botones personalizados
        boton_completar = mensaje.addButton(
            "Completar", QMessageBox.AcceptRole
        )

        boton_posponer = mensaje.addButton(
            "Posponer", QMessageBox.ActionRole
        )

        boton_mantener = mensaje.addButton(
            "Mantener sin cambios", QMessageBox.RejectRole
        )

        # Configurar botón de cancelación
        mensaje.setEscapeButton(boton_mantener)

        # Mostrar el diálogo
        mensaje.exec_()

        # Identificar el botón pulsado
        boton_pulsado = mensaje.clickedButton()

        if boton_pulsado == boton_completar:
            self.estado_tarea = "Tarea completada"

        elif boton_pulsado == boton_posponer:
            self.estado_tarea = "Tarea pospuesta"

        elif boton_pulsado == boton_mantener:
            self.estado_tarea = "Sin cambios"

        # Mostrar el resultado
        QMessageBox.information(
            self,
            "Resultado",
            self.estado_tarea
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec_())
