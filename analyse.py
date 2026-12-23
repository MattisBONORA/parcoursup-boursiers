# Parcoursup 2025 : les boursiers reçoivent-ils autant de propositions que les autres ?
# Mattis Bonora

import csv
import os
import urllib.request
import matplotlib.pyplot as plt

# se placer dans le dossier du script, sinon VS Code range les fichiers ailleurs
os.chdir(os.path.dirname(os.path.abspath(__file__)))

FICHIER = "parcoursup.csv"
COLONNES = "fili,nb_voe_pp_bg,nb_voe_pp_bg_brs,nb_cla_pp_bg,nb_cla_pp_bg_brs,prop_tot_bg,prop_tot_bg_brs"
URL = "https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-parcoursup/exports/csv?delimiter=%3B&select=" + COLONNES

# nom dans le fichier : nom affiché
FORMATIONS = {
    "Ecole de Commerce": "Écoles de commerce",
    "IFSI": "Infirmiers",
    "Licence": "Licences",
    "BTS": "BTS",
    "BUT": "BUT",
    "CPGE": "Prépas",
    "Ecole d'Ingénieur": "Écoles d'ingénieurs",
}


def nombre(texte):
    # il y a des cases vides dans le fichier
    if texte == "":
        return 0
    return float(texte)


def pourcent(a, b):
    return 100 * a / b


def graphique(titre, valeurs_boursiers, valeurs_autres, nom_image):
    noms = list(FORMATIONS.values())
    positions = range(len(noms))
    plt.figure(figsize=(8, 5))
    plt.barh([p + 0.2 for p in positions], valeurs_boursiers, height=0.4, label="Boursiers")
    plt.barh([p - 0.2 for p in positions], valeurs_autres, height=0.4, label="Autres candidats")
    plt.yticks(positions, noms)
    plt.xlabel("% des candidatures")
    plt.title(titre)
    plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
    plt.savefig("images/" + nom_image, bbox_inches="tight")
    plt.close()


# 1. récupérer les données
if not os.path.exists(FICHIER):
    print("Téléchargement des données...")
    urllib.request.urlretrieve(URL, FICHIER)

# 2. additionner toutes les formations du même type
# pour chaque type : [candidatures, classées, propositions]
tous = {}
boursiers = {}
for f in FORMATIONS:
    tous[f] = [0, 0, 0]
    boursiers[f] = [0, 0, 0]

with open(FICHIER, encoding="utf-8-sig") as csvfile:
    for ligne in csv.DictReader(csvfile, delimiter=";"):
        f = ligne["fili"]
        if f not in FORMATIONS:
            continue
        tous[f][0] += nombre(ligne["nb_voe_pp_bg"])
        tous[f][1] += nombre(ligne["nb_cla_pp_bg"])
        tous[f][2] += nombre(ligne["prop_tot_bg"])
        boursiers[f][0] += nombre(ligne["nb_voe_pp_bg_brs"])
        boursiers[f][1] += nombre(ligne["nb_cla_pp_bg_brs"])
        boursiers[f][2] += nombre(ligne["prop_tot_bg_brs"])

# 3. calculer les pourcentages
classees_b, classees_a = [], []
si_classee_b, si_classee_a = [], []
total_b, total_a = [], []

print("Formation             classées   si classée    au total")
print("                      (boursiers / autres, en %)")
for f in FORMATIONS:
    b = boursiers[f]
    # les autres candidats = tous - boursiers
    a = [tous[f][0] - b[0], tous[f][1] - b[1], tous[f][2] - b[2]]

    classees_b.append(pourcent(b[1], b[0]))
    classees_a.append(pourcent(a[1], a[0]))
    si_classee_b.append(pourcent(b[2], b[1]))
    si_classee_a.append(pourcent(a[2], a[1]))
    total_b.append(pourcent(b[2], b[0]))
    total_a.append(pourcent(a[2], a[0]))

    print("%-20s %4.0f / %-4.0f %4.0f / %-4.0f %4.0f / %.0f" % (
        FORMATIONS[f], classees_b[-1], classees_a[-1],
        si_classee_b[-1], si_classee_a[-1], total_b[-1], total_a[-1]))

# 4. faire les graphiques
os.makedirs("images", exist_ok=True)
graphique("Candidatures classées par la formation", classees_b, classees_a, "classement.png")
graphique("Propositions parmi les candidatures classées", si_classee_b, si_classee_a, "propositions_si_classee.png")
graphique("Candidatures qui reçoivent une proposition", total_b, total_a, "propositions.png")
print("Les graphiques sont dans le dossier images")
