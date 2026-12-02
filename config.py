import os
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.environ["BOT_TOKEN"]

# Список каналов через запятую, например "@chan1,@chan2,@chan3"
CHANNEL_USERNAMES = [
    chan.strip() for chan in os.environ["CHANNEL_USERNAMES"].split(",") if chan.strip()
]

# Ссылка на материалы
MATERIALS_LINK = os.environ["MATERIALS_LINK"]

# Папка для хранения списка подписчиков между перезапусками (нужен volume на Railway)
DATA_DIR = os.environ.get("DATA_DIR", ".")

# Дата и время рассылки материалов, например "2026-12-01T09:00:00"
RELEASE_TZ = os.environ.get("RELEASE_TZ", "Europe/Copenhagen")
RELEASE_DATETIME = datetime.fromisoformat(
    os.environ.get("RELEASE_DATETIME", "2026-12-01T09:00:00")
).replace(tzinfo=ZoneInfo(RELEASE_TZ))

CHANNELS_LIST_TEXT = "\n".join(f"• {chan}" for chan in CHANNEL_USERNAMES)

WELCOME_TEXT = (
    "Привет! 👋 Мы — авторы этого бота, учителя и преподаватели русского языка "
    "для билингвов и РКИ. Подготовили для вас волшебную рассылку с материалами, "
    "чтобы сделать ваши зимние уроки уютными, яркими и полезными. ❄️\n\n"
    "Чтобы получить доступ, подпишитесь на все каналы ниже, а затем нажмите "
    "кнопку «Проверить подписку»:\n\n"
    f"{CHANNELS_LIST_TEXT}"
)

RELEASE_DATE_HUMAN = RELEASE_DATETIME.strftime("%d.%m.%Y")

WAIT_TEXT = (
    "✅ <b>Отлично, подписка подтверждена!</b>\n\n"
    "Вы подписаны на:\n"
    f"{CHANNELS_LIST_TEXT}\n\n"
    f"📬 Материалы придут вам сюда же, в этот чат, <b>{RELEASE_DATE_HUMAN}</b>.\n\n"
    f"⚠️ <b>Важно:</b> не отписывайтесь от каналов до этого дня.\n"
    f"{RELEASE_DATE_HUMAN} бот ещё раз проверит подписку — если вы отпишетесь, "
    "материалы не придут."
)

SUCCESS_TEXT = (
    "🎉 <b>Спасибо за участие в рассылке!</b>\n\n"
    "Оставайтесь подписанными на каналы — вас ждёт ещё много интересного 😊\n\n"
    f"📬 Скачать материалы можно по ссылке ниже:\n{MATERIALS_LINK}\n\n"
    "💌 Будем рады обратной связи! Оставьте, пожалуйста, отзыв о материалах "
    "<b>до 5 декабря</b> — просто напишите нам сюда, в этот чат."
)

# Пересылаем входящие текстовые сообщения (отзывы) сюда
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID")

FEEDBACK_THANKS_TEXT = "Спасибо за отзыв! 💛"

UNSUBSCRIBED_TEXT_TEMPLATE = (
    "😔 Кажется, вы отписались от некоторых каналов, поэтому не можем прислать материалы:\n"
    "{missing_list}\n\n"
    "Подпишитесь заново и нажмите «Проверить подписку» ниже."
)

# Момент, с которого рассылка закрыта для новых участников
SIGNUP_CLOSE_DATETIME = datetime.fromisoformat(
    os.environ.get("SIGNUP_CLOSE_DATETIME", "2026-12-02T00:00:00")
).replace(tzinfo=ZoneInfo(RELEASE_TZ))

SIGNUP_CLOSED_TEXT = (
    "Спасибо за ваш интерес! 💛\n\n"
    "К сожалению, рассылка уже завершилась, и новых участников мы больше не "
    "принимаем.\n\n"
    "Следите за нашими каналами — там будут новые активности:\n"
    f"{CHANNELS_LIST_TEXT}"
)

# Момент, после которого бот перестаёт принимать отзывы
FEEDBACK_CLOSE_DATETIME = datetime.fromisoformat(
    os.environ.get("FEEDBACK_CLOSE_DATETIME", "2026-12-07T23:59:59")
).replace(tzinfo=ZoneInfo(RELEASE_TZ))

FEEDBACK_CLOSED_TEXT = "Приём отзывов уже закрыт. Спасибо, что были с нами! 💛"
