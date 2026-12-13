class Equipement:
    garantie_jours = 730

    def __init__(self, identifiant, type_eq, date_achat, etat="neuf"):
        self.identifiant = identifiant
        self.type_eq = type_eq
        self.date_achat = date_achat
        self.etat = etat

    def __str__(self):
        return f"{self.identifiant} | {self.type_eq} | {self.etat}"

    def __repr__(self):
        return (
            f"Equipement({self.identifiant!r}, {self.type_eq!r}, "
            f"{self.etat!r}, achat={self.date_achat.isoformat()})"
        )
        
    
    def changer_etat(self, nouvel_etat):
        self.etat = nouvel_etat

    def est_en_panne(self):
        return self.etat == "en panne"

    def anciennete(self, aujourdhui):
        return (aujourdhui - self.date_achat).days

    def garantie_expiree(self, aujourdhui):
        return self.anciennete(aujourdhui) > self.garantie_jours