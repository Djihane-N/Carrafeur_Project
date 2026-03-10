import random
import time
class Feu:
    def __init__(self, nom):
        self.nom = nom
        self.etat = "ROUGE"

    def passer_au_vert(self):
        self.etat = "VERT"

    def passer_au_rouge(self):
        self.etat = "ROUGE"
class Carrefour:
    def __init__(self):
        self.feu_NS = Feu("Nord-Sud")
        self.feu_EO = Feu("Est-Ouest")
        self.feu_pieton = Feu("Piétons")

    def afficher_etat(self):
        print("\n=== ÉTAT DU CARREFOUR ===")
        print(f"Feu {self.feu_NS.nom} : {self.feu_NS.etat}")
        print(f"Feu {self.feu_EO.nom} : {self.feu_EO.etat}")
        print(f"Feu {self.feu_pieton.nom} : {self.feu_pieton.etat}")
        
def simuler_carrefour(cycles=5):
    carrefour = Carrefour()

    for cycle in range(cycles):
        print(f"\nCYCLE {cycle + 1}")

        #   Nord-Sud vert
        duree_ns = random.randint(5, 10)
        carrefour.feu_NS.passer_au_vert()
        carrefour.feu_EO.passer_au_rouge()
        carrefour.feu_pieton.passer_au_rouge()

        carrefour.afficher_etat()
        print(f"Durée NS : {duree_ns} secondes")
        time.sleep(1)

        #   Est-Ouest vert
        duree_eo = random.randint(5, 10)
        carrefour.feu_NS.passer_au_rouge()
        carrefour.feu_EO.passer_au_vert()
        carrefour.feu_pieton.passer_au_rouge()

        carrefour.afficher_etat()
        print(f"Durée EO : {duree_eo} secondes")
        time.sleep(1)

        #  Piétons
        duree_pieton = random.randint(3, 6)
        carrefour.feu_NS.passer_au_rouge()
        carrefour.feu_EO.passer_au_rouge()
        carrefour.feu_pieton.passer_au_vert()

        carrefour.afficher_etat()
        print(f"Durée piétons : {duree_pieton} secondes")
        time.sleep(1)

    print("\n Simulation terminée")
simuler_carrefour(cycles=5)
