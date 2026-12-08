import pygame 

class Inventaire :

    def __init__(self, taille = 3) :
        #création de l'inventaire avec le nom de l'objet et sa quantité pour chaque slot
        self.inventaire = [[None, 0] for i in range (taille)] 


    # fonction pour ajouter un objet dans l'inventaire
    def ajout_objet (self, objet, quantite):

        for slot in self.inventaire :
            # on parcourt tous les slot jusqu'a ce qu'on trouve un slot avec l'objet recherché 
            if slot[0] == objet :
                slot[1] += quantite
                return True

        for slot in self.inventaire :

            #si cette fois le slot est vide on rajoute l'objet
            if slot[0] is None : 
                slot[0] = objet
                slot[1] = quantite
                return True

        # l'inventaire n'a plus de place
        return False

    # fonction pour retirer un objet dans l'inventaire
    def retirer_objet(self, objet, quantite):
        
        for slot in self.inventaire :
            if slot[0] == objet:

                if slot[1] < quantite :
                    return False

                slot[1] -= quantite

                #on vide le slot car il n'y a plus d'objet
                if slot[1] == 0 :
                    slot[0] = None

                return True
            
        return False

    

    def vente(self):

        prix_objets = {
            "blé" : 1,
            "carote" : 2,
            "minerai" : 10,
        }

        gain_argent = 0


        for slot in self.inventaire:
            
            if slot[0] is not None and slot[1] > 0:
                prix =  prix_objets.get(slot[0], 0)
                gain_argent += prix * slot[1]

                # on vide le slot
                slot[0] = None
                slot[1] = 0
       
        return gain_argent
    

    def afficher_inventaire(self, ecran):

        x = 100
        y = 680

        font = pygame.font.Font(None, 20)

        for slot in self.inventaire:
            if slot[0] is not None:
                nom_objet = slot[0]
                quantite = slot[1]
                text = font.render(f"{nom_objet} : {quantite}", True, (255, 255, 255))
            else :
                text = font.render("Emplacement vide", True, (255, 255, 255))

            ecran.blit(text, (x, y))
            x += 200
            
    
               