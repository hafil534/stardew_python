import pygame
from plante import Plante


class Monde1() :
    def monde1(self, ferme,ecran,camera,jeu, caseperso_x,caseperso_y n):
        ferme.afficher_endroit(ecran,camera.appliquer((0, 0)))
        jeu.terr.afficher(ecran,camera)
        ferme.afficher_portail(ecran,camera.appliquer(ferme.portailpos))
        ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))

        if jeu.pressed.get(pygame.K_p):
            jeu.terr.planter(caseperso_x, caseperso_y, Plante("carote", 10000))

        if ferme.collision(jeu.joueur.rect):
            n = 1
            jeu.joueur.rect.x, jeu.joueur.rect.y = 1280 // 4, 320

        return n