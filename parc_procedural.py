def creer_equipement(identifiant, type_eq, etat="neuf"):
    return {"id": identifiant, "type": type_eq, "etat": etat}


def ajouter_equipement(parc, equipement):
    parc.append(equipement)


def afficher_equipement(equipement):
    print(f"{equipement['id']} | {equipement['type']} | {equipement['etat']}")


def afficher_parc(parc):
    for equipement in parc:
        afficher_equipement(equipement)


def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement["id"] == identifiant:
            return equipement
    return None


def changer_etat(parc, identifiant, nouvel_etat):
    equipement = chercher_equipement(parc, identifiant)
    if equipement is None:
        print(f"Équipement {identifiant} introuvable")
    else:
        equipement["etat"] = nouvel_etat


def compter_par_etat(parc):
    compteurs = {}
    for equipement in parc:
        etat = equipement["etat"]
        compteurs[etat] = compteurs.get(etat, 0) + 1
    return compteurs


def main():
    parc = []
    ajouter_equipement(parc, creer_equipement("E01", "Ordinateur"))
    ajouter_equipement(parc, creer_equipement("E02", "Ordinateur", "en service"))
    ajouter_equipement(parc, creer_equipement("E03", "Imprimante", "en service"))
    ajouter_equipement(parc, creer_equipement("E04", "Serveur"))

    afficher_parc(parc)
    changer_etat(parc, "E01", "en panne")
    changer_etat(parc, "E99", "en panne")
    print(compter_par_etat(parc))

    print("--- Test 1 : état absurde ---")
    ajouter_equipement(parc, creer_equipement("E05", "Ordinateur", "xyz"))
    print(compter_par_etat(parc))

    print("--- Test 2 : faute de frappe ---")
    equipement = chercher_equipement(parc, "E02")
    equipement["etta"] = "en panne"
    print(equipement)

    print("--- Test 3 : doublon ---")
    ajouter_equipement(parc, creer_equipement("E01", "Imprimante"))
    afficher_parc(parc)
    print(chercher_equipement(parc, "E01"))

    print("--- Test 4 : RAM ---")
    pc = chercher_equipement(parc, "E02")
    pc["ram_go"] = 16
    afficher_equipement(pc)


if __name__ == "__main__":
    main()