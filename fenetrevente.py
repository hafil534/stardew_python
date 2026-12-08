import pygame

class FenetreVente :

    def __init__(self):
        self.box = pygame.image.load("assets/fenetre_vente.png")
        self.text = "Voulez vous vendre tous vos objets ?"
        self.font = pygame.font.Font(None, 25)
        self.boutton_oui = pygame.image.load("assets/yesbutton.png")
        self.boutton_non = pygame.image.load("assets/nobutton.png")

        self.box = pygame.transform.scale(self.box, (400, 200))
        self.boutton_oui = pygame.transform.scale(self.boutton_oui, (100, 50))
        self.boutton_non = pygame.transform.scale(self.boutton_non, (100, 50))

        self.box_rect = self.box.get_rect(center=(600, 360))
        self.boutton_oui_rect = self.boutton_oui.get_rect(center=(500, 400))
        self.boutton_non_rect = self.boutton_non.get_rect(center=(700,400))

    def afficher_fenetre_vente(self, ecran):
        ecran.blit(self.box, self.box_rect)
        ecran.blit(self.boutton_oui, self.boutton_oui_rect)
        ecran.blit(self.boutton_non, self.boutton_non_rect)
        text = self.font.render(self.text, False, (0, 0, 0)) 
        ecran.blit(text, (self.box_rect.x + 45, self.box_rect.y + 80))

    def verifier_clic_bouton(self, position):
        if self.boutton_oui_rect.collidepoint(position):
            return "oui"
        elif self.boutton_non_rect.collidepoint(position):
            return "non"
        else:
            return None

