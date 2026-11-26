import sys
from PySide6.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)
etiqueta = QLabel("Actividad 1 cuaderno clase")
etiqueta.resize(600, 350)
etiqueta.setMinimumSize(400 ,250)
etiqueta.show()
sys.exit(app.exec())