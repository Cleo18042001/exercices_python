# === Classe Joueur ===
class Joueur:
    def __init__(self, nom: str):
        self.nom = nom
        self.niveau = 1
        self.xp = 0
        self.xp_prochain_niveau = 150

    def gagner_combat(self, xp_gagne: int):
        print(f"{self.nom} a gagné {xp_gagne} XP en combat.")
        self.xp += xp_gagne
        self.verifier_niveau()

    def verifier_niveau(self):
        while self.xp >= self.xp_prochain_niveau:
            self.xp -= self.xp_prochain_niveau
            self.niveau += 1
            self.xp_prochain_niveau = int(self.xp_prochain_niveau * 1.5)
            print(f" {self.nom} passe au niveau {self.niveau} !")

    def presentation(self):
        pourcentage = (self.xp / self.xp_prochain_niveau) * 100
        return f"{self.nom} | Niveau: {self.niveau} | XP : {self.xp}/{self.xp_prochain_niveau} ({pourcentage:.2f}%)"

    def __str__(self):
        return self.presentation()

# === Fonctions menu ===
def afficher_menu():
    print("\n*** MENU MINI JEU ***\n")
    print("1 : Gestion personnage")
    print("    1.a : Renommer le personnage")
    print("    1.b : Gestion des caractéristiques (+1 point par niveau)")
    print("    1.c : Équipements du perso")
    print("2 : Gestion équipements")
    print("    2.a : Ajouter un équipement")
    print("    2.b : Modifier un équipement")
    print("    2.c : Supprimer un équipement")
    print("3 : Gestion du jeu")
    print("    3.a : Règles du jeu")
    print("0 : Quitter le jeu")

def menu_principal():
    joueur = Joueur("Aurélien")
    joueur = Joueur("Cléo")

    while True:
        afficher_menu()
        choix = input("\nFais ton choix : ").strip().lower()

        if choix == "1.a":
            nouveau_nom = input("Entrez un nouveau nom pour votre personnage : ")
            joueur.nom = nouveau_nom
            print(f" Le nom du personnage est maintenant : {joueur.nom}")
        elif choix == "1.b":
            print(" Gestion des caractéristiques (à implémenter)")
        elif choix == "1.c":
            print(" Équipements du personnage (à implémenter)")
        elif choix == "2.a":
            print(" Ajouter un équipement (à implémenter)")
        elif choix == "2.b":
            print(" Modifier un équipement (à implémenter)")
        elif choix == "2.c":
            print(" Supprimer un équipement (à implémenter)")
        elif choix == "3.a":
            print("\n RÈGLES DU JEU :\n- Gagne de l'XP en combat\n- Chaque niveau te donne +1 point de caractéristique\n- Équipe ton perso pour devenir plus fort !")
        elif choix == "0":
            print(" Au revoir !")
            break
        else:
            print(" Choix invalide, essaie encore.")

        print("\n--- Statut du personnage ---")
        print(joueur)

# === Lancement ===
if __name__ == "__main__":
    menu_principal()




      


     
    