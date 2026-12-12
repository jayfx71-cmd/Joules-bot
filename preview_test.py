"""Sends a few SAMPLE messages to the channel so you can see how Joules VIP looks. Sample prices only, not real signals."""
import os, sys, time
import scalp_bot as sb

chat = os.environ.get("TELEGRAM_CHAT_ID", "")
if not chat:
    print("No chat id found. Check the TELEGRAM_CHAT_ID secret.")
    sys.exit(1)
sb.b.TG_CHAT = chat
send = sb._tg_send

def tr(n, side, sym, entry, sl, tp, ratio, session):
    return {"n": n, "session": session, "side": side, "sym": sym, "entry": entry, "sl": sl, "tp": tp, "ratio": ratio, "risk": abs(entry - sl)}

a = tr(1, "BUY", "EUR/USD", 1.08250, 1.08190, 1.08370, 2, "MORNING")
b2 = tr(2, "SELL", "XAU/USD", 3951.20, 3953.00, 3945.80, 3, "MORNING")
c = tr(3, "BUY", "BTC/USD", 95120.5, 95040.0, 95281.5, 2, "MORNING")

send("\U0001F9EA <b>TEST PREVIEW</b> — sample messages only, not real signals")
time.sleep(2)
send(sb.SESSION_TEXT["MORNING"][0]); time.sleep(2)
send("⚡ <b>New signal coming up...</b> get ready"); time.sleep(2)
send(sb.signal_text(a)); time.sleep(2)
send(f"\U0001F6E1 <b>Set BE now</b> · BUY {sb.info(a)[0]}\nPrice has moved in your favour. Move your stop loss to your entry:\n<code>{sb.px(a, 'entry')}</code>\n\n\U0001F446 <i>Tap on the price number to copy</i>"); time.sleep(2)
send("⏰ <b>Close your open trade before the next signal</b>\n"
     f"\U0001F514 <b>Close #1 BUY {sb.info(a)[0]}</b> now\nMarket price: <code>1.08310</code>\n\n\U0001F446 <i>Tap on the price number to copy</i>"); time.sleep(2)
send(sb.signal_text(b2)); time.sleep(2)
send(sb.signal_text(c)); time.sleep(2)
a.update(r=2.0); b2.update(r=3.0)
send(sb.results_text([dict(a, result="TP"), dict(b2, result="TP")])); time.sleep(2)
w = [dict(x, result="TP", r=2.0) for x in (a, b2, c)]
send(sb.recap_text("Sat 12 Dec", w, 1)); time.sleep(2)
send(sb.SESSION_TEXT["MORNING"][1])
print("Preview sent.")
