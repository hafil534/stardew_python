import pygame
from jeu import Jeu
from terrain import Terrain
from plante import Plante
from portail import Portail
from camera import Camera
from inventaire import Inventaire
# ouverture de la fenetre pygame
pygame.init()
ferme =  [ Portail(
    nom_endroit="ferme",
    nom_bloc_collision="bloc_collision",
    #en gros y a un portail ici 
    portailpos_x=200 ,
    portailpos_y=0,
    #si jamais on le prend on est envoye ici 
    futurpositionjoueurX=20,
    futurpositionjoueurY=20,
    #l'endroit en question
    n = 1,
),Portail(
    nom_endroit="mine",
    nom_bloc_collision="bloc_collision",
    portailpos_x=400,
    portailpos_y=0,
    futurpositionjoueurX=20,
    futurpositionjoueurY=20,
    n = 2)
]
marche =  [ Portail(
    nom_endroit="marche",
    nom_bloc_collision="bloc_collision",
    portailpos_x=200,
    portailpos_y=200,
    futurpositionjoueurX=20,
    futurpositionjoueurY=20,
    n = 0,
)]
mine =  [ Portail(
    nom_endroit="mine",
    nom_bloc_collision="bloc_collision",
    portailpos_x=200,
    portailpos_y=200,
    futurpositionjoueurX=20,
    futurpositionjoueurY=20,
    n = 0
)]

# renommer la fenetre
pygame.display.set_caption("Stardew Valley")
# instance jeu
jeu = Jeu()
# taille de l'écran
ecran = pygame.display.set_mode((jeu.largeur, jeu.hauteur))
camera = Camera(jeu.largeur, jeu.hauteur)
clock = pygame.time.Clock()
# image de fond
#background = pygame.image.load("assets/background.jpg")
# charge le fond du menu et le bouton play
menu = pygame.image.load("assets/menu.png")
button = pygame.image.load("assets/button.png")
button = pygame.transform.scale(button, (275, 175))
button_rect = button.get_rect()
button_rect.x = 510
button_rect.y = 425
inventaire =Inventaire()

### instance terrain

jeu.terr.planter(2, 2, Plante("carote", 10000))
# test
# bloc_test = pygame.image.load("assets/sprites/terrain/bloc_test_collision.png")
# pos_bloc_test = bloc_test.get_rect()
# pos_bloc_test.x = 0
# pos_bloc_test.y = 0

running = True
n=0
#j'ai mis ca la sinon ca bug frr si ca commence a me tailler la  
caseperso_x=0
caseperso_y=0
while running:
    # en état de jeu
    if jeu.is_playing:

        # Taille de la zone active pour la caméra et les limites du monde
        if n == 0:
            largeur_monde = ferme[0].endroit_image.get_width()
            hauteur_monde = ferme[0].endroit_image.get_height()
        elif n == 1 : 
            largeur_monde = marche[0].endroit_image.get_width()
            hauteur_monde = marche[0].endroit_image.get_height()
        else : 
            largeur_monde = mine[0].endroit_image.get_width()
            hauteur_monde = mine[0].endroit_image.get_height()
        if n == 0:

            ferme[0].afficher_endroit(ecran, camera)
            jeu.terr.afficher(ecran, camera)
            for portail_ferme in ferme : 
                portail_ferme.afficher_portail(ecran, camera)
            ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))  # affiche le personnage

            
            #ecran.blit(background, camera.appliquer((0, 0)))  # ecran noir si on l'enleve
            #jeu.terr.afficher(ecran, camera)  # affiche le terrain pour la recolte  , lorsqu'on l'enleve le personnage va tres vite
            #marche.afficher_portail(ecran, camera)  # affiche le bloc portail
            #ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))  # affiche le personnage
                    # factoriser,liste
            if jeu.pressed.get(pygame.K_p):
                jeu.terr.planter(caseperso_x, caseperso_y, Plante("carote", 10000))  # permet de planter avec la touche p
            for portail_ferme in ferme : 
                if portail_ferme.collision(jeu.joueur.rect):
                    n = portail_ferme.n 
                    jeu.joueur.rect.x = portail_ferme.futurpositionjoueurX
                    jeu.joueur.rect.y = portail_ferme.futurpositionjoueurY

        
        if n == 1:
            marche[0].afficher_endroit(ecran, camera)
            for portail_marche in marche : 
                portail_marche.afficher_portail(ecran,camera)
            ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))

            for portail_marche in marche : 
                if portail_marche.collision(jeu.joueur.rect):
                    n = portail_marche.n
                    jeu.joueur.rect.x = portail_marche.futurpositionjoueurX
                    jeu.joueur.rect.y = portail_marche.futurpositionjoueurY

            #if jeu.pressed.get(pygame.K_k):
            #    n = 0
             #   jeu.joueur.rect.x, jeu.joueur.rect.y = 50, 320
        if n == 2:
            mine[0].afficher_endroit(ecran, camera)
            #aze faudra dire au prof qu'on a une methode generation de crystaux aleatoire  faut larp maxing 
            for portail_mine in mine : 
                portail_mine.afficher_portail(ecran,camera)
            ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))
        
            for portail_mine in mine : 
                if portail_mine.collision(jeu.joueur.rect):
                    n = portail_mine.n
                    jeu.joueur.rect.x = portail_mine.futurpositionjoueurX
                    jeu.joueur.rect.y = portail_mine.futurpositionjoueurY


        camera.suivre(jeu.joueur.rect, largeur_monde, hauteur_monde)
        caseperso_x = (jeu.joueur.rect.centerx - jeu.terr.posx) // jeu.terr.PXCASE
        caseperso_y = (jeu.joueur.rect.centery - jeu.terr.posy) // jeu.terr.PXCASE

        # ajouter l'image de fond dans l'interface pygame
        # ecran.blit(background, camera.appliquer((0, 0)))
        # terr.afficher(ecran, camera)
        # ajouter l'image du joueur dans l'interface pygame
        # ecran.blit(jeu.joueur.image, camera.appliquer(jeu.joueur.rect))

        
                # rafraichissement,synchroniser les mondes, ralentir le jeu pour que ce soit plus agreable , rien ne le ralenti .
            # ecran.blit(marche.bloc_marche, camera.appliquer(marche.pos_bloc_marche))  # affiche l'endroit referencant le marche
            # marche.afficher_endroit(ecran, camera)

        # ecran.blit(camera.appliquer(bloc_test), pos_bloc_test)
       
       
        
        jeu.joueur.update(jeu,jeu.terr,largeur_monde,hauteur_monde,caseperso_x,caseperso_y,Plante,n,inventaire)
     
        jeu.terr.pousseplante(jeu.terr)
        # if jeu.joueur.rect.colliderect(pos_bloc_test) :
        #    pygame.quit()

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
            # le joueur clique sur le bouton play
            if button_rect.collidepoint(event.pos):
                # le jeu se lance
                jeu.is_playing = True

    pygame.display.flip()
    clock.tick(30)