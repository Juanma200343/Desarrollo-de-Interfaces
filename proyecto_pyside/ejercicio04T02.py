
import sys  # Importación necesaria para ejecutar la aplicación
from PySide6.QtCore import Slot  # Apartado 7: importar Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit  # Apartado 1: importar QLineEdit


class Proyecto(QMainWindow):  # Crear la ventana principal
    def __init__(self):  # Constructor de la clase
        super().__init__()  # Inicializar la ventana

        self.setWindowTitle("Proyecto sin nombre")  # Apartado 6: título inicial
        self.resize(400, 150)  # Establecer el tamaño de la ventana

        self.entrada = QLineEdit()  # Apartado 1: crear QLineEdit como widget central
        self.entrada.setPlaceholderText("Introduce el nombre del proyecto")  # Apartado 2: añadir placeholder
        self.entrada.setMaxLength(30)  # Apartado 3: limitar a 30 caracteres

        self.setCentralWidget(self.entrada)  # Apartado 1: establecer QLineEdit como widget central

        self.entrada.textChanged.connect(self.actualizar_titulo)  # Apartado 4: conectar la señal textChanged

    @Slot(str)  # Apartado 7: indicar que el método recibe una cadena de texto
    def actualizar_titulo(self, texto):  # Apartado 4: método que actualiza el título automáticamente
        if texto.strip():  # Apartado 6: comprobar que no esté vacío ni tenga solo espacios
            self.setWindowTitle(texto.strip().upper())  # Apartado 5: mostrar el nombre en mayúsculas
        else:  # Apartado 6: si está vacío o solo contiene espacios
            self.setWindowTitle("Proyecto sin nombre")  # Apartado 6: mostrar el título predeterminado


if __name__ == "__main__":  # Comprobar si se ejecuta este archivo directamente
    app = QApplication(sys.argv)  # Crear la aplicación
    ventana = Proyecto()  # Crear la ventana
    ventana.show()  # Mostrar la ventana
    sys.exit(app.exec())  # Ejecutar la aplicación
