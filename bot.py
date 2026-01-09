import requests
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, ContextTypes, filters

# 🔴 APNA BOT TOKEN YAHAN PASTE KARO
BOT_TOKEN = "8284539262:AAEr4Y7wI1fxZ_NFQl1hc66yAdbckTLW49o"

FLIRT_API_URL = "https://flirtai-production.up.railway.app/flirt"

HINGLISH_INSTRUCTION = (
    "Reply ONLY in Hinglish (Hindi + English mix). "
    "Do not use pure English or pure Hindi. "
    "Tone flirtatious, cute, friendly."
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi jaan 😘 Hinglish me baat karo, main bhi wahi bolungi"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if not text:
        return

    payload = {
        "message": f"{HINGLISH_INSTRUCTION}\nUser: {text}"
    }

    try:
        r = requests.post(
            FLIRT_API_URL,
            json=payload,
            timeout=15
        )
        reply = r.json().get(
            "reply",
            "Arre jaan 😳 aaj words hi confuse ho gaye"
        )
    except Exception:
        reply = "Oops 😅 thoda network issue ho gaya jaan"

    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Hinglish-only bot running (private + group)...")
    app.run_polling()

if __name__ == "__main__":
    main()