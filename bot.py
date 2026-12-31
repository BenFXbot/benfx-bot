import os
import random
import asyncio
import threading
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 123456

app = Flask(__name__)

@app.route("/")
def home():
    return "BENFX BOT RUNNING"

PAIRS = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD", "EUR/GBP", "EUR/JPY", "GBP/JPY", "USD/CHF", "NZD/USD"]

def get_signal(pair):
    try:
        prev = random.randint(1, 100)
        close = random.randint(1, 100)
        return "CALL" if close > prev else "PUT"
    except:
        return random.choice(["CALL", "PUT"])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton(p, callback_data=p)] for p in PAIRS]
    await update.message.reply_text(
        "Byenvini sou BENFX SIGNAL 🇭🇹\nChwazi yon pè:",
        reply_markup=InlineKeyboardMarkup(kb)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    pair = q.data
    sig = get_signal(pair)
    cap = f"BENFX SIGNAL\n\nPe: {pair}\nSignal: {sig}\n\nBonn chans!"
    try:
        with open("IMG-20261230-WA0075.webp", 'rb') as f:
            await q.message.reply_photo(photo=f, caption=cap)
    except:
        await q.message.reply_text(cap)

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    app_tg = ApplicationBuilder().token(TOKEN).build()
    app_tg.add_handler(CommandHandler("start", start))
    app_tg.add_handler(CallbackQueryHandler(button))
    asyncio.set_event_loop(asyncio.new_event_loop())
    app_tg.run_polling()
