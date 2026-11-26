
import sys

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QAction,
    QToolBar, QToolButton
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Actividad 15 - Acciones sincronizadas")
        self.setGeometry(100, 100, 700, 400)

        # Crear las acciones
        self.crear_acciones()

        # Crear menú y barra de herramientas
        self.crear_menu()
        self.crear_barra_herramientas()

    def crear_acciones(self):

        # Acción Mostrar mensaje
        self.accion_mostrar = QAction(
            QIcon.fromTheme("dialog-information"),
            "Mostrar mensaje", self
        )
        self.accion_mostrar.setShortcut("Ctrl+M")
        self.accion_mostrar.setStatusTip(
            "Muestra un mensaje en la consola"
        )
        self.accion_mostrar.triggered.connect(
            self.mostrar_mensaje
        )

        # Acción Cambiar título
        self.accion_titulo = QAction(
            QIcon.fromTheme("document-edit"),
            "Cambiar título", self
        )
        self.accion_titulo.setShortcut("Ctrl+T")
        self.accion_titulo.setStatusTip(
            "Cambia el título de la ventana"
        )
        self.accion_titulo.triggered.connect(
            self.cambiar_titulo
        )

        # Acción Desactivar acciones
        self.accion_desactivar = QAction(
            QIcon.fromTheme("process-stop"),
            "Desactivar acciones", self
        )
        self.accion_desactivar.setShortcut("Ctrl+D")
        self.accion_desactivar.setStatusTip(
            "Desactiva Mostrar mensaje y Cambiar título"
        )
        self.accion_desactivar.triggered.connect(
            self.desactivar_acciones
        )

        # Acción Reactivar acciones
        self.accion_reactivar = QAction(
            QIcon.fromTheme("view-refresh"),
            "Reactivar acciones", self
        )
        self.accion_reactivar.setShortcut("Ctrl+R")
        self.accion_reactivar.setStatusTip(
            "Vuelve a activar las acciones deshabilitadas"
        )
        self.accion_reactivar.triggered.connect(
            self.reactivar_acciones
        )

    def crear_menu(self):

        menu = self.menuBar().addMenu("Opciones")

        menu.addAction(self.accion_mostrar)
        menu.addAction(self.accion_titulo)

        menu.addSeparator()

        menu.addAction(self.accion_desactivar)
        menu.addAction(self.accion_reactivar)

    def crear_barra_herramientas(self):

        barra = QToolBar("Herramientas", self)
        self.addToolBar(barra)

        # Mostrar texto debajo de los iconos
        barra.setToolButtonStyle(
            Qt.ToolButtonTextUnderIcon
        )

        # Añadir las mismas acciones del menú
        barra.addAction(self.accion_mostrar)
        barra.addAction(self.accion_titulo)
        barra.addSeparator()
        barra.addAction(self.accion_desactivar)
        barra.addAction(self.accion_reactivar)

    def mostrar_mensaje(self):
        print("¡Hola! Has pulsado Mostrar mensaje.")

    def cambiar_titulo(self):
        self.setWindowTitle(
            "Nuevo título - Actividad 15"
        )

    def desactivar_acciones(self):

        self.accion_mostrar.setEnabled(False)
        self.accion_titulo.setEnabled(False)

        print("Las dos primeras acciones están desactivadas.")

    def reactivar_acciones(self):

        self.accion_mostrar.setEnabled(True)
        self.accion_titulo.setEnabled(True)

        print("Las acciones vuelven a estar activadas.")


if __name__ == "__main__":

    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec_())
