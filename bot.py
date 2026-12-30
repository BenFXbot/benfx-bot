import time, requests, os
import yfinance as yf
TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
def send_msg(t):
    requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={"chat_id": CHAT_ID, "text": t})
def get_rsi():
    d = yf.download("AUDCAD=X", period="1d", interval="5m")['Close']
    delta = d.diff()
    gain = delta.where(delta>0,0).rolling(14).mean()
    loss = -delta.where(delta<0,0).rolling(14).mean()
    rsi = 100 - (100/(1+gain/loss))
    return float(rsi.iloc[-1])
send_msg("Bot BenFX AUD/CAD limen!")
last=""
while True:
    try:
        rsi=get_rsi()
        if rsi<30 and last!="BUY":
            send_msg(f"BENFX SIGNAL\nPair: AUD/CAD\nBUY\nRSI: {round(rsi,1)}\nExpiry: 5M")
            last="BUY"
        elif rsi>70 and last!="SELL":
            send_msg(f"BENFX SIGNAL\nPair: AUD/CAD\nSELL\nRSI: {round(rsi,1)}\nExpiry: 5M")
            last="SELL"
    except Exception as e:
        print(e)
    time.sleep(300)
