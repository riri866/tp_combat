import os
import pymongo

DIEUX_GREC = [
    {"nom": "Zeus", "pv": 130, "attaque": 36, "defense": 12},
    {"nom": "Héra", "pv": 125, "attaque": 24, "defense": 14},
    {"nom": "Poséidon", "pv": 140, "attaque": 32, "defense": 14},
    {"nom": "Déméter", "pv": 135, "attaque": 25, "defense": 13},
    {"nom": "Athéna", "pv": 120, "attaque": 34, "defense": 15},
    {"nom": "Apollon", "pv": 115, "attaque": 35, "defense": 10},
    {"nom": "Artémis", "pv": 110, "attaque": 33, "defense": 9},
    {"nom": "Antoine", "pv": 135, "attaque": 38, "defense": 12},
    {"nom": "Aphrodite", "pv": 110, "attaque": 26, "defense": 11},
    {"nom": "Héphaïstos", "pv": 150, "attaque": 28, "defense": 18},
    {"nom": "Hermès", "pv": 105, "attaque": 31, "defense": 8},
    {"nom": "Dionysos", "pv": 120, "attaque": 29, "defense": 11},
]

TITAN = [
    {"nom": "Cronos", "pv": 260, "attaque": 36, "defense": 16},
    {"nom": "Rhéa", "pv": 230, "attaque": 26, "defense": 14},
    {"nom": "Océan", "pv": 240, "attaque": 28, "defense": 15},
    {"nom": "Hypérion", "pv": 210, "attaque": 34, "defense": 12},
    {"nom": "Crios", "pv": 225, "attaque": 30, "defense": 13},
    {"nom": "Japet", "pv": 215, "attaque": 33, "defense": 12},
    {"nom": "Thémis", "pv": 200, "attaque": 29, "defense": 13},
    {"nom": "Phoebé", "pv": 205, "attaque": 32, "defense": 11},
    {"nom": "Théia", "pv": 250, "attaque": 27, "defense": 14},
    {"nom": "Mnémosyne", "pv": 195, "attaque": 31, "defense": 11},
]
client = pymongo.MongoClient(os.getenv("MONGO_URL") or "mongodb://localhost:27017")
db = client["tp_combat"]

for d in DIEUX_GREC:
	db["DIEUX_GREC"].update_one({"nom": d["nom"]}, {"$set": {"defense": d["defense"]}})

for t in TITAN:
	db["TITAN"].update_one({"nom": t["nom"]}, {"$set": {"defense": t["defense"]}})

print("Défenses mises à jour dans tp_combat.")