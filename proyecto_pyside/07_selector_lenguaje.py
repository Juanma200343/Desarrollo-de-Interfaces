import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QComboBox, QMainWindow


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Selecciona un lenguaje")
        self.resize(400, 160)

        self.combo = QComboBox()
        self.combo.addItem("Python", "py")
        self.combo.addItem("Java", "java")
        self.combo.addItem("C++", "cpp")
        self.combo.addItem("Kotlin", "kt")

        self.combo.currentIndexChanged.connect(
            self.actualizar_lenguaje
        )

        self.setCentralWidget(self.combo)

    @Slot(int)
    def actualizar_lenguaje(self, indice):
        nombre = self.combo.currentText()
        codigo = self.combo.currentData()

        print(f"Índice: {indice}")
        print(f"Lenguaje: {nombre}")
        print(f"Identificador: {codigo}")

        self.setWindowTitle(f"Lenguaje seleccionado: {nombre}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())