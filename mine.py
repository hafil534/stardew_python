import pygame
from terrain import Terrain
from portail import Portail


class Mine:

    def __init__(self):
        self.background = pygame.image.load("assets/sprites/carte/background_mine.png")
        self.largeur = self.background.get_width()
        self.hauteur = self.background.get_height()

        self.terr = Terrain(958, 797, 1350, 400, "mine_cristaux")

        self.portail_ferme = Portail(
            nom_endroit="background_ferme",
            nom_bloc_collision="entre_mine",
            portailpos_x=360,
            portailpos_y=40,
            taille_bloc=(120, 80),
        )

    def afficher(self, ecran, camera):
        ecran.blit(self.background, camera.appliquer((0, 0)))
        self.terr.afficher(ecran, camera)
        self.portail_ferme.afficher_portail(ecran, camera)
