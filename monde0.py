import pygame
from portail import Portail 
from plante import Plante


class Monde0() :
    def monde_marche(self,ferme,jeu,ecran,camera,caseperso_x,caseperso_y,n): 
        # ici on regroupe tout ce qu'il faut afficher dans le monde 0 (monde de depart)
        #ecran.blit(background, camera.appliquer((0, 0)))  # ecran noir si on l'enleve

        ferme.afficher_endroit(ecran, camera.appliquer((0, 0)))
        jeu.terr.afficher(ecran, camera)  # affiche le terrain pour la recolte  , lorsqu'on l'enleve le personnage va tres vite
        ferme.afficher_portail(ecran, camera.appliquer(ferme.portailpos))  # affiche le bloc portail
        ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))  # affiche le personnage
        if jeu.pressed.get(pygame.K_p):
            jeu.terr.planter(caseperso_x, caseperso_y, Plante("carote", 10000))  # permet de planter avec la touche p
        if ferme.collision(jeu.joueur.rect):
            jeu.joueur.rect.x, jeu.joueur.rect.y = 1280 // 4, 320
            n = 1      
            return n                      
                                      
                                      
                                      
                                      
                                      
                                      
                                               
                                      
                                      
                                      
                                      
                                      
                                      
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