
import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QDockWidget,
    QLabel,
    QTextEdit,
    QAction,
    QToolBar
)
from PyQt5.QtCore import Qt


class EspacioTrabajo(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Actividad 17 - Espacio de trabajo")
        self.resize(900, 600)

        # 1. Widget central
        central = QWidget()
        self.setCentralWidget(central)

        # 2. Panel Notas (izquierda)
        self.notas = QDockWidget("Notas", self)
        self.notas.setWidget(QTextEdit("Escribe tus notas aquí..."))

        self.notas.setFeatures(
            QDockWidget.NoDockWidgetFeatures
        )

        self.addDockWidget(Qt.LeftDockWidgetArea, self.notas)

        # 3. Panel Estado (derecha)
        self.estado = QDockWidget("Estado", self)
        self.estado.setWidget(
            QLabel("Estado: aplicación en funcionamiento")
        )

        self.estado.setFeatures(
            QDockWidget.DockWidgetMovable |
            QDockWidget.DockWidgetFloatable
        )

        self.addDockWidget(Qt.RightDockWidgetArea, self.estado)

        # 4. Panel Ayuda (inferior)
        self.ayuda = QDockWidget("Ayuda", self)
        self.ayuda.setWidget(
            QLabel("Aquí encontrarás información de ayuda.")
        )

        self.ayuda.setFeatures(
            QDockWidget.DockWidgetMovable |
            QDockWidget.DockWidgetFloatable |
            QDockWidget.DockWidgetClosable
        )

        self.addDockWidget(Qt.BottomDockWidgetArea, self.ayuda)

        # 5. Menú Ver
        menu_ver = self.menuBar().addMenu("Ver")

        menu_ver.addAction(self.notas.toggleViewAction())
        menu_ver.addAction(self.estado.toggleViewAction())
        menu_ver.addAction(self.ayuda.toggleViewAction())

        # 6. Barra de herramientas
        barra = QToolBar("Herramientas")
        self.addToolBar(barra)

        accion = QAction("Nueva nota", self)
        accion.triggered.connect(self.nueva_nota)
        barra.addAction(accion)

        # 7. Barra de estado
        self.statusBar().showMessage(
            "Espacio de trabajo preparado"
        )

    def nueva_nota(self):
        self.notas.widget().append("Nueva nota")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = EspacioTrabajo()
    ventana.show()

    sys.exit(app.exec_())
