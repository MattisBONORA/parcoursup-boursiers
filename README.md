# Parcoursup : les boursiers reçoivent-ils autant de propositions ?

Petit projet en Python. Je compare les candidats boursiers et les autres sur Parcoursup, avec les données publiques du ministère (session 2025).

## Lancer le script

```
pip install -r requirements.txt
python analyse.py
```

Les données sont dans `parcoursup.csv`. Si on supprime ce fichier, le script les télécharge à nouveau. Il affiche ensuite un tableau et enregistre trois graphiques dans le dossier `images`.

## Ce que je calcule

Je garde seulement les candidats de terminale générale. Pour chaque type de formation, je calcule :

1. la part des candidatures classées par la formation
2. parmi les candidatures classées, la part qui reçoit une proposition
3. au total, la part des candidatures qui reçoit une proposition

## Résultats

Dans chaque case : boursiers / autres candidats.

| Formation | Classées | Proposition si classée | Proposition au total |
| --- | --- | --- | --- |
| Écoles d'ingénieurs | 57 % / 77 % | 78 % / 64 % | 44 % / 50 % |
| Prépas | 58 % / 63 % | 59 % / 50 % | 34 % / 31 % |
| BUT | 54 % / 66 % | 54 % / 40 % | 29 % / 27 % |
| BTS | 62 % / 71 % | 52 % / 42 % | 32 % / 29 % |
| Licences | 94 % / 94 % | 55 % / 52 % | 52 % / 49 % |
| Infirmiers | 86 % / 92 % | 52 % / 51 % | 44 % / 47 % |
| Écoles de commerce | 39 % / 44 % | 97 % / 93 % | 38 % / 41 % |

![Candidatures qui reçoivent une proposition](images/propositions.png)

![Candidatures classées par la formation](images/classement.png)

## Ce que je remarque

- En école d'ingénieurs, les boursiers reçoivent moins de propositions que les autres. En prépa, en BUT, en BTS et en licence, c'est l'inverse.
- En école d'ingénieurs, l'écart se crée au moment du classement : 57 % des candidatures de boursiers sont classées, contre 77 % pour les autres.
- Une fois classés, les boursiers reçoivent plus souvent une proposition, dans toutes les formations. C'est peut-être l'effet des quotas de boursiers.

## Limites

- Je n'ai pas les notes, donc je ne sais pas si les dossiers sont comparables.
- Une candidature n'est pas une personne : un élève qui demande dix formations compte dix fois.
- « Boursier » veut dire ici boursier au lycée.
- Le nombre de propositions a l'air de compter aussi la phase complémentaire, alors que les candidatures sont celles de la phase principale.

## À faire

- Comprendre pourquoi les boursiers sont moins souvent classés en école d'ingénieurs
- Regarder école par école
- Comparer avec les années d'avant

## Données

[Parcoursup 2025, vœux et réponses des établissements](https://data.enseignementsup-recherche.gouv.fr/explore/assets/fr-esr-parcoursup/), ministère de l'Enseignement supérieur, Licence Ouverte 2.0.
