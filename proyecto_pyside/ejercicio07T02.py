
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QComboBox
)
from PySide6.QtCore import Slot


class VentanaTecnologias(QWidget):

    def __init__(self):
        super().__init__()

        # Crear el desplegable
        self.combo = QComboBox()

        # Añadir tecnologías con sus identificadores
        self.combo.addItem("Python", "PY")
        self.combo.addItem("Java", "JV")
        self.combo.addItem("JavaScript", "JS")
        self.combo.addItem("C++", "CPP")
        self.combo.addItem("C#", "CS")
        self.combo.addItem("PHP", "PHP")

        # Crear el diseño
        layout = QVBoxLayout()
        layout.addWidget(self.combo)
        self.setLayout(layout)

        # Conectar la señal
        self.combo.currentIndexChanged.connect(
            self.actualizar_tecnologia
        )

        # Mostrar la selección inicial
        self.actualizar_tecnologia(
            self.combo.currentIndex()
        )

        self.resize(350, 120)

    @Slot(int)
    def actualizar_tecnologia(self, indice):

        # Obtener el texto visible
        tecnologia = self.combo.currentText()

        # Obtener el identificador interno
        identificador = self.combo.currentData()

        # Actualizar el título
        self.setWindowTitle(
            f"Tecnología seleccionada: {tecnologia}"
        )

        # Mostrar información en consola
        print(f"Índice: {indice}")
        print(f"Tecnología: {tecnologia}")
        print(f"Identificador: {identificador}")
        print("------------------------")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaTecnologias()
    ventana.show()

    sys.exit(app.exec())
