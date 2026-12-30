import os, random, yfinance as yf
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
TOKEN = os.environ.get("BOT_TOKEN")
app = Flask(__name__)
@app.route('/')
def home():
    return "BenFX Bot OK"
PAIRS = ["EUR/USD","GBP/USD","USD/JPY","AUD/USD","USD/CAD","EUR/GBP","EUR/JPY","GBP/JPY","AUD/JPY","USD/CHF","EUR/AUD","GBP/AUD","XAU/USD","BTC/USD"]
def get_signal(pair):
    try:
        symbol = pair.replace("/","") + "=X" if "USD" in pair and "XAU" not in pair and "BTC" not in pair else ("GC=F" if "XAU" in pair else "BTC-USD")
        df = yf.download(symbol, period="1d", interval="5m", progress=False)
        if len(df) < 5:
            return random.choice(["CALL","PUT"])
        close = df['Close'].iloc[-1].item()
        prev = df['Close'].iloc[-5].item()
        return "CALL" if close > prev else "PUT"
    except:
        return random.choice(["CALL","PUT"])
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton(p, callback_data=p)] for p in PAIRS]
    await update.message.reply_text("BENFX BOT\nChwazi yon pe:", reply_markup=InlineKeyboardMarkup(kb))
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    pair = q.data
    sig = get_signal(pair)
    img = "IMG-20261230-WA0075.webp" if sig=="CALL" else "IMG-20261230-WA0073.webp"
    cap = f"BENFX SIGNAL\n\nPe: {pair}\nSignal: {sig}\n\nBon chans!"
    with open(img,'rb') as f:
        await q.message.reply_photo(photo=f, caption=cap)
if __name__ == "__main__":
    import threading
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT",10000)))).start()
    app_tg = ApplicationBuilder().token(TOKEN).build()
    app_tg.add_handler(CommandHandler("start", start))
    app_tg.add_handler(CallbackQueryHandler(button))
    app_tg.run_polling()
