from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def get_main_menu():
    keyboard = [
        [
            InlineKeyboardButton("💼 My Experience", callback_data="experience"),
            InlineKeyboardButton("🚀 Projects", callback_data="projects"),
        ],
        [
            InlineKeyboardButton("⚙️ Tech Stack", callback_data="skills"),
            InlineKeyboardButton("🤝 Collaborate", callback_data="contact"),
        ],
        [
            InlineKeyboardButton("ℹ️ About Podes", callback_data="about"),
        ],
    ]

    return InlineKeyboardMarkup(keyboard)


def get_contact_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "💬 WhatsApp",
                url="https://wa.me/919161741999",
            ),
        ],
        [
            InlineKeyboardButton(
                "✉️ Email",
                url="https://outlook.live.com/mail/0/deeplink/compose?to=piyushshukla._%40outlook.com",
            ),
        ],
        [
            InlineKeyboardButton(
                "✈️ Telegram",
                url="https://t.me/panditofcodes",
            ),
        ],
        [
            InlineKeyboardButton(
                "↩️ Main Menu",
                callback_data="main_menu",
            ),
        ],
    ]

    return InlineKeyboardMarkup(keyboard)