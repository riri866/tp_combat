import random
from time import sleep
from constante import COLLECTION_DIEUX, COLLECTION_TITAN, COLLECTION_SCORES, TEAM_SIZE, TOP_SCORES_COUNT
from interface import (
    afficher_evenements,
    afficher_score,
    afficher_scores,
    create_perso_message,
    create_persos_message,
    get_valid_choice,
    replay,
)
from utils import copy_entity, copy_team, error_message_choice

class Joueur:
	def __init__(self, name):
		self.name = name
		self.waves = 0
		self.actual_wave = 0

	def to_db_score(self):
		return {"pseudo": self.name, "waves": self.waves}

def creer_joueur(db):
	nom_joueur = recuperer_nom_valide(db)

	return Joueur(nom_joueur)


def recuperer_nom_valide(db):
	while True:
		nom = input("Entrez le nom du joueur: ")
		nom = nom.strip()
		if est_nom_valide(nom, db):
			return nom
		print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def est_nom_valide(nom, db):
	if len(nom) < 3 or len(nom) > 20:
		return False
	if not est_nom_unique(nom, db):
		return False
	return True


def est_nom_unique(nom, db):
	if db["scores"].find_one({"pseudo": nom}):
		return False
	return True

def creer_equipe(db):
	persos_db = recuperer_persos_db(db)
	equipe = []
	while not est_equipe_complete(equipe):
		persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
		choix = get_perso_choice(persos_dispo)
		equipe.append(persos_dispo[choix - 1])
	return equipe

def creer_liste_persos_dispo(persos_db, equipe):
	persos_dispo = persos_db.copy()
	for perso in equipe:
		if perso in persos_dispo:
			persos_dispo.remove(perso)
	return persos_dispo

def est_equipe_complete(equipe):
	return len(equipe) >= TEAM_SIZE

def recuperer_persos_db(db):
	return list(db["DIEUX_GREC"].find())


def get_perso_choice(persos):
	message = create_persos_message(persos)
	persos_choice = [create_perso_message(perso) for perso in persos]
	choice = get_valid_choice(message, persos_choice, error_message_choice)
	return choice

def recuperer_monstres_db(db):
	return list(db["TITAN"].find())

def est_entite_en_vie(entite):
	return entite["pv"] > 0


def est_equipe_en_vie(equipe):
	for membre in equipe:
		if est_entite_en_vie(membre):
			return True
	return False


def selectionner_monstre_aleatoire(monstres):
	return random.choice(monstres)

# choisir deux TITAN aleatoir a partir de la 10 ème vague
#	selctionner_deux_TITAN_aléatoire
#		random*2

def recuperer_membres_en_vie(equipe):
	membres_en_vie = []
	for membre in equipe:
		if est_entite_en_vie(membre):
			membres_en_vie.append(membre)
	return membres_en_vie

