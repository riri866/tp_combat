import os
import copy

def copy_entity(entite):
	import copy
	return copy.deepcopy(entite)

def copy_team(equipe):
	return [copy_entity(membre) for membre in equipe]

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def error_message_choice():
	print("Choix invalide, veuillez choisir une option valide")

def is_valid(choice, options):
	if not choice.isdigit():
		return False
	choice = int(choice)
	if choice < 1 or choice > len(options):
		return False
	return True


