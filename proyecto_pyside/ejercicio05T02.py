
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QTextEdit
)
from PySide6.QtCore import Slot


class VentanaNotas(QWidget):

    def __init__(self):
        super().__init__()

        # Crear el editor de texto
        self.editor = QTextEdit()

        # Establecer el texto de ayuda
        self.editor.setPlaceholderText(
            "Escribe aquí tus notas"
        )

        # Desactivar el texto enriquecido
        self.editor.setAcceptRichText(False)

        # Crear el diseño
        layout = QVBoxLayout()
        layout.addWidget(self.editor)
        self.setLayout(layout)

        # Conectar la señal textChanged
        self.editor.textChanged.connect(
            self.actualizar_contador
        )

        # Establecer el título inicial
        self.actualizar_contador()

        # Tamaño de la ventana
        self.resize(500, 350)

    @Slot()
    def actualizar_contador(self):
        # Obtener el texto escrito
        texto = self.editor.toPlainText()

        # Contar caracteres
        caracteres = len(texto)

        # Contar palabras
        palabras = len(texto.split())

        # Actualizar el título
        self.setWindowTitle(
            f"Editor de notas — {caracteres} caracteres — "
            f"{palabras} palabras"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaNotas()
    ventana.show()

    sys.exit(app.exec())
