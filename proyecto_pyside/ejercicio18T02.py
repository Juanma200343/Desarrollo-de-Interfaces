
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton,
    QDialog, QComboBox, QLabel, QVBoxLayout,
    QHBoxLayout, QMessageBox
)


class DialogoModo(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Elegir modo")
        self.setFixedSize(300, 150)

        # Texto informativo
        self.etiqueta = QLabel("Selecciona el modo de funcionamiento:")

        # Lista de modos
        self.combo = QComboBox()
        self.combo.addItems(["Modo A", "Modo B"])

        # Botones
        self.boton_aceptar = QPushButton("Aceptar")
        self.boton_cancelar = QPushButton("Cancelar")
        self.boton_ayuda = QPushButton("Ayuda")

        # Conectar señales
        self.boton_aceptar.clicked.connect(self.accept)
        self.boton_cancelar.clicked.connect(self.reject)
        self.boton_ayuda.clicked.connect(self.mostrar_ayuda)

        # Distribución de botones
        layout_botones = QHBoxLayout()
        layout_botones.addWidget(self.boton_aceptar)
        layout_botones.addWidget(self.boton_cancelar)
        layout_botones.addWidget(self.boton_ayuda)

        # Distribución principal
        layout = QVBoxLayout()
        layout.addWidget(self.etiqueta)
        layout.addWidget(self.combo)
        layout.addLayout(layout_botones)

        self.setLayout(layout)

    def mostrar_ayuda(self):
        QMessageBox.information(
            self,
            "Ayuda",
            "Selecciona Modo A o Modo B.\n"
            "Pulsa Aceptar para aplicar el modo.\n"
            "Pulsa Cancelar para conservar el anterior."
        )


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Programa - Sin modo seleccionado")
        self.setGeometry(300, 300, 400, 200)

        self.boton = QPushButton("Elegir modo")
        self.boton.clicked.connect(self.elegir_modo)

        self.setCentralWidget(self.boton)

        self.modo_actual = None

    def elegir_modo(self):
        dialogo = DialogoModo(self)

        # Abrir el diálogo sin bloquear la aplicación
        dialogo.open()

        # Gestionar la aceptación
        dialogo.accepted.connect(
            lambda: self.aplicar_modo(dialogo.combo.currentText())
        )

    def aplicar_modo(self, modo):
        self.modo_actual = modo
        self.setWindowTitle(modo + " activado")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec_())
