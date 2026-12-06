
import os
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))
CHANNEL = "@PersinCoinOfficial"
CHANNEL_LINK = "https://t.me/PersinCoinOfficial"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🌍 Welcome to Persin Coin Global!\n\n"
        "PERS is an early-stage project inspired by Persian "
        "heritage and blockchain innovation.\n\n"
        "Persian Heritage • Digital Future\n\n"
        "🇮🇷 برای فارسی: /fa\n"
        "🇬🇧 English: /en\n\n"
        f"Join our community:\n{CHANNEL_LINK}"
    )
    await update.message.reply_text(text)


async def fa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌍 به جامعه جهانی پرشین کوین خوش آمدید!\n\n"
        "PERS پروژه‌ای نوپا با الهام از میراث ایران "
        "و فناوری بلاکچین است.\n\n"
        "میراث پارسی • آینده دیجیتال\n\n"
        f"عضویت در کانال:\n{CHANNEL_LINK}"
    )


async def en(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌍 Welcome to Persin Coin Global!\n\n"
        "PERS is an early-stage project inspired by "
        "Persian heritage and blockchain innovation.\n\n"
        "Persian Heritage • Digital Future\n\n"
        f"Join our channel:\n{CHANNEL_LINK}"
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Persin Coin (PERS)\n\n"
        "Persian Heritage • Digital Future\n\n"
        "An early-stage project exploring Persian culture "
        "and blockchain technology.\n\n"
        "No guaranteed returns or investment promises."
    )


async def community(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Join our community:\n{CHANNEL_LINK}"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Start bot\n"
        "/fa - Persian\n"
        "/en - English\n"
        "/about - About PERS\n"
        "/community - Join channel\n"
        "/broadcast - Admin channel post"
    )


async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Unauthorized.")
        return

    message = " ".join(context.args)

    if not message:
        await update.message.reply_text(
            "Usage:\n/broadcast Your announcement"
        )
        return

    try:
        await context.bot.send_message(
            chat_id=CHANNEL,
            text=message
        )
        await update.message.reply_text("Announcement published!")
    except Exception:
        logger.exception("Channel publishing failed")
        await update.message.reply_text(
            "Publishing failed. Check bot channel permissions."
        )


def main():
    external_url = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")
    port = int(os.environ.get("PORT", "10000"))

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("fa", fa))
    app.add_handler(CommandHandler("en", en))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("community", community))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("broadcast", broadcast))

    logger.info("Starting Persin Coin Telegram Bot")

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path="telegram",
        webhook_url=f"{external_url}/telegram",
        allowed_updates=Update.ALL_TYPES,
    )


if __name__ == "__main__":
    main()
