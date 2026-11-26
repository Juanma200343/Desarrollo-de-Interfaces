
import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QPushButton,
    QLabel,
    QLineEdit,
    QHBoxLayout,
    QVBoxLayout,
    QFormLayout
)
 
class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        # Configuración de la ventana
        self.setWindowTitle("Gestión de Proyectos")
        self.resize(800, 500)

        # Contenedor central
        contenedor = QWidget()
        self.setCentralWidget(contenedor)

        # Layout principal horizontal
        layout_principal = QHBoxLayout()
        contenedor.setLayout(layout_principal)

        # --------------------------------
        # ZONA IZQUIERDA: NAVEGACIÓN
        # --------------------------------

        layout_izquierdo = QVBoxLayout()

        boton_proyectos = QPushButton("Proyectos")
        boton_usuarios = QPushButton("Usuarios")
        boton_configuracion = QPushButton("Configuración")

        layout_izquierdo.addWidget(boton_proyectos)
        layout_izquierdo.addWidget(boton_usuarios)
        layout_izquierdo.addWidget(boton_configuracion)

        layout_izquierdo.addStretch()

        # --------------------------------
        # ZONA DERECHA: CONTENIDO
        # --------------------------------

        layout_derecho = QVBoxLayout()

        # Título
        titulo = QLabel("Registrar nuevo proyecto")

        # Formulario
        formulario = QFormLayout()

        campo_nombre = QLineEdit()
        campo_responsable = QLineEdit()

        formulario.addRow("Nombre del proyecto:", campo_nombre)
        formulario.addRow("Responsable:", campo_responsable)

        layout_derecho.addWidget(titulo)
        layout_derecho.addLayout(formulario)

        # Espacio flexible para situar los botones abajo
        layout_derecho.addStretch()

        # Botones de acción
        layout_botones = QHBoxLayout()

        boton_cancelar = QPushButton("Cancelar")
        boton_guardar = QPushButton("Guardar")

        layout_botones.addWidget(boton_cancelar)
        layout_botones.addWidget(boton_guardar)

        layout_derecho.addLayout(layout_botones)

        # --------------------------------
        # UNIR LAS DOS ZONAS
        # --------------------------------

        layout_principal.addLayout(layout_izquierdo, 1)
        layout_principal.addLayout(layout_derecho, 3)


# Ejecutar la aplicación
if __name__ == "__main__":

    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec())
