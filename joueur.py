import pygame
from inventaire import Inventaire
from plante import Plante


class Joueur(pygame.sprite.Sprite) :

    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('assets/sprites/joueur/persodroite.png')
        #self.image = pygame.transform.scale(self.image, (50, 50))
        #self.imagedroit = pygame.transform.scale(pygame.image.load("assets/sprites/joueur/persodroite.png"), (50, 50))
        self.imagedroit = pygame.image.load("assets/sprites/joueur/persodroite.png")
        #self.imagegauche = pygame.transform.scale(pygame.image.load("assets/sprites/joueur/persogauche.png"), (50, 50))
        self.imagegauche = pygame.image.load("assets/sprites/joueur/persogauche.png")
        self.rect = self.image.get_rect()
        self.rect.x = 200
        self.rect.y = 100
        self.inventaire = Inventaire()

    # modifier les coordonnée donc déplacer le joueur
    def move_right(self):
        self.rect.x += 4

    def move_left(self):
        self.rect.x -= 4

    def move_up(self):
        self.rect.y -= 4

    def move_down(self):
        self.rect.y += 4


    
                        
    def update(self,jeu,terr,largeur_monde,hauteur_monde,caseperso_x,caseperso_y,Plante,n):
        # vérifie ou le jouer veut aller (droite, gauche, haut, bas)
                if jeu.pressed.get(pygame.K_RIGHT) and jeu.joueur.rect.x + jeu.joueur.rect.width < largeur_monde:
                    jeu.joueur.image = jeu.joueur.imagedroit
                    jeu.joueur.move_right()
                if jeu.pressed.get(pygame.K_LEFT) and jeu.joueur.rect.x > 0:
                    jeu.joueur.image = jeu.joueur.imagegauche
                    jeu.joueur.move_left()
                if jeu.pressed.get(pygame.K_UP) and jeu.joueur.rect.y > 0:
                    jeu.joueur.move_up()

                if jeu.pressed.get(pygame.K_DOWN) and jeu.joueur.rect.y + jeu.joueur.rect.height < hauteur_monde:
                    jeu.joueur.move_down()
                if n == 0:
                    # planter avec la touche p
                    if jeu.pressed.get(pygame.K_p):
                        terr.planter(caseperso_x, caseperso_y, Plante("carote", 10000))
                    if (
                        jeu.pressed.get(pygame.K_r)
                        and 0 <= caseperso_x < terr.nbcasesLarg
                        and 0 <= caseperso_y < terr.nbcasesLong
                    ):
                        if (
                            terr.grid[caseperso_y][caseperso_x]["plante"] is not None
                            and terr.grid[caseperso_y][caseperso_x]["plante"].plantepret()
                        ):
                            terr.retireplante(caseperso_x, caseperso_y)
                            jeu.joueur.inventaire.ajout_objet("carote", 1)