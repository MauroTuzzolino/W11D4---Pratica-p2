# =========================================================
# IMPORT
# =========================================================

import pandas as pd

# =========================================================
# ESERCIZIO 1 - dimproduct
# =========================================================

print("\n===== ESERCIZIO 1 - DIMPRODUCT =====")

dimproduct = pd.read_csv("AdventureWorks/dimproduct.csv")

# Arrotondamento a 2 cifre decimali
dimproduct["DealerPrice_2_decimali"] = dimproduct["DealerPrice"].round(2)

# Arrotondamento all'intero più vicino
dimproduct["DealerPrice_intero"] = dimproduct["DealerPrice"].round()

# Valori compresi tra 0 e 1000
dimproduct["DealerPrice_clip"] = dimproduct["DealerPrice"].clip(0, 1000)

print(dimproduct[[
    "DealerPrice",
    "DealerPrice_2_decimali",
    "DealerPrice_intero",
    "DealerPrice_clip"
]].head())


# =========================================================
# ESERCIZIO 2 - CUMSUM E GROUPBY
# =========================================================

print("\n===== ESERCIZIO 2 - CUMSUM =====")

years = 5

guadagni = pd.DataFrame({
    "Mese": list("GFMAMGLASOND" * years),
    "Anno": [anno for anno in range(years) for mese in range(12)],
    "Valore": [
        1000, 1200, 1500, 1800, 2000, 2300,
        2500, 2700, 3000, 3200, 3500, 4000
    ] * years
})

# Somma cumulativa totale
guadagni["Cumulativa_totale"] = guadagni["Valore"].cumsum()

# Somma cumulativa per anno
guadagni["Cumulativa_per_anno"] = (
    guadagni.groupby("Anno")["Valore"].cumsum()
)

print(guadagni.head(15))


# =========================================================
# ESERCIZIO 3 - DIMCUSTOMER 1/2
# =========================================================

print("\n===== ESERCIZIO 3 - DIMCUSTOMER 1/2 =====")

dimcustomer = pd.read_csv("AdventureWorks/dimcustomer.csv")

# Nomi minuscoli
dimcustomer["FirstName_lower"] = (
    dimcustomer["FirstName"].str.lower()
)

# Cognomi maiuscoli
dimcustomer["LastName_upper"] = (
    dimcustomer["LastName"].str.upper()
)

# Username e dominio email
dimcustomer[["Username", "Dominio"]] = (
    dimcustomer["EmailAddress"].str.split("@", expand=True)
)

# Parti del telefono
dimcustomer["Phone_split"] = (
    dimcustomer["Phone"].str.split(" ")
)

# Email che contengono "21"
email_21 = dimcustomer[
    dimcustomer["EmailAddress"].str.contains("21", na=False)
]

print(email_21["EmailAddress"].head())


# =========================================================
# ESERCIZIO 4 - DIMCUSTOMER 2/2
# =========================================================

print("\n===== ESERCIZIO 4 - DIMCUSTOMER 2/2 =====")

# Email con 20 oppure 10
email_20_10 = dimcustomer[
    dimcustomer["EmailAddress"].str.contains("20|10", na=False)
]

print(email_20_10["EmailAddress"].head())

# Lunghezza email
dimcustomer["Lunghezza_email"] = (
    dimcustomer["EmailAddress"].str.len()
)

# 5 più lunghe
piu_lunghe = dimcustomer.nlargest(5, "Lunghezza_email")

# 5 più corte
piu_corte = dimcustomer.nsmallest(5, "Lunghezza_email")

print("\n5 email più lunghe:")
print(piu_lunghe[["EmailAddress", "Lunghezza_email"]])

print("\n5 email più corte:")
print(piu_corte[["EmailAddress", "Lunghezza_email"]])

# Cambio dominio
dimcustomer["Nuova_email"] = (
    dimcustomer["EmailAddress"]
    .str.replace("adventure-works.com", "aw-db.com", regex=False)
)

# Indirizzi contenenti Street
street = dimcustomer[
    dimcustomer["AddressLine1"].str.contains("Street", na=False)
]

print(street["AddressLine1"].head())


# =========================================================
# ESERCIZIO 5 - FACEBOOK 1/2
# =========================================================

print("\n===== ESERCIZIO 5 - FACEBOOK 1/2 =====")

facebook = pd.read_csv("beginner_datasets/facebook.csv")

# Conversione timestamp
facebook["status_published"] = pd.to_datetime(
    facebook["status_published"]
)

# Informazioni data
facebook["anno"] = facebook["status_published"].dt.year
facebook["mese"] = facebook["status_published"].dt.month
facebook["giorno"] = facebook["status_published"].dt.day
facebook["giorno_settimana"] = (
    facebook["status_published"].dt.dayofweek
)
facebook["giorno_anno"] = (
    facebook["status_published"].dt.dayofyear
)

print(facebook.head())


# =========================================================
# ESERCIZIO 6 - FACEBOOK 2/2
# =========================================================

print("\n===== ESERCIZIO 6 - FACEBOOK 2/2 =====")

# Post del 2012
post_2012 = facebook[
    facebook["status_published"].dt.year == 2012
]

print(post_2012.head())

# Post maggio 2018
maggio_2018 = facebook[
    (facebook["status_published"].dt.year == 2018) &
    (facebook["status_published"].dt.month == 5)
]

print(maggio_2018.head())

# Weekend e settimana
weekend = facebook[
    facebook["status_published"].dt.dayofweek >= 5
]

settimana = facebook[
    facebook["status_published"].dt.dayofweek < 5
]

print("\nPost weekend:", len(weekend))
print("Post settimana:", len(settimana))

# Primo e ultimo post per anno
primo_post = (
    facebook.groupby(
        facebook["status_published"].dt.year
    )["status_published"].min()
)

ultimo_post = (
    facebook.groupby(
        facebook["status_published"].dt.year
    )["status_published"].max()
)

print("\nPrimo post per anno:")
print(primo_post)

print("\nUltimo post per anno:")
print(ultimo_post)

# Tipi di post
print("\nTipi di post:")
print(facebook["status_type"].unique())

print("\nNumero per tipo:")
print(facebook["status_type"].value_counts())


# =========================================================
# ESERCIZIO 7 - POKEMON
# =========================================================

print("\n===== ESERCIZIO 7 - POKEMON =====")

pokemon = pd.read_csv("beginner_datasets/pokemon.csv")

# Valori nulli
print(pokemon.isnull().sum())

# Controllo presenza nulli
print("\nCi sono valori nulli?")
print(pokemon.isnull().values.any())

# Eliminazione righe con nulli
pokemon_clean = pokemon.dropna()

print("\nDataset pulito:")
print(pokemon_clean.head())


# =========================================================
# ESERCIZIO 8 - AUTOMOBILE
# =========================================================

print("\n===== ESERCIZIO 8 - AUTOMOBILE =====")

automobile = pd.read_csv("beginner_datasets/automobile.csv")

# Nulli
print(automobile.isnull().sum())

# Righe con nulli in num-of-doors
null_doors = automobile[
    automobile["num-of-doors"].isnull()
]

print("\nRighe con valore nullo:")
print(null_doors)

# Sostituzione con la moda
moda = automobile["num-of-doors"].mode()[0]

automobile["num-of-doors"] = (
    automobile["num-of-doors"].fillna(moda)
)

print("\nNulli dopo sostituzione:")
print(automobile["num-of-doors"].isnull().sum())


# =========================================================
# ESERCIZIO 9 - TEMPERATURE
# =========================================================

print("\n===== ESERCIZIO 9 - TEMPERATURE =====")

temp = pd.DataFrame({
    "Giorno": [0, 1, 2, 3, 4, 5, 6,
               7, 8, 9, 10, 11, 12],
    "Temperature": [
        18, 19, 18, None, 21, 20, 20,
        None, 21, 23, None, 23, 24
    ]
})

print("\nDataset originale:")
print(temp)

# Interpolazione
temp["Temperature_interpolate"] = (
    temp["Temperature"].interpolate()
)

print("\nDataset con interpolazione:")
print(temp)

print("""
Strategia consigliata:
Usare l'interpolazione perché la temperatura
segue un andamento continuo nel tempo.
""")


# =========================================================
# ESERCIZIO 10 - DATASET CON VALORI NULLI
# =========================================================

print("\n===== ESERCIZIO 10 - DATASET CON NULLI =====")

# Lista manuale dei file csv
files = [
    "beginner_datasets/facebook.csv",
    "beginner_datasets/pokemon.csv",
    "beginner_datasets/automobile.csv"
]

file_con_nulli = []

for file in files:

    df = pd.read_csv(file)

    numero_nulli = df.isnull().sum().sum()

    if numero_nulli > 0:

        file_con_nulli.append(file)

        print(file, "contiene", numero_nulli, "valori nulli")

print("\nFile con valori nulli:")
print(file_con_nulli)