import logging

from telegram import Update
from telegram.ext import ContextTypes

from app.handlers.callbacks import MENU_CONTENT
from app.keyboards.main_menu import get_main_menu

logger = logging.getLogger(__name__)

import re


def clean_ai_response(text: str) -> str:
    """Convert common Markdown formatting into Telegram HTML."""

    # Convert Markdown bold
    text = re.sub(
        r"\*\*(.*?)\*\*",
        r"<b>\1</b>",
        text,
        flags=re.DOTALL,
    )

    # Convert Markdown italic
    text = re.sub(
        r"(?<!\*)\*([^*\n]+)\*(?!\*)",
        r"<i>\1</i>",
        text,
    )

    # Remove Markdown heading markers
    text = re.sub(
        r"^#{1,6}\s+",
        "",
        text,
        flags=re.MULTILINE,
    )

    return text.strip()


async def section_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    command = update.effective_message.text.split()[0].lstrip("/").split("@")[0]

    content = MENU_CONTENT.get(command)

    if content:
        await update.effective_message.reply_text(
            content,
            parse_mode="HTML",
            reply_markup=get_main_menu(),
        )
    else:
        await update.effective_message.reply_text(
            "Use /start to explore Podes.",
            reply_markup=get_main_menu(),
        )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    await update.effective_message.reply_text(
        "🤖 <b>How to use Podes</b>\n\n"
        "/start — Open the main menu\n"
        "/about — About P / WORKSPACE\n"
        "/experience — Professional experience\n"
        "/projects — Development work\n"
        "/skills — Technical skills\n"
        "/contact — Collaboration\n"
        "/help — Show this help message\n\n"
        "You can also ask me questions about Piyush's professional work.",
        parse_mode="HTML",
        reply_markup=get_main_menu(),
    )


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    message = update.effective_message
    user = update.effective_user
    chat = update.effective_chat

    if not message or not message.text or not user or not chat:
        return

    question = message.text.strip()

    if not question:
        return

    # Get conversation history storage
    history_store = context.application.bot_data.setdefault("conversation_history", {})

    # Separate conversation for each user and chat
    conversation_key = (chat.id, user.id)

    history = history_store.setdefault(conversation_key, [])

    try:
        await context.bot.send_chat_action(
            chat_id=chat.id,
            action="typing",
        )

        ai_service = context.application.bot_data["ai_service"]

        # Pass previous conversation to AI
        answer = await ai_service.ask(
            question,
            history=history,
        )

        if not answer or not answer.strip():
            answer = (
                "I couldn't generate a response to that question. "
                "Please try asking in a different way."
            )

        answer = clean_ai_response(answer)

        # Send response
        try:
            await message.reply_text(
                answer,
                parse_mode="HTML",
                reply_markup=get_main_menu(),
            )

        except Exception as formatting_error:
            logger.warning(
                "HTML response failed; retrying as plain text: %s",
                formatting_error,
            )

            await message.reply_text(
                answer,
                reply_markup=get_main_menu(),
            )

        # Save conversation after successful response
        history.extend(
            [
                {
                    "role": "user",
                    "content": question,
                },
                {
                    "role": "assistant",
                    "content": answer,
                },
            ]
        )

        # Retain the last 5 question-answer exchanges
        history_store[conversation_key] = history[-10:]

    except Exception:
        logger.exception("Failed to generate AI response.")

        await message.reply_text(
            "I'm having trouble processing that question right now. "
            "Please try again shortly.",
            reply_markup=get_main_menu(),
        )


async def reset_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    user = update.effective_user
    chat = update.effective_chat

    history_store = context.application.bot_data.setdefault("conversation_history", {})

    conversation_key = (chat.id, user.id)

    history_store.pop(conversation_key, None)

    await update.effective_message.reply_text(
        "Your conversation has been reset. 😊\n\n"
        "Feel free to ask me anything about Piyush's "
        "professional experience, projects or technical skills.",
        reply_markup=get_main_menu(),
    )
