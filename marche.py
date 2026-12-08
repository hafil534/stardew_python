import pygame
from portail import Portail


class Marche:

    def __init__(self):
        self.background = pygame.image.load("assets/sprites/carte/background_marche.jpg")
        self.largeur = self.background.get_width()
        self.hauteur = self.background.get_height()

        # Portail pour revenir à la ferme
        self.portail_ferme = Portail(
            nom_endroit="background_ferme",
            nom_bloc_collision="bloc_collision",
            portailpos_x=320,
            portailpos_y=450,
            taille_bloc=(60, 60),
        )
        self.zone_vente = Portail(
            nom_endroit = "zone_vente",
            nom_bloc_collision = "bloc_collision",
            portailpos_x = 500 ,
            portailpos_y = 300,
            taille_bloc = (100, 100),
        )

    def afficher(self, ecran, camera):
        ecran.blit(self.background, camera.appliquer((0, 0)))
        self.portail_ferme.afficher_portail(ecran, camera)

                   
                                      
                                      
                                      
                                               
                                      
                                      
                                      
                                      
                                      
                                      
               #def __init__(self,nom_du_monde):
               #       self.nom_du_monde = nom_du_monde                     
                                                                                                            # ici on regroupe tout ce qu'il faut afficher dans le monde 0 (monde de depart)
        #ecran.blit(background, camera)                                                                      # ecran noir si on l'enleve
        # ecran.blit(background, camera.appliquer((0, 0)))  # ecran noir si on l'enleve
        #jeu.terr.afficher(ecran, camera)                                                                   # affiche le terrain pour la recolte  , lorsqu'on l'enleve le personnage va tres vite
        # ????? 
        #self.nom_monde.afficher_portail(ecran, camera)                                                          # affiche le bloc portail
        #ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))                                     # affiche le personnage
                                                                                                                # factoriser,liste
        #if self.pressed.get(pygame.K_p):
        #    self.terr.planter(caseperso_x, caseperso_y, Plante("carote", 10000))                                 # permet de planter avec la touche p
            
        #if marche.collision(jeu.joueur.rect):
        #    n = 1
        #    self.joueur.rect.x, jeu.joueur.rect.y = 1280 // 4, 320