import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Slot, Qt

class Mensaje(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Bienvenido")
        self.resize(400, 180)

        self.etiqueta = QLabel("Bienvenido a la pantalla")
        self.etiqueta.setAlignment(Qt.AlignmentFlag.AlignCenter) #añade verticalmente
        self.etiqueta.setWordWrap(True)
        self.setCentralWidget(self.etiqueta)
        self.resize(400, 180)

        fuente = self.etiqueta.font()
        fuente.setPointSize(20)
        self.etiqueta.setFont(fuente)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mensaje = Mensaje()
    mensaje.show()
    sys.exit(app.exec())