import pygame


class Portail:

    def __init__(
        self,
        nom_endroit,
        nom_bloc_collision,
        portailpos_x,
        portailpos_y,
        taille_bloc=(50, 50),#valeur par defaut 
    ):
        
        self.image_bloc_endroit = pygame.image.load(
            f"assets/sprites/terrain/{nom_bloc_collision}.png"
        )
        
        self.image_bloc_endroit = pygame.transform.scale(
                self.image_bloc_endroit, taille_bloc
            )
        self.portailpos = self.image_bloc_endroit.get_rect()
        self.portailpos.x = portailpos_x
        self.portailpos.y = portailpos_y

    def afficher_endroit(self, ecran, camera):
        ecran.blit(self.endroit_image, camera.appliquer((0, 0)))

    def afficher_portail(self, ecran, camera):
        ecran.blit(self.image_bloc_endroit, camera.appliquer(self.portailpos))

    def collision(self, other):
        if self.portailpos.colliderect(other):
            return True
        return False
