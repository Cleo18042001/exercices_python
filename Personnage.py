class Personnage():
    pseudo:str
    attaque = 25
    vie = 100
    esquive = 25     #(esquive)
    endurance = 100   #(10 pour 1 coup 15 pour coup critique)
 
    endurance_par_coup = 25
    sous_boost:bool = False
    heal_before:bool = False
 
    def __init__(self,pseudo:str):
        self.pseudo = pseudo
       
 
    def attaquer(self, cible):
        if cible.vie <= 0:
            return "perso deja KO"
        if self.heal_before:
            self.heal_before = False
        cible.vie -= self.attaque
        if self.sous_boost:
            self.sous_boost = False
            self.attaque = 25
        return f"{self.pseudo} enleve {self.attaque} a {cible.pseudo}, il reste {cible.vie} HP a {cible.pseudo}"      
   
#voir info    
    def presentation(self):
        return f"Je suis {self.pseudo}, j'ai {self.vie} HP, avec {self.attaque} pour attaque!"
 
#1/2 tour soin = montant d'attaque
    def soigner(self):
        if self.vie == 100:
            return "Votre vie est deja au max"
        elif self.vie <= 0:
            return "perso deja KO, impossible de soigner"
        if not self.heal_before:
            self.vie += self.attaque
            self.heal_before = True
            return f"{self.pseudo} vient de se soigner"
        return f"impossible de soigner"
 
#buff 20% de l'atk sur l'atk pour le prochain coup
    def crier(self):
        if self.heal_before:
            self.heal_before = False
        attaque_sous_crie= self.attaque + self.attaque * 20 / 100
        # self.attaque *= 0.2 # permet en 1 de faire le calcul des 20%
        self.attaque = attaque_sous_crie
        self.sous_boost = True
        return f"{self.pseudo} vient de crier, il attaque maintenant a {self.attaque}"
 
 
from Personnage import Personnage
 
toto = Personnage("Toto")
tata = Personnage("Tata")
 
# toto.attaquer(tata)
print(tata.presentation())
# print(tata.soins())
 
# print(tata.attaque)
# tata.crier()
# print(tata.attaque)
print(f"""
    *** LE COMBAT COMMENCE ! ***
            {toto.pseudo} VS {tata.pseudo}
    """)
print(toto.attaquer(tata))
print(tata.crier())
print("toto hp 1 :",toto.vie)
print(tata.attaquer(toto))
print("toto hp 2 :",toto.vie)
print(tata.attaquer(toto))
print("toto hp 3 :",toto.vie)
print(toto.soigner())
print("toto hp 4 :",toto.vie)
print(toto.soigner())
print("toto hp 5 :",toto.vie)
 
 