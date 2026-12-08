import pygame
from terrain import Terrain
from plante import Plante
from portail import Portail


class Ferme:

    def __init__(self):
        self.background = pygame.image.load("assets/sprites/carte/background_ferme.jpg")
        self.largeur = self.background.get_width()
        self.hauteur = self.background.get_height()-50

        # Terrain la ferme
        self.terr = Terrain(847, 841, 1600, 500, "champ")
        self.terr.planter(2, 2, Plante("carote", 10000))

        #décor
        self.chemin_image = pygame.image.load("assets/sprites/terrain/chemin.png")
        self.chemin_pos = (400, 850)

        self.route_image = pygame.image.load("assets/sprites/terrain/route.png")
        self.route_pos = (1000, 0)

        

        self.portail_marche = Portail(
            nom_endroit="background_marche",
            nom_bloc_collision="bloc_collision",
            portailpos_x=1260,
            portailpos_y=10,
            taille_bloc=(60, 60),
        )

        self.portail_mine = Portail(
            nom_endroit="background_mine",
            nom_bloc_collision="entre_mine",
            portailpos_x=300,
            portailpos_y=700,
            taille_bloc=(401, 258),
        )

    def afficher(self, ecran, camera):
        ecran.blit(self.background, camera.appliquer((0, 0)))  # ecran noir si on l'enleve
        ecran.blit(self.route_image, camera.appliquer(self.route_pos))
        ecran.blit(self.chemin_image, camera.appliquer(self.chemin_pos))
        self.terr.afficher(ecran, camera)  # affiche le terrain pour la recolte
        self.portail_marche.afficher_portail(ecran, camera)  # affiche le portail vers le marche
        self.portail_mine.afficher_portail(ecran, camera)  # affiche l'echelle vers la mine
