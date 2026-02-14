import random
import json
from datetime import datetime
import os
import time

HISTORY_FILE = "history.json"
session_start = time.time()

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    except:
        print("\nFichier history.json corrompu. Réinitialisation...")
        return []

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def get_winner(player, cpu):
    if player == cpu:
        return "egalite"
    if (
        (player == "pierre" and cpu == "ciseau") or
        (player == "feuille" and cpu == "pierre") or
        (player == "ciseau" and cpu == "feuille")
    ):
        return "victoire"
    return "defaite"

def new_game():
    choices = ["pierre", "feuille", "ciseau"]
    while True:
        print("\nChoix: pierre / feuille / ciseau (ou 'menu')")
        player = input(">> ").lower()

        if player == "menu":
            return
        
        if player not in choices:
            print("Choix invalide.")
            continue
        
        cpu = random.choice(choices)
        result = get_winner(player, cpu)

        print(f"CPU a joué: {cpu}")
        print(f"Résultat: {result}")

        history = load_history()
        history.append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "player": player,
            "cpu": cpu,
            "result": result
        })
        save_history(history)

        while True:
            print("\n1. Rejouer")
            print("2. Menu principal")
            c = input(">> ")
            if c == "1":
                break
            elif c == "2":
                return
            else:
                print("Choix invalide.")

def show_history():
    history = load_history()[::-1]
    
    if not history:
        print("\nAucune partie.")
        input("Entrée pour revenir...")
        return
    
    page_size = 5
    page = 0

    while True:
        start = page * page_size
        end = start + page_size
        slice = history[start:end]

        print()
        print(f"{'DATE':<20} {'JOUEUR':<10} {'CPU':<10} {'RESULTAT':<10}")
        print("-"*55)

        for h in slice:
            print(f"{h['date']:<20} {h['player']:<10} {h['cpu']:<10} {h['result']:<10}")

        total_pages = (len(history)-1)//page_size+1
        print(f"\nPage {page+1}/{total_pages}")
        print("n = suivante | p = précédente | q = menu")

        cmd = input(">> ").lower()

        if cmd == "n" and end < len(history):
            page += 1
        elif cmd == "p" and page > 0:
            page -= 1
        elif cmd == "q":
            return

def show_stats():
    history = load_history()
    
    if not history:
        print("\nAucune statistique.")
        input("Entrée pour revenir...")
        return
    
    total = len(history)
    wins = sum(1 for h in history if h["result"] == "victoire")
    win_rate = (wins / total) * 100

    by_hand = {"pierre":0,"feuille":0,"ciseau":0}
    hand_wins = {"pierre":0,"feuille":0,"ciseau":0}

    for h in history:
        by_hand[h["player"]] += 1
        if h["result"] == "victoire":
            hand_wins[h["player"]] += 1

    best_hand = None
    best_rate = 0

    for hand in by_hand:
        if by_hand[hand] == 0:
            continue
        rate = hand_wins[hand] / by_hand[hand]
        if rate > best_rate:
            best_rate = rate
            best_hand = hand

    if best_hand is None:
        best_hand = "Aucune"

    session_time = int(time.time() - session_start)

    print("\n--- STATISTIQUES ---")
    print(f"Parties jouées: {total}")
    print(f"Taux de victoire: {win_rate:.2f}%")
    print(f"Main la plus gagnante: {best_hand}")
    print(f"Temps joué cette session: {session_time} sec")

    print("\nTaux par main:")
    for hand in by_hand:
        if by_hand[hand] == 0:
            rate = 0
        else:
            rate = (hand_wins[hand]/by_hand[hand])*100
        print(f"{hand}: {rate:.2f}%")

    input("\nEntrée pour revenir...")

def main_menu():
    while True:
        print("\n=== SHIFUMI ===")
        print("1. Nouvelle partie")
        print("2. Historique")
        print("3. Statistiques")
        print("4. Quitter")

        choice = input(">> ")

        if choice == "1":
            new_game()
        elif choice == "2":
            show_history()
        elif choice == "3":
            show_stats()
        elif choice == "4":
            break
        else:
            print("Choix invalide.")

main_menu()