def equipe_attaque_monstre(membres_en_vie, monstre):
	evenements = []
	for membre in membres_en_vie:
		if est_entite_en_vie(monstre):
			evenements.append({"message": infliger_degats(membre, monstre),
			                  "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
	return evenements

# choisir qu'elle TITAN les dieux vont ciblée
#	choisir_cible
#		si choix_cible valide
#			return true
#		sinon
# 			return false

# choix_cible
#	recuperer liste
#	regarder team_TITAN
#	si dans team_TITAN
#		TITAN hp <= 0
#		return false
#	sinon
#		DIEUX attaque TITAN

def choose_target_in_team(equipe):
	return random.choice(equipe)

def infliger_degats(atk, defn):
	degats = max(atk["attaque"] - defn["defense"], 1)
	defn["pv"] = max(defn["pv"] - degats, 0)
	return f"{atk['nom']} inflige {degats} degats a {defn['nom']}"


def monstre_attaque_equipe(monstre, equipe):
	evenements = []
	if not est_entite_en_vie(monstre):
		return []
	membres_en_vie = recuperer_membres_en_vie(equipe)
	target = choose_target_in_team(membres_en_vie)
	evenements.append({"message": infliger_degats(monstre, target),
	                  "monster": copy_entity(monstre), "team": copy_team(equipe)})
	return evenements


def lancer_vague(joueur, equipe, monstre):
	while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
		evenements = []
		membres_en_vie = recuperer_membres_en_vie(equipe)
		evenements += equipe_attaque_monstre(membres_en_vie, monstre)
		evenements += monstre_attaque_equipe(monstre, equipe)
		afficher_evenements(joueur, evenements)
	return est_equipe_en_vie(equipe)


def lancer_combat_a_mort(db, joueur, equipe):
	monstres = recuperer_monstres_db(db)
	joueur.actual_wave = 1
	while est_equipe_en_vie(equipe):
		monstre = selectionner_monstre_aleatoire(monstres)
		victoire = lancer_vague(joueur, equipe, monstre)
		if victoire:
			joueur.actual_wave += 1
	return joueur.actual_wave

# sauvergarde_partie (3 max)
#	si victoire
#		afficher_choix (interface)

# charger_sauvegarde
#	si joueur choisie charger_sauvgarde
#		afficher les sauvergarde enregistrer
#		prendre une partie qui est dans COLLECTION_SAVE
#	sinon revenir au menu

# gestion_drop
#	si vitoire
#		calculer_drop
#		generer_objet
#		demander a utilisateur sur qu'elle dieux il vaut equipée l'item
#		recuperer_perso_equipable (pas d'items de ce type equipé)
#		si recuperer_perso_equipable valide
#			equiper_item
#		sinon
#			afficher message "un item de ce type est deja equipée"
	
#	calculer_drop
#		chance_drop
#		rareté_item

#	chance_drop
#		augmente la chance de drop à chaque vague gagnée
#
#	rareté_item
#		augmente la rareté des drop d'item à chaque vague gagnée


#	generer_objet
#		choix aleatoire dans BDD items
#		choix aleatoire dans BDD raretes	

#	recuperer_perso_equipable
#		pour chaque perso de l'équipe
#			si peut_equiper
#				return true
#			sinon
#				return false
	
#	equiper_item
#		est_en_vie
#		peut_equiper

#	est_en_vie
#		si hp de est_equipe_en_vie > 0
#			return true
#		sinon
#			return false

#	peut_equiper
#		si inventaire peros vide
#			return true
#		sinon
#			return false

#	difficulté_vague
#		si nombre de vague >= 10
#			augmenter_stats_TITAN
#		sinon garder stats de la BDD
		
#	augmenter_stats_TITAN
#	    augmenter_attaque_10%
# 		augmenter_defense_10%

#	augmenter_attaque_10%
# 		prendre la liste des TITAN et multiplier par 1.1 stat attaque et defense

#	augmenter_defense_10%
# 		prendre la liste des TITAN et multiplier par 1.1 stat attaque et defense

def enregistrer_score(db, score):
	db.scores.insert_one(score)

def lancer_jeu(db):
	joueur = creer_joueur(db)

	while True:
		equipe = creer_equipe(db)
		waves = lancer_combat_a_mort(db, joueur, equipe)
		joueur.waves = waves
		afficher_score(joueur)
		afficher_leaderboard_joueur(db, joueur.to_db_score())
		if not replay():
			break
	enregistrer_score(db, joueur.to_db_score())

def get_sorted_scores(list_scores):
	scores = sorted(list_scores, key=lambda x: x["waves"], reverse=True)
	return scores

def get_top_scores(list_scores):
	scores = get_sorted_scores(list_scores)
	return scores[:TOP_SCORES_COUNT]

def get_score_db(db):
	return list(db.scores.find())

def afficher_leaderboard(db):
	scores_db = get_score_db(db)
	scores = get_top_scores(scores_db)
	afficher_scores(scores)

def afficher_scores(scores):
	for score in scores:
		print(f"{score['pseudo']} : {score['waves']}")
	sleep(5)

def afficher_leaderboard_joueur(db, player):
	scores_db = get_score_db(db)
	scores_db.append(player)
	scores = get_top_scores(scores_db)
	afficher_scores(scores)
