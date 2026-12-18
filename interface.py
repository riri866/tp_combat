from time import sleep
from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel
from constante import MENU, TEAM_SIZE
from utils import clear_console, error_message_choice

def afficher_score(joueur):
	print(f"Score de {joueur.name}: {joueur.waves}")

def afficher_equipe(equipe):
	for i in range(TEAM_SIZE):
		if i < len(equipe):
			print(f"{i + 1}. {create_perso_message(equipe[i])}")
		else:
			print(f"{i + 1}. [Vide]")

def create_perso_message(perso):
	return f"{perso['nom']} - ATK : {perso['attaque']} - HP : {perso['pv']} - DEF : {perso['defense']}"

def create_persos_message(persos):
	message = "Choisissez un perso parmi les suivants:"
	return message

def creer_titre_tour(player):
	Title = f"Tour de {player.name} - Vague {player.actual_wave}"
	en_tete = Panel(
		Align.center(Title, style=f"bold blue"),
		border_style="blue"
	)
	return en_tete

def creer_text_equipe(equipe):
	return "\n".join([f"{membre['nom']} - HP: {membre['pv']}" for membre in equipe])

def creer_team_panel(equipe):
	text_equipe = creer_text_equipe(equipe)
	col_team = Panel(text_equipe, title="🟢 Equipe",
	                 border_style="green", expand=True)
	return col_team

def creer_monstre_panel(monstre):
	text_monstre = creer_text_monstre(monstre)
	col_monstre = Panel(text_monstre, title="🔴 Monstre",
	                    border_style="red", expand=True)
	return col_monstre

console = Console()

def creer_infos_panel(evenement):
	message = evenement["message"]
	panel = Panel(message, title="Infos", border_style="yellow", expand=True)
	return panel

def afficher_evenements(player, evenements):
	titre_tour = creer_titre_tour(player)
	for evenement in evenements:
		clear_console()

		team = creer_team_panel(evenement["team"])
		monster = creer_monstre_panel(evenement["monster"])
		infos = creer_infos_panel(evenement)
		console.print(titre_tour)
		console.print(Columns([team, infos, monster]))

		sleep(0.5)

def replay():
	choice = get_valid_choice("Voulez-vous rejouer ?\n1. Oui\n2. Non\nEntrez votre choix: ",
                           ["1. Oui", "2. Non"], error_message_choice)
	return choice == 1

def create_menu_message():
	message = "Entrez votre choix: "
	return message

def get_valid_choice(message, options, error_message):
	clear_console()
	from InquirerPy import inquirer
	choice = inquirer.select(
		message=message,
		choices=options,
		max_height=15,
	).execute()
	return options.index(choice) + 1

def get_menu_choice():
	message = create_menu_message()
	choice = get_valid_choice(message, MENU, error_message_choice)
	return choice

def afficher_scores(scores):
	for score in scores:
		print(f"{score['pseudo']} : {score['waves']}")
	sleep(5)


def creer_text_monstre(monstre):
	return f"{monstre['nom']} - HP: {monstre['pv']}"


#	
#	afficher_choix
#		1. sauvegarder partie
#		2. continuer
#		3. quitter
#		si choix 1
#			sauvegarder_partie
#		si sinon choix 2
#			continuer
#		si sinon choix 3
#			quitter