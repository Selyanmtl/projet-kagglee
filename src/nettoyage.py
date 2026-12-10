"""Chargement et nettoyage des réservations, partagés par les notebooks."""
import pandas as pd

CATEGORIES = [
    "hotel", "meal", "market_segment", "distribution_channel",
    "reserved_room_type", "assigned_room_type", "deposit_type",
    "customer_type", "reservation_status",
]


def charger_brut(chemin):
    """Lit le fichier d'origine en typant les colonnes dès la lecture."""
    return pd.read_csv(
        chemin,
        dtype={colonne: "category" for colonne in CATEGORIES},
        parse_dates=["reservation_status_date"],
    )


def ajouter_date_arrivee(df):
    """Remplace l'année, le mois (en anglais) et le jour par une vraie date."""
    texte = (
        df["arrival_date_year"].astype(str) + "-"
        + df["arrival_date_month"].astype(str) + "-"
        + df["arrival_date_day_of_month"].astype(str)
    )
    df = df.assign(date_arrivee=pd.to_datetime(texte, format="%Y-%B-%d"))
    return df.drop(columns=[
        "arrival_date_year", "arrival_date_month",
        "arrival_date_day_of_month", "arrival_date_week_number",
    ])


def traiter_manquants(df):
    """Impute ou signale les valeurs manquantes."""
    df = df.assign(
        children=df["children"].fillna(0).astype(int),
        country=df["country"].fillna("Inconnu"),
        passe_par_agence=df["agent"].notna(),
        passe_par_entreprise=df["company"].notna(),
    )
    return df.drop(columns=["agent", "company"])


def harmoniser_codes(df):
    """Corrige les codes pays non standard et les libellés « Undefined »."""
    df = df.assign(country=df["country"].replace({"CN": "CHN", "TMP": "TLS"}))
    for colonne, remplacement in {
        "meal": "SC",
        "market_segment": "Inconnu",
        "distribution_channel": "Inconnu",
    }.items():
        valeurs = df[colonne].astype(str).replace("Undefined", remplacement)
        df[colonne] = valeurs.astype("category")
    return df


def masque_sans_client(df):
    return df[["adults", "children", "babies"]].sum(axis=1) == 0


def masque_prix_errone(df):
    """Prix négatif, ou saisie à 5400 (dix fois le deuxième prix le plus élevé)."""
    return (df["adr"] < 0) | (df["adr"] > 1000)
