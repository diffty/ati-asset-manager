from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QWidget, QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QSizePolicy
from PySide6.QtGui import QImageReader, QPixmap
from PySide6.QtCore import Qt


class ImagePreviewWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.layout_principal = QVBoxLayout()
        self.setLayout(self.layout_principal)

        self.image_container = QLabel()
        self.layout_principal.addWidget(self.image_container)

        image_container_size_policy = QSizePolicy()
        image_container_size_policy.setVerticalPolicy(QSizePolicy.Policy.Ignored)
        image_container_size_policy.setHorizontalPolicy(QSizePolicy.Policy.Ignored)
        self.image_container.setSizePolicy(image_container_size_policy)

        self.image_donnees = None

        self.setMinimumWidth(200)
        self.setMinimumHeight(200)

    def changer_fichier_image(self, chemin_nouvelle_image):
        reader_de_nouvelle_image = QImageReader(chemin_nouvelle_image)
        self.image_donnees = QPixmap.fromImageReader(reader_de_nouvelle_image)
        self.image_container.setPixmap(self.image_donnees)
        self.ajuster_taille_image()

    def vider_image(self):
        self.image_container.clear()
    
    def resizeEvent(self, event):
        if self.image_donnees:
            self.ajuster_taille_image()

    def ajuster_taille_image(self):
        if self.image_donnees:
            nouveau_image_donnees = self.image_donnees.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio
            )
            self.image_container.setPixmap(nouveau_image_donnees)


if __name__ == "__main__":
    app = QApplication()

    mon_widget = ImagePreviewWidget()
    mon_widget.show()
    mon_widget.changer_fichier_image("/Users/diffty/Downloads/this-cat-is-fucked-up-bruh-juno.png")
    app.exec()
