import pygame
from joueur import Joueur
from plante import Plante
from terrain import Terrain
from inventaire import Inventaire
from ferme import Ferme
from marche import Marche
from mine import Mine
from fenetrevente import FenetreVente


# création d'une classe jeu
class Jeu:
    def __init__(self):
        self.largeur = 1200
        self.hauteur = 720
        self.is_playing = False
        # générer le joueur
        self.joueur = Joueur()
        # les 3 zones du jeu
        self.ferme = Ferme()
        self.marche = Marche()
        self.mine = Mine()
        # terrain principal (ferme)
        self.terr = self.ferme.terr
        # stocker les touches appuyées
        self.pressed = {}
        self.fenetre_vente = FenetreVente()
        self.argent = 0
        self.vente_en_cours = False
        self.vente_effectuee = False


    