from Item import Item

class Personnage:
    vie = 100
    attaque = 25
    defense = 25
    endurance = 100
    endurance_par_coup = 25
    pseudo : str
    sous_boost : bool = False
    inventaire : dict = {}

    def __init__(self, pseudo : str, items = None):
        self.pseudo = pseudo
        if items != None:
            self.inventaire["cape"] = items["cape"]
            self.inventaire["coiffe"] = items["coiffe"]
            self.inventaire["anneau"] = items["anneau"]
        else:
            print("*****************************************************************************************")
            print(f"*** {self.pseudo} n'as pas d'équipement, il utilise l'équipement par defaut du jeu !  ***") 
            print("*****************************************************************************************")
            self.inventaire = {"cape" : Item("cape", "cape par defaut", "classic", 0, 0, 0, 0),
                         "coiffe" : Item("coiffe", "coiffe par defaut", "classic", 0, 0, 0, 0),
                         "anneau" : Item("anneau", "anneau par defaut", "classic", 0, 0, 0, 0)}
        self.load_stuff()

    def attaquer(self, cible):
        if cible.vie <= 0:
            return "perso deja K.O"
        cible.vie = cible.vie - self.attaque
        if self.sous_boost:
            self.sous_boost = False
            self.attaque = 25
        return f"{self.pseudo} enlever {self.attaque} a {cible.pseudo}, il reste {cible.vie} HP a {cible.pseudo}"

    def presentation(self):
       info = f"Je suis {self.pseudo}, j'ai {self.vie} points de vie, avec {self.attaque} pour attaque, j'ai une endurance de {self.endurance} et une défense de {self.defense} !\n"
       info += f"Voici mon équipements actuel :"
       for item in self.inventaire.values():
           info += item.presentation()
       return info

    def soins(self):
        if self.vie == 100:
            return "Votre vie est deja au max !!"
        elif self.vie <= 0:
            return "Personnage deja K.O, impossible de soigner !"
        self.vie = self.vie + self.attaque
        return f"{self.pseudo} viens de se soigner !"

    def crier(self):
        attaque_sous_crie = (self.attaque * 0.20) + self.attaque
        # self.attaque *= 1.20 # permet en 1 fois de faire le calcul des 20%
        self.attaque = attaque_sous_crie
        self.sous_boost = True
        return f"{self.pseudo} viens de crier, il attaque maintenant a : {self.attaque}"

    def load_stuff(self):
        for item in self.inventaire.values():
            self.attaque += item.bonus_attaque
            self.vie += item.bonus_vitalite
            self.defense += item.bonus_defense
            self.endurance += item.bonus_endurance