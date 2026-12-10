# Réservations hôtelières : annulations, saisons et clientèle

## Questions étudiées
1. Quel hôtel et quels segments de marché annulent le plus ?
2. Le délai entre la réservation et l'arrivée influence-t-il l'annulation ?
3. Comment la fréquentation et le prix moyen par nuit évoluent-ils au fil des mois ?
4. D'où viennent les clients, et leur comportement diffère-t-il selon le continent ?

## Source des données
- [Hotel booking demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand), publié sur Kaggle par Jesse Mostipak, téléchargé le 10/12/2026.
- Données d'origine : N. Antonio, A. de Almeida, L. Nunes, [Hotel booking demand datasets](https://www.sciencedirect.com/science/article/pii/S2352340918315191), *Data in Brief*, 2019.
- Licence : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- 119 390 réservations, 32 colonnes, arrivées de juillet 2015 à août 2017.
- `data/raw/continents.csv` : table de correspondance pays → continent construite pour ce projet.

## Installation
Python 3.12 ou plus récent.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Ordre d'exécution
1. `notebooks/01_exploration.ipynb`
2. `notebooks/02_nettoyage.ipynb` : produit `data/processed/reservations_propres.csv` (non versionné)
3. `notebooks/03_analyse.ipynb`

## Principaux résultats
- L'hôtel de ville annule plus que le Resort : 41,8 % contre 27,8 %.
- L'annulation augmente avec le délai de réservation : de 12 % à 71 % en ville.
- Le prix moyen du Resort monte jusqu'à environ 200 euros en août, contre environ 50 euros en hiver.
- 90 % des réservations viennent d'Europe.

![Annulation selon le délai](figures/annulation_delai.png)
![Prix moyen par mois](figures/prix_mensuel.png)
![Annulation par segment](figures/annulation_segment.png)

## Limites
- Deux hôtels au Portugal seulement.
- Pas d'identifiant : les 31 994 lignes identiques ont été conservées. Sans elles, l'annulation passe de 37 % à 27,5 %, et les agences en ligne remplacent les groupes en tête des segments.
- Le pays d'origine est incertain pour les réservations annulées (Portugal : 57 % d'annulation contre 24 % ailleurs).
- 2015 et 2017 sont incomplètes ; les résultats sont des associations, pas des causes.
