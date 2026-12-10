from telegram import Update
from telegram.ext import ContextTypes

from app.keyboards.main_menu import get_main_menu, get_contact_menu

MENU_CONTENT = {
    "about": (
        "ℹ️ <b>About P / WORKSPACE</b>\n\n"
        "P / WORKSPACE is the professional portfolio and development space "
        "of Piyush Shukla.\n\n"
        "Explore his technical work, experience and development journey."
    ),
    "experience": (
        "💼 <b>Professional Experience</b>\n\n"
        "Piyush works with ERPNext and Frappe, focusing on ERP implementation, "
        "business automation, HRMS, payroll and custom application development."
    ),
    "projects": (
        "🚀 <b>Development Work</b>\n\n"
        "Explore work involving ERPNext implementations, custom Frappe applications, "
        "business workflows, integrations and automation."
    ),
    "skills": (
        "⚙️ <b>Technical Skills</b>\n\n"
        "• Python\n"
        "• JavaScript\n"
        "• Frappe Framework\n"
        "• ERPNext\n"
        "• HRMS and Payroll\n"
        "• MariaDB\n"
        "• Git and GitHub\n"
        "• Linux and Ubuntu"
    ),
}


CONTACT_TEXT = (
    "🤝 <b>LET'S CONNECT</b>\n\n"
    "Have a project in mind, want to discuss a collaboration, "
    "or simply want to connect?\n\n"
    "Choose your preferred way to reach me:\n\n"
    "💬 <b>WhatsApp</b> — Start a direct conversation.\n"
    "✉️ <b>Email</b> — Send a professional enquiry.\n"
    "✈️ <b>Telegram</b> — Connect with me directly.\n\n"
    "Looking forward to hearing from you!"
)


async def button_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    query = update.callback_query
    await query.answer()

    if query.data == "contact":
        await query.message.reply_text(
            CONTACT_TEXT,
            parse_mode="HTML",
            reply_markup=get_contact_menu(),
        )
        return

    if query.data == "main_menu":
        await query.message.reply_text(
            "What would you like to explore?",
            reply_markup=get_main_menu(),
        )
        return

    content = MENU_CONTENT.get(query.data)

    if not content:
        await query.message.reply_text("Sorry, I couldn't find that section.")
        return

    await query.message.reply_text(
        content,
        parse_mode="HTML",
        reply_markup=get_main_menu(),
    )
