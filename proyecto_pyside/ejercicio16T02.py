
import sys
import platform
import getpass

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QAction

)
from PyQt5.QtCore import QTimer


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Actividad 16 - Información sin duplicados")
        self.setGeometry(100, 100, 700, 400)

        # Crear barra de estado
        self.statusBar()

        # Indicador permanente del usuario
        self.usuario = getpass.getuser()
        self.statusBar().addPermanentWidget(
            self.statusBar().addWidget if False else self.crear_usuario()
        )

        # Crear menú y barra de herramientas
        self.crear_acciones()
        self.crear_menu()
        self.crear_barra_herramientas()

        # Temporizador para la ampliación
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.alternar_mensajes)
        self.contador = 0

    def crear_usuario(self):
        from PyQt5.QtWidgets import QLabel
        self.etiqueta_usuario = QLabel(
            "Usuario: " + self.usuario
        )
        return self.etiqueta_usuario

    def crear_acciones(self):

        # Mostrar mensaje temporal
        self.accion_mostrar = QAction(
            "Mostrar mensaje", self
        )
        self.accion_mostrar.triggered.connect(
            self.mostrar_mensaje
        )

        # Eliminar mensaje temporal
        self.accion_eliminar = QAction(
            "Eliminar mensaje", self
        )
        self.accion_eliminar.triggered.connect(
            self.eliminar_mensaje
        )

        # Mostrar sistema operativo
        self.accion_sistema = QAction(
            "Sistema operativo", self
        )
        self.accion_sistema.triggered.connect(
            self.mostrar_sistema
        )

        # Iniciar temporizador
        self.accion_iniciar = QAction(
            "Iniciar temporizador", self
        )
        self.accion_iniciar.triggered.connect(
            self.iniciar_temporizador
        )

        # Detener temporizador
        self.accion_detener = QAction(
            "Detener temporizador", self
        )
        self.accion_detener.triggered.connect(
            self.detener_temporizador
        )

    def crear_menu(self):
        menu = self.menuBar().addMenu("Opciones")

        menu.addAction(self.accion_mostrar)
        menu.addAction(self.accion_eliminar)
        menu.addAction(self.accion_sistema)

        menu.addSeparator()

        menu.addAction(self.accion_iniciar)
        menu.addAction(self.accion_detener)

    def crear_barra_herramientas(self):
        barra = self.addToolBar("Herramientas")

        barra.addAction(self.accion_mostrar)
        barra.addAction(self.accion_eliminar)
        barra.addAction(self.accion_sistema)
        barra.addSeparator()
        barra.addAction(self.accion_iniciar)
        barra.addAction(self.accion_detener)

    def mostrar_mensaje(self):
        self.statusBar().showMessage(
            "Mensaje temporal: operación realizada", 3000
        )

    def eliminar_mensaje(self):
        self.statusBar().clearMessage()

    def mostrar_sistema(self):
        sistema = platform.system()

        # Actualizar el mensaje sin crear etiquetas nuevas
        self.statusBar().showMessage(
            "Sistema operativo: " + sistema
        )

    def alternar_mensajes(self):
        if self.contador % 2 == 0:
            self.statusBar().showMessage("Mensaje número uno")
        else:
            self.statusBar().showMessage("Mensaje número dos")

        self.contador += 1

    def iniciar_temporizador(self):
        self.timer.start(2000)

    def detener_temporizador(self):
        self.timer.stop()
        self.statusBar().clearMessage()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec_())
