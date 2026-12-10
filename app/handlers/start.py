import logging

from telegram import Update
from telegram.error import TelegramError
from telegram.ext import ContextTypes

from app.config.settings import WELCOME_IMAGE
from app.keyboards.main_menu import get_main_menu

logger = logging.getLogger(__name__)


WELCOME_TEXT = (
    "👋 <b>Hey there!</b>\n\n"
    "I'm <b>Podes</b>, the AI assistant for <b>P / WORKSPACE</b>.\n\n"
    "I'm here to help you explore Piyush's professional journey, "
    "technical expertise and development work.\n\n"
    "Here's what you can explore:\n\n"
    "💼 <b>Experience</b> — Professional background\n"
    "🚀 <b>Projects</b> — ERPNext implementations and applications\n"
    "⚙️ <b>Tech Stack</b> — Python, JavaScript, Frappe, ERPNext and more\n"
    "🤝 <b>Collaborate</b> — Projects and opportunities\n\n"
    "Ask me anything about Piyush's professional work.\n\n"
    "What would you like to explore today?"
)


DISCLAIMER_TEXT = (
    "P / WORKSPACE\n"
    "PODES AI ASSISTANT\n\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "A QUICK NOTE BEFORE YOU BEGIN\n\n"
    "Podes is an AI-powered personal assistant that provides "
    "information about Piyush Shukla's professional journey, "
    "technical expertise, projects and general technology.\n\n"
    "• AI-generated responses may occasionally be inaccurate or incomplete.\n\n"
    "• Professional and project information is based on available "
    "records and may not represent independently verified "
    "production deployments.\n\n"
    "• Podes is an informational assistant, not an official "
    "representative of any client, employer or organization.\n\n"
    "• Please avoid sharing passwords, API keys, confidential "
    "business information or sensitive personal data.\n\n"
    "• Always independently verify important technical or "
    "business information before relying on it.\n\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "Built to inform. Designed to assist.\n\n"
    "— Piyush Shukla"
)


async def start_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    message = update.effective_message
    chat = update.effective_chat

    if not message or not chat:
        return

    # Send welcome message
    if WELCOME_IMAGE.is_file():
        with WELCOME_IMAGE.open("rb") as photo:
            await message.reply_photo(
                photo=photo,
                caption=WELCOME_TEXT,
                parse_mode="HTML",
                reply_markup=get_main_menu(),
            )
    else:
        await message.reply_text(
            WELCOME_TEXT,
            parse_mode="HTML",
            reply_markup=get_main_menu(),
        )

    # Send disclaimer as a separate plain-text message
    disclaimer_message = await context.bot.send_message(
        chat_id=chat.id,
        text=DISCLAIMER_TEXT,
        disable_web_page_preview=True,
    )

    # Pin the disclaimer in the user's private chat
    if chat.type == "private":
        try:
            await context.bot.pin_chat_message(
                chat_id=chat.id,
                message_id=disclaimer_message.message_id,
                disable_notification=True,
            )

            logger.info(
                "Disclaimer pinned successfully for chat %s",
                chat.id,
            )

        except TelegramError:
            logger.exception(
                "Could not pin disclaimer for chat %s",
                chat.id,
            )
