from abc import ABC, abstractmethod
import math

class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


class Carre(Rectangle):
    def __init__(self, cote):
        super().__init__(cote, cote)


class ColorMixin:
    def __init__(self, couleur="blanc"):
        self.couleur = couleur

    def __str__(self):
        return f"{self.__class__.__name__} ({self.couleur}) – aire : {self.aire():.2f}"


class CercleColore(ColorMixin, Cercle):
    def __init__(self, rayon, couleur="blanc"):
        Cercle.__init__(self, rayon)
        ColorMixin.__init__(self, couleur)


class RectangleColore(ColorMixin, Rectangle):
    def __init__(self, largeur, hauteur, couleur="blanc"):
        Rectangle.__init__(self, largeur, hauteur)
        ColorMixin.__init__(self, couleur)


class TriangleColore(ColorMixin, Triangle):
    def __init__(self, base, hauteur, couleur="blanc"):
        Triangle.__init__(self, base, hauteur)
        ColorMixin.__init__(self, couleur)


if __name__ == "__main__":
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(5),
        CercleColore(2, "rouge"),
        RectangleColore(3, 6, "bleu"),
        TriangleColore(4, 3, "vert")
    ]

    for f in formes:
        print(f)
