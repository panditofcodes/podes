import logging

from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    MessageHandler,
    filters,
)

from app.config.settings import TELEGRAM_BOT_TOKEN, validate_settings
from app.handlers.callbacks import button_callback
from app.handlers.commands import (
    help_command,
    section_command,
    handle_message,
    reset_command,
)
from app.handlers.start import start_command
from app.services.ai_service import AIService

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Prevent HTTP logs from printing Telegram API URLs containing bot tokens.
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)


async def post_init(application):
    application.bot_data["ai_service"] = AIService()
    logging.getLogger(__name__).info("Podes AI service initialized.")


def main():
    validate_settings()

    application = (
        ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).post_init(post_init).build()
    )

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))

    for command in ["about", "experience", "projects", "skills", "contact"]:
        application.add_handler(CommandHandler(command, section_command))

    application.add_handler(CallbackQueryHandler(button_callback))

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message,
        )
    )

    application.add_handler(CommandHandler("reset", reset_command))

    logging.getLogger(__name__).info("Starting Podes Telegram bot...")

    application.run_polling()


if __name__ == "__main__":
    main()
