import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "https://t.me/PersinCoinOfficial"
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

logging.basicConfig(level=logging.INFO)

WELCOME = {
    "en": (
        "🌍 Welcome to Persin Coin Global!\n\n"
        "Persin Coin (PERS) is an early-stage project "
        "inspired by Persian heritage and blockchain innovation.\n\n"
        "Persian Heritage • Digital Future"
    ),
    "fa": (
        "🌍 به جامعه جهانی پرشین کوین خوش آمدید!\n\n"
        "پرسین کوین (PERS) پروژه‌ای نوپا با الهام از "
        "میراث ایران و فناوری بلاکچین است.\n\n"
        "میراث پارسی • آینده دیجیتال"
    )
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME["en"] + "\n\n🇮🇷 فارسی: /fa\n🌐 English: /en\n"
        + f"\nJoin our community:\n{CHANNEL}"
    )

async def fa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME["fa"] + f"\n\nعضویت در کانال:\n{CHANNEL}"
    )

async def en(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME["en"] + f"\n\nJoin our channel:\n{CHANNEL}"
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Persin Coin (PERS)\n"
        "Persian Heritage • Digital Future\n\n"
        "An early-stage project exploring Persian culture "
        "and blockchain technology.\n\n"
        "No guaranteed returns or investment promises."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Start bot\n"
        "/fa - فارسی\n"
        "/en - English\n"
        "/about - About Persin Coin\n"
        "/community - Join our channel\n"
        "/broadcast - Admin announcement"
    )

async def community(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Join Persin Coin Global:\n{CHANNEL}"
    )

async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Not authorized.")
        return

    message = " ".join(context.args)
    if not message:
        await update.message.reply_text(
            "Usage: /broadcast Your message"
        )
        return

    await update.message.reply_text(
        "Broadcast feature will be enabled in the next version."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("fa", fa))
    app.add_handler(CommandHandler("en", en))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("community", community))
    app.add_handler(CommandHandler("broadcast", broadcast))

    print("Persin Coin Telegram Bot is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
