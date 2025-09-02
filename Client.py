import Compte
class client:
    def __init__(self, nom, prenom, sex, adresse, contact):
        self.nom = nom
        self.prenom = prenom
        self.sex = sex
        self.adresse = adresse
        self.contact = contact
        self.compte = {}

    def Ajouter_compte(self, compte):
        if compte.numero in self.compte:
            return "Compte existant"
        else:
            self.compte = compte
            return "Compte Creer"
