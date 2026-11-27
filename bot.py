# EULER PRO V7 FIX - Messages coupes
import urllib.request
import json
import datetime
import math
import time
import urllib.parse
TOKEN = "9191820575:AAHCkK1OS1cP6kbc8l6GZ-NoCe3ARhTKh2I"
BASE = "https://api.telegram.org/bot"9191820575:AAHCkK1OS1cP6kbc8l6GZ-NoCe3ARhTKh2I "/"
MATCHS = [
    ("Toronto Maple Leafs", "Boston Bruins", 6.39),
    ("Calgary Flames", "New Jersey Devils", 5.92),
    ("Utah Mammoth", "Nashville Predators", 6.35),
    ("Dallas Stars", "St Louis Blues", 5.60),
    ("Ottawa Senators", "Tampa Bay Lightning", 6.10),
    ("Vancouver Canucks", "Philadelphia Flyers", 5.85),
    ("Florida Panthers", "Washington Capitals", 5.87),
    ("Detroit Red Wings", "Columbus Blue Jackets", 5.95),
    ("Colorado Avalanche", "Minnesota Wild", 6.20),
    ("Los Angeles Kings", "Anaheim Ducks", 5.70),
    ("Vegas Golden Knights", "San Jose Sharks", 6.05),
    ("NY Rangers", "Chicago Blackhawks", 5.80),
    ("Winnipeg Jets", "NY Islanders", 5.90),
    ("Pittsburgh Penguins", "Buffalo Sabres", 6.15),
    ("Seattle Kraken", "Edmonton Oilers", 6.30),
]
def envoyer(chat_id, texte):
    url = BASE + "sendMessage"
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": texte}).encode()
    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req, timeout=10) as r:
        print("Message envoye !")
def calculer():
    all_games = []
    top = []
    for nom2, nom1, total in MATCHS:
        h = sum([ord(ch) for ch in nom1]) % 10
        a = sum([ord(ch) for ch in nom2]) % 10
        score1 = 50 + h - a + 5
        score2 = 50 + a - h
        prob1 = score1/(score1+score2)*100
        prob_v = max(prob1, 100-prob1)
        vainqueur = nom1 if prob1>50 else nom2
        p_over = (1/(1+math.exp(-(total-5.5)*1.4)))*100
        if p_over >= 75:
            conf = "TRES FORT"
            emoji = "🟢"
        elif p_over >= 65:
            conf = "FORT"
            emoji = "🟢"
        elif p_over >= 58:
            conf = "MOYEN"
            emoji = "🟡"
        else:
            conf = "FAIBLE"
            emoji = "🔴"
        if p_over >= 60:
            top.append((p_over, nom2 + " @ " + nom1))
        all_games.append((p_over, nom2, nom1, total, vainqueur, prob_v, conf, emoji))
    all_games.sort(reverse=True)
    top.sort(reverse=True)
    return all_games, top
def generer(chat_id):
    aujourd = datetime.datetime.now().strftime("%Y-%m-%d")
    all_games, top = calculer()
    # Message 1 : En-tete + 1ere moitie
    m1 = "EULER PRO AI\nDate: " + aujourd + "\nMatchs: 15\n--------------------\n\n"
    for p_over, nom2, nom1, total, vainqueur, prob_v, conf, emoji in all_games[:5]:
        m1 += emoji + " " + nom2 + " vs " + nom1 + "\n"
        m1 += " Total: " + str(round(total,2)) + "\n"
        m1 += " Vainqueur: " + vainqueur + " " + str(round(prob_v)) + "%\n"
        m1 += " OVER 5.5: " + str(round(p_over)) + "% Cote " + str(round(100/p_over,2)) + "\n"
        m1 += " Confiance: " + conf + "\n\n"
    envoyer(chat_id, m1)
    # Message 2 : 2eme moitie
    m2 = "Suite (2/3)\n--------------------\n\n"
    for p_over, nom2, nom1, total, vainqueur, prob_v, conf, emoji in all_games[5:10]:
        m2 += emoji + " " + nom2 + " vs " + nom1 + "\n"
        m2 += " Total: " + str(round(total,2)) + "\n"
        m2 += " Vainqueur: " + vainqueur + " " + str(round(prob_v)) + "%\n"
        m2 += " OVER 5.5: " + str(round(p_over)) + "% Cote " + str(round(100/p_over,2)) + "\n"
        m2 += " Confiance: " + conf + "\n\n"
    envoyer(chat_id, m2)
    # Message 3 : Fin + TOP 3
    m3 = "Suite (3/3)\n--------------------\n\n"
    for p_over, nom2, nom1, total, vainqueur, prob_v, conf, emoji in all_games[10:]:
        m3 += emoji + " " + nom2 + " vs " + nom1 + "\n"
        m3 += " Total: " + str(round(total,2)) + "\n"
        m3 += " Vainqueur: " + vainqueur + " " + str(round(prob_v)) + "%\n"
        m3 += " OVER 5.5: " + str(round(p_over)) + "% Cote " + str(round(100/p_over,2)) + "\n"
        m3 += " Confiance: " + conf + "\n\n"
    m3 += "--------------------\nTOP 3 EULER DU JOUR\n--------------------\n"
    medals = ["🥇","🥈","🥉"]
    for i, (p, txt) in enumerate(top[:3]):
        m3 += medals[i] + " " + txt + " " + str(round(p)) + "%\n"
    m3 += "\nConseil: Ne joue que le TOP 3.\nEULER PRO - Bonne chance"
    envoyer(chat_id, m3)
print("EULER PRO V7 FIX DEMARRE...")
offset = 0
while True:
    try:
        url = BASE + "getUpdates?offset=" + str(offset) + "&timeout=10"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode())
        for upd in data.get("result", []):
            offset = upd["update_id"] + 1
            m = upd.get("message", {})
            texte = m.get("text", "").lower()
            chat_id = m.get("chat", {}).get("id")
            if not chat_id:
                continue
            print("Recu: " + texte)
            if texte == "/start":
                envoyer(chat_id, "EULER PRO AI\n\n/matchs = predictions\n/top = top 3")
            elif texte == "/matchs":
                envoyer(chat_id, "Analyse en cours...")
                generer(chat_id)
            elif texte == "/top":
                generer(chat_id)
            else:
                envoyer(chat_id, "Tape /matchs")
        time.sleep(2)
    except Exception as e:
        print("Erreur: " + str(e))
        time.sleep(3)
