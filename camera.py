import pygame


class Camera:
    def __init__(self, largeur_ecran, hauteur_ecran):
        self.largeur = largeur_ecran
        self.hauteur = hauteur_ecran
        self.offset_x = 0
        self.offset_y = 0

    def suivre(self, cible_rect, largeur_monde=None, hauteur_monde=None):
        #Centre la caméra sur cible_rect
        self.offset_x = cible_rect.centerx - self.largeur // 2
        self.offset_y = cible_rect.centery - self.hauteur // 2

        if largeur_monde is not None:
            max_x = max(0, largeur_monde - self.largeur)
            self.offset_x = max(0, min(self.offset_x, max_x))

        if hauteur_monde is not None:
            max_y = max(0, hauteur_monde - self.hauteur)
            self.offset_y = max(0, min(self.offset_y, max_y))

    def appliquer(self, cible):
        if isinstance(cible, pygame.Rect):
            return cible.move(-self.offset_x, -self.offset_y)
        x, y = cible
        return (x - self.offset_x, y - self.offset_y)