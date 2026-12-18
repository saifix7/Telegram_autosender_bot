import os
import threading
import time

import telebot
from dotenv import load_dotenv
from telebot import types

# ─── Configuration (.env se load hota hai) ───────────────────
load_dotenv()


def load_config():
    """Load and validate all config values from .env."""
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit("❌ Error: BOT_TOKEN not found! Add it to your .env file.")

    raw_admin = os.getenv("ADMIN_ID")
    if not raw_admin:
        raise SystemExit("❌ Error: ADMIN_ID not found! Add it to your .env file.")
    try:
        admin_id = int(raw_admin)
    except ValueError:
        raise SystemExit("❌ Error: ADMIN_ID must be a number (your Telegram user ID).")

    raw_delay = os.getenv("SAFE_DELAY", "0.05")
    try:
        safe_delay = float(raw_delay)
        if safe_delay < 0:
            raise ValueError
    except ValueError:
        raise SystemExit("❌ Error: SAFE_DELAY must be a positive number (e.g. 0.05).")

    return token, admin_id, safe_delay


BOT_TOKEN, ADMIN_ID, SAFE_DELAY = load_config()

bot = telebot.TeleBot(BOT_TOKEN)
BOT_ACTIVE = True
LOOP_RUNNING = False
LOOP_LOCK = threading.Lock()
user_data = {}


def is_admin(message):
    return message.from_user.id == ADMIN_ID


def get_menu_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        "📤 Send to User (DM)",
        "📢 Send to Group/Channel",
        f"⚙️ Bot: {'ON ✅' if BOT_ACTIVE else 'OFF ❌'}",
        "🛑 STOP LOOP",
    )
    return markup


def start_loop(target, msg_text):
    """Safely stop any old loop and start a new message loop."""
    global LOOP_RUNNING
    with LOOP_LOCK:
        LOOP_RUNNING = False
        time.sleep(0.2)  # purane thread ko rukne ka time do
        LOOP_RUNNING = True

    def worker():
        while LOOP_RUNNING and BOT_ACTIVE:
            try:
                bot.send_message(target, msg_text)
                time.sleep(SAFE_DELAY)  # Safe speed
            except telebot.apihelper.ApiTelegramException as e:
                if e.error_code == 429:
                    retry = e.result_json.get("parameters", {}).get("retry_after", 30)
                    print(f"⏳ FloodWait: retrying in {retry}s")
                    time.sleep(retry)
                else:
                    print(f"Error: {e}")
                    break
            except Exception as e:
                print(f"Unexpected error: {e}")
                break

    threading.Thread(target=worker, daemon=True).start()


# ─── /start ──────────────────────────────────────────────────
@bot.message_handler(commands=["start"])
def send_welcome(message):
    if not is_admin(message):
        bot.reply_to(message, "❌ Access Denied. Private Bot.")
        return
    user_data.pop(message.chat.id, None)  # purana pending flow clear karo
    bot.send_message(
        message.chat.id,
        f"👋 <b>Zentrix AutoSender (Safe Mode)</b>\n\n"
        f"🤖 Bot Status: <b>{'ON ✅' if BOT_ACTIVE else 'OFF ❌'}</b>\n"
        f"⚡ Safe Speed: <b>{SAFE_DELAY}s delay</b>\n\n"
        f"Niche se option chuno:",
        parse_mode="HTML",
        reply_markup=get_menu_keyboard(),
    )


# ─── Toggle ON/OFF ───────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text and "Bot:" in m.text)
def toggle_bot(message):
    if not is_admin(message):
        return
    global BOT_ACTIVE
    BOT_ACTIVE = not BOT_ACTIVE
    bot.reply_to(
        message,
        f"🤖 Bot ab <b>{'ON ✅' if BOT_ACTIVE else 'OFF ❌'}</b> hai.",
        parse_mode="HTML",
        reply_markup=get_menu_keyboard(),
    )


# ─── STOP LOOP ───────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "🛑 STOP LOOP")
def stop_loop(message):
    if not is_admin(message):
        return
    global LOOP_RUNNING
    with LOOP_LOCK:
        LOOP_RUNNING = False
    bot.reply_to(message, "🛑 <b>LOOP STOPPED!</b>", parse_mode="HTML")


# ─── DM Target ───────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "📤 Send to User (DM)")
def ask_user_dm(message):
    if not is_admin(message):
        return
    if not BOT_ACTIVE:
        return bot.reply_to(message, "❌ Bot OFF hai.")
    user_data[message.chat.id] = {"step": "dm_target"}
    bot.reply_to(message, "👤 Username (@username) ya Chat ID daalo:")


# ─── Group Target ────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "📢 Send to Group/Channel")
def ask_group_target(message):
    if not is_admin(message):
        return
    if not BOT_ACTIVE:
        return bot.reply_to(message, "❌ Bot OFF hai.")
    user_data[message.chat.id] = {"step": "group_target"}
    bot.reply_to(message, "📢 Group/Channel ka @username ya Chat ID daalo:")


# ─── Main Handler ────────────────────────────────────────────
@bot.message_handler(func=lambda m: True)
def handle_input(message):
    if not is_admin(message):
        return
    uid = message.chat.id
    if uid not in user_data:
        return

    step = user_data[uid].get("step")
    text = message.text.strip() if message.text else ""

    # --- DM ---
    if step == "dm_target":
        if not text:
            return bot.reply_to(message, "❌ Username/Chat ID khali nahi ho sakta.")
        user_data[uid]["target"] = text
        user_data[uid]["step"] = "dm_message"
        bot.reply_to(message, "📝 Message likho (lagatar safe speed mein jayega):")

    elif step == "dm_message":
        if not text:
            return bot.reply_to(message, "❌ Message khali nahi ho sakta.")
        target = user_data[uid]["target"]
        del user_data[uid]
        start_loop(target, text)
        bot.reply_to(
            message,
            f"🚀 <b>Loop ON!</b>\nTarget: <code>{target}</code>\n"
            f"Rokne ke liye 🛑 STOP LOOP dabao.",
            parse_mode="HTML",
        )

    # --- GROUP ---
    elif step == "group_target":
        if not text:
            return bot.reply_to(message, "❌ Group/Channel ID khali nahi ho sakta.")
        user_data[uid]["target"] = text
        user_data[uid]["step"] = "group_message"
        bot.reply_to(message, "📝 Message likho (lagatar safe speed mein jayega):")

    elif step == "group_message":
        if not text:
            return bot.reply_to(message, "❌ Message khali nahi ho sakta.")
        target = user_data[uid]["target"]
        del user_data[uid]
        start_loop(target, text)
        bot.reply_to(
            message,
            f"🚀 <b>Group Loop ON!</b>\nTarget: <code>{target}</code>\n"
            f"Rokne ke liye 🛑 STOP LOOP dabao.",
            parse_mode="HTML",
        )


# ─── Run ─────────────────────────────────────────────────────
if __name__ == "__main__":
    print("🚀 Zentrix AutoSender Safe Mode chalu ho gaya...")
    bot.polling(none_stop=True, interval=2, timeout=60)
