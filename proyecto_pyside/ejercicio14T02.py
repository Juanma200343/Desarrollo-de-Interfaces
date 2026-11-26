
import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow
)
from PySide6.QtGui import QAction


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        # Configuración de la ventana
        self.setWindowTitle("Mi primera aplicación")
        self.resize(600, 400)

        # Crear menú Archivo
        menu_archivo = self.menuBar().addMenu("Archivo")

        # --------------------------------
        # ACCIÓN 1: MOSTRAR MENSAJE
        # --------------------------------

        accion_mensaje = QAction("Mostrar mensaje", self)
        accion_mensaje.setShortcut("Ctrl+M")
        accion_mensaje.triggered.connect(self.mostrar_mensaje)

        menu_archivo.addAction(accion_mensaje)

        # --------------------------------
        # ACCIÓN 2: CAMBIAR TÍTULO
        # --------------------------------

        accion_titulo = QAction("Cambiar título", self)
        accion_titulo.setShortcut("Ctrl+L")
        accion_titulo.triggered.connect(self.cambiar_titulo)

        menu_archivo.addAction(accion_titulo)

        # --------------------------------
        # SEPARADOR
        # --------------------------------

        menu_archivo.addSeparator()

        # --------------------------------
        # ACCIÓN 3: SALIR
        # --------------------------------

        accion_salir = QAction("Salir", self)
        accion_salir.setShortcut("Ctrl+Q")
        accion_salir.triggered.connect(self.close)

        menu_archivo.addAction(accion_salir)

    # Método para mostrar un mensaje
    def mostrar_mensaje(self):
        print("Hola desde el menú")

    # Método para cambiar el título
    def cambiar_titulo(self):
        self.setWindowTitle("Título cambiado")


# Ejecutar aplicación
if __name__ == "__main__":

    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec())
