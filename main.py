import pygame
from camera import Camera
from jeu import Jeu
from terrain import Terrain
from plante import Plante
from portail import Portail
from inventaire import Inventaire


# ouverture de la fenetre pygame
pygame.init()

# renommer la fenetre
pygame.display.set_caption("Stardew Valley")
# instance jeu
jeu = Jeu()
# taille de l'écran
ecran = pygame.display.set_mode((jeu.largeur, jeu.hauteur))
camera = Camera(jeu.largeur, jeu.hauteur)
clock = pygame.time.Clock()
# charge le fond du menu et le bouton play
menu = pygame.image.load("assets/menu.png")
button = pygame.image.load("assets/button.png")
button = pygame.transform.scale(button, (275, 175))
button_rect = button.get_rect()
button_rect.x = 510
button_rect.y = 425

# test
# bloc_test = pygame.image.load("assets/sprites/terrain/bloc_test_collision.png")
# pos_bloc_test = bloc_test.get_rect()
# pos_bloc_test.x = 0
# pos_bloc_test.y = 0

running = True
n = 0  # 0 : Ferme | 1 : Marche | 2 : Mine
while running:
    # en état de jeu
    if jeu.is_playing:
        caseperso_x = (jeu.joueur.rect.centerx - jeu.terr.posx) // jeu.terr.PXCASE
        caseperso_y = (jeu.joueur.rect.centery - jeu.terr.posy) // jeu.terr.PXCASE

        if n == 0:
            largeur_monde, hauteur_monde = jeu.ferme.largeur, jeu.ferme.hauteur
            jeu.ferme.afficher(ecran, camera)
            ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))

            if jeu.pressed.get(pygame.K_p):
                jeu.terr.planter(caseperso_x, caseperso_y, Plante("carote", 10000))

            if jeu.ferme.portail_marche.collision(jeu.joueur.rect):
                n = 1
                jeu.joueur.rect.x, jeu.joueur.rect.y = 320, 320
            elif jeu.ferme.portail_mine.collision(jeu.joueur.rect):
                n = 2
                jeu.joueur.rect.x, jeu.joueur.rect.y = 380, 160

        elif n == 1:
            largeur_monde, hauteur_monde = jeu.marche.largeur, jeu.marche.hauteur
            jeu.marche.afficher(ecran, camera)
            ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))

            if jeu.marche.portail_ferme.collision(jeu.joueur.rect) or jeu.pressed.get(pygame.K_k):
                n = 0
                jeu.joueur.rect.x, jeu.joueur.rect.y = 1260, 100

            if jeu.marche.zone_vente.collision(jeu.joueur.rect):
                print("Vous etes dans la zone de vente ")

            colision_vente = jeu.marche.zone_vente.collision(jeu.joueur.rect)

            if colision_vente and not jeu.vente_effectuee:
                jeu.vente_en_cours = True

            if not colision_vente :
                jeu.vente_effectuee = False

            if jeu.vente_en_cours:
                jeu.fenetre_vente.afficher_fenetre_vente(ecran)
            
        elif n == 2:
            largeur_monde, hauteur_monde = jeu.mine.largeur, jeu.mine.hauteur
            jeu.mine.afficher(ecran, camera)
            ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))

            if jeu.mine.portail_ferme.collision(jeu.joueur.rect):
                n = 0
                jeu.joueur.rect.x, jeu.joueur.rect.y = 400, 550

        camera.suivre(jeu.joueur.rect, largeur_monde, hauteur_monde)

        if not jeu.vente_en_cours:
            jeu.joueur.update(jeu, jeu.terr, largeur_monde, hauteur_monde, caseperso_x, caseperso_y, Plante, n)

        jeu.terr.pousseplante(jeu.terr)
        # if jeu.joueur.rect.colliderect(pos_bloc_test) :
        #    pygame.quit()

        jeu.joueur.inventaire.afficher_inventaire(ecran)

        font = pygame.font.Font(None, 36)
        argent_text = font.render(f"Monnaie : {jeu.argent} pièces", True, (255, 255, 255))
        ecran.blit(argent_text, (10, 10))

    else:
        # ajouter le fond du menu
        ecran.blit(menu, (0, 0))
        ecran.blit(button, button_rect)

    for event in pygame.event.get():
        # quitter la fenetre
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            jeu.pressed[event.key] = True  # la touche est active
        elif event.type == pygame.KEYUP:  # la touche n'est plus utilisée
            jeu.pressed[event.key] = False
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if jeu.vente_en_cours:
                resultat = jeu.fenetre_vente.verifier_clic_bouton(event.pos)

                if resultat == "oui" :
                    montant = jeu.joueur.inventaire.vente()
                    jeu.argent += montant
                    jeu.vente_en_cours = False
                    jeu.vente_effectuee = True


                elif resultat == "non" :
                    jeu.vente_en_cours = False
                    jeu.vente_effectuee = True


            # le joueur clique sur le bouton play
            if button_rect.collidepoint(event.pos):
                # le jeu se lance
                jeu.is_playing = True

    pygame.display.flip()
    clock.tick(60)  # 30 fps etait trop bas rendu non plaisant
