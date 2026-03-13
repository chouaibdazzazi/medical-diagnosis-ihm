import sys
import random
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton,
    QLabel, QFileDialog, QVBoxLayout, QWidget
)
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt, QPropertyAnimation


class DiagnosticApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Système de Diagnostic Médical (IA)")
        self.setGeometry(200, 200, 500, 500)

        # Widget principal
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # Layout vertical
        self.layout = QVBoxLayout()

        # Titre
        self.title = QLabel("Diagnostic IRM avec IA")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setFont(QFont("Arial", 18, QFont.Bold))
        self.layout.addWidget(self.title)

        # Label image
        self.image_label = QLabel("Aucune image chargée")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel{
                border:2px dashed #3498db;
                padding:20px;
                background-color:#f0f6ff;
            }
        """)
        self.layout.addWidget(self.image_label)

        # Bouton charger
        self.btn_load = QPushButton("Charger une image")
        self.btn_load.clicked.connect(self.load_image)
        self.layout.addWidget(self.btn_load)

        # Bouton prédire
        self.btn_predict = QPushButton("Prédire")
        self.btn_predict.clicked.connect(self.predict)
        self.layout.addWidget(self.btn_predict)

        # Résultat
        self.result_label = QLabel("Résultat : ")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setFont(QFont("Arial", 14))
        self.layout.addWidget(self.result_label)

        self.central_widget.setLayout(self.layout)

        # STYLE GLOBAL
        self.setStyleSheet("""
            QMainWindow{
                background-color:#eaf2ff;
            }

            QPushButton{
                background-color:#3498db;
                color:white;
                font-size:14px;
                padding:10px;
                border-radius:8px;
            }

            QPushButton:hover{
                background-color:#2980b9;
            }

            QLabel{
                font-size:14px;
            }
        """)

    def load_image(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Ouvrir une image", "", "Images (*.png *.jpg *.jpeg)")
        if file_name:
            pixmap = QPixmap(file_name)
            self.image_label.setPixmap(pixmap.scaled(300, 300, Qt.KeepAspectRatio))

    def predict(self):
        classes = ["Glioma", "Meningioma", "Pituitary", "No Tumor"]
        prediction = random.choice(classes)

        # Animation du résultat
        self.result_label.setText("Analyse en cours...")

        self.animation = QPropertyAnimation(self.result_label, b"geometry")
        self.animation.setDuration(500)
        self.animation.start()

        self.result_label.setText(f"Résultat : {prediction}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DiagnosticApp()
    window.show()
    sys.exit(app.exec_())