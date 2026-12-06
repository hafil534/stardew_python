import pygame

class Terrain:
    PXCASE = 60  #taille case en px 

    def __init__(self, largeur, longueur, posx, posy,spritename):
    	#dimentions et norbre de cases dans la grille
        self.posx = posx
        self.posy = posy    
        self.largeur = largeur 
        self.longeur = longueur
        self.nbcasesLarg = largeur // self.PXCASE
        self.nbcasesLong = longueur // self.PXCASE
        # charger l'image du terrain
        self.sprite = pygame.image.load(f'assets/sprites/terrain/{spritename}.png')
        # redimensionner l'image du terrain pour qu'elle prennent la longeur et la largeur a laquelle on linitialise
        #self.sprite = pygame.transform.scale(self.sprite,(largeur, longueur))
        # grille du terrain
        self.grid = [
            [
                {
                    "plante": None,
                }
                for x in range(self.nbcasesLarg)
            ]
            for y in range(self.nbcasesLong)
        ]
    
    def planter(self, x, y, plante):
        if 1 <= x < self.nbcasesLarg-1 and 1 <= y < self.nbcasesLong-1:
            if self.grid[y][x]["plante"] is None:
                self.grid[y][x]["plante"] = plante
                return True
        return False

    def retireplante(self,x,y,inventaire):
        if 1 <= x < self.nbcasesLarg-1 and 1 <= y < self.nbcasesLong-1:
            if self.grid[y][x]["plante"] is not None:
                self.grid[y][x]["plante"] = None
                inventaire.ajout_objet(self.grid[y][x]["plante"],1)
                return True
        return False

    def afficher(self, surface_ecran, camera):
        surface_ecran.blit(self.sprite, camera.appliquer((self.posx, self.posy)))

        for y in range(self.nbcasesLong):
            for x in range(self.nbcasesLarg):
                plante = self.grid[y][x]["plante"]
                if plante is not None:
                    posxP = self.posx + (x * self.PXCASE)
                    posyP = self.posy + (y * self.PXCASE)
                    surface_ecran.blit(plante.image, camera.appliquer((posxP, posyP)))

    def pousseplante(self,terr):
        for y in range(terr.nbcasesLong):
            for x in range(terr.nbcasesLarg):
                if terr.grid[y][x]["plante"] is not None:
                    terr.grid[y][x]["plante"].croissance()