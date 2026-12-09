
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Qt, Signal


class TarjetaTarea(QWidget):

    # Señal que envía el título de la tarea completada
    tarea_completada = Signal(str)

    def __init__(self, titulo, descripcion, estado="Pendiente"):
        super().__init__()

        # Crear los widgets
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setObjectName("tarjetaTarea")

        self.setStyleSheet("""
            QWidget#tarjetaTarea {
                background-color: white;
                border: 1px solid #cccccc;
                border-radius: 10px;
            }
        """)

        self.lbl_titulo = QLabel(titulo)
        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_descripcion.setWordWrap(True)
        self.lbl_estado = QLabel(estado)
        self.btn_completar = QPushButton("Completar")

        # Organizar el estado y el botón
        layout_inferior = QHBoxLayout()
        layout_inferior.addWidget(self.lbl_estado)
        layout_inferior.addStretch()
        layout_inferior.addWidget(self.btn_completar)

        # Organizar el contenido de la tarjeta
        layout_principal = QVBoxLayout()
        layout_principal.setContentsMargins(15, 15, 15, 15)
        layout_principal.setSpacing(10)
        layout_principal.addWidget(self.lbl_titulo)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addLayout(layout_inferior)

        self.setLayout(layout_principal)

        # Conectar el botón con el método completar
        self.btn_completar.clicked.connect(self.completar_tarea)

        # Aplicar el estado inicial
        self.set_estado(estado)

    def completar_tarea(self):
        if self.lbl_estado.text() == "Pendiente":
            self.set_estado("Completada")
            self.tarea_completada.emit(self.lbl_titulo.text())

    def set_titulo(self, nuevo_titulo):
        self.lbl_titulo.setText(nuevo_titulo)

    def set_descripcion(self, nueva_descripcion):
        self.lbl_descripcion.setText(nueva_descripcion)

    def set_estado(self, nuevo_estado):
        self.lbl_estado.setText(nuevo_estado)

        if nuevo_estado == "Completada":
            self.btn_completar.setEnabled(False)
        else:
            self.btn_completar.setEnabled(True)

    def set_texto_boton(self, texto):
        self.btn_completar.setText(texto)
