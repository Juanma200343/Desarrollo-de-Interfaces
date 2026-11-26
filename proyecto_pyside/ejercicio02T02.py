import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton

class Notificaciones(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Notificaciones")
        self.resize(400, 180)

        # Creamos un botón conmutable
        self.boton = QPushButton("No notificado")
        self.boton.setCheckable(True)

          # Conectamos las señales
        self.boton.clicked.connect(self.registrar_notificacion)
        self.boton.toggled.connect(self.actualizar_estado)
        self.setCentralWidget(self.boton)
        
    @Slot(bool)
    def registrar_notificacion(self, marcado):
        print(f"Notificación recibido. Estado: {marcado}")

    @Slot(bool)
    def actualizar_estado(self, encendido):
        if encendido:
            self.setWindowTitle("Prueba Notificacion enviada")
            self.boton.setText("Notificacion enviada")
        else:
            self.setWindowTitle("Prueba Notificicion no Enviada")
            self.boton.setText("Notificacion no enviada")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    notificacion = Notificaciones()
    notificacion.show()
    sys.exit(app.exec())