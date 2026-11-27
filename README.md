import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from flask import Flask
import threading

TOKEN = os.environ.get("9191820575:AAHCkK1OS1cP6kbc8l6GZ-NoCe3ARhTKh2I")

app_flask = Flask(__name__)

@app_flask.route("/")
def home():
    return "EULER PRO AI - Bot en ligne !"

# --- COMMANDES ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ EULER PRO AI\n\n"
        "Bienvenue !\n\n"
        "Commandes :\n"
        "/matchs - Voir les predictions du jour\n"
        "/top - Voir le TOP 3\n"
        "/start - Revoir ce message"
    )

async def matchs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 MATCHS DU JOUR :\n\n"
        "1️⃣ Match 1 : Victoire Domicile (1)\n"
        "Confiance : 72%\n\n"
        "2️⃣ Match 2 : Over 1.5 buts\n"
        "Confiance : 68%\n\n"
        "3️⃣ Match 3 : Les 2 equipes marquent (BTTS)\n"
        "Confiance : 65%"
    )

async def top(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 TOP 3 DU JOUR :\n\n"
        "1. Victoire Domicile - Cote 1.65\n"
        "2. Over 2.5 buts - Cote 1.90\n"
        "3. Double Chance 1X - Cote 1.35\n\n"
        "Bonne chance ! 🍀"
    )

# --- LANCEMENT ---

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("matchs", matchs))
    app.add_handler(CommandHandler("top", top))
    print("Bot demarre...")
    app.run_polling()
