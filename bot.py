
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8966706827:AAGO9hAyC4JPxxvigsab1cmii2iIjIWOG-8"

logging.basicConfig(level=logging.INFO)

SERVICE_KEYWORDS = {
    "santexnika": [
        "kran", "suv", "quvur", "rakovina", "unitaz",
        "krandan suv oqyapti", "kran buzildi", "tiqilib qoldi"
    ],
    "elektrik": [
        "tok", "elektr", "rozetka", "chiroq", "sim", "svet"
    ],
    "maishiy texnika": [
        "kir yuvish mashinasi", "muzlatgich", "televizor",
        "tv", "pechka", "changyutgich"
    ],
    "internet": [
        "internet", "wifi", "wi-fi", "router", "modem"
    ],
    "konditsioner": [
        "konditsioner", "konditsaner", "sovitmayapti"
    ]
}

def detect_service(text):
    text = text.lower()
    for service, keywords in SERVICE_KEYWORDS.items():
        if any(k in text for k in keywords):
            return service
    return "boshqa xizmat"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Muammoni yozing. Masalan: 'kran buzildi'."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text or ""
    service = detect_service(text)
    order_id = abs(hash(text + str(update.effective_user.id))) % 1000000

    await update.message.reply_text(
        f"✅ Buyurtma qabul qilindi\n"
        f"ID: #{order_id}\n"
        f"Xizmat: {service}\n"
        f"Tavsif: {text}"
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
