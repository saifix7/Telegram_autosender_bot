import telebot
from telebot import types
import time
import threading
import os
from dotenv import load_dotenv

# .env file load karo
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
SAFE_DELAY = float(os.getenv("SAFE_DELAY", 0.05))

if not BOT_TOKEN:
    raise SystemExit("❌ BOT_TOKEN .env mein nahi mila!")

bot = telebot.TeleBot(BOT_TOKEN)
BOT_ACTIVE = True
LOOP_RUNNING = False
user_data = {}

def is_admin(message):
    return message.from_user.id == ADMIN_ID

def get_menu_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        "📤 Send to User (DM)",
        "📢 Send to Group/Channel",
        f"⚙️ Bot: {'ON ✅' if BOT_ACTIVE else 'OFF ❌'}",
        "🛑 STOP LOOP"
    )
    return markup

# ─── /start ──────────────────────────────────────────────────
@bot.message_handler(commands=['start'])
def send_welcome(message):
    if not is_admin(message):
        bot.reply_to(message, "❌ Access Denied. Private Bot.")
        return
    bot.send_message(
        message.chat.id,
        f"👋 <b>Zentrix AutoSender (Safe Mode)</b>\n\n"
        f"🤖 Bot Status: <b>{'ON ✅' if BOT_ACTIVE else 'OFF ❌'}</b>\n"
        f"⚡ Safe Speed: <b>{SAFE_DELAY}s delay</b>\n\n"
        f"Niche se option chuno:",
        parse_mode="HTML",
        reply_markup=get_menu_keyboard()
    )

# ─── Toggle ON/OFF ───────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text and "Bot:" in m.text)
def toggle_bot(message):
    if not is_admin(message): return
    global BOT_ACTIVE
    BOT_ACTIVE = not BOT_ACTIVE
    bot.reply_to(
        message,
        f"🤖 Bot ab <b>{'ON ✅' if BOT_ACTIVE else 'OFF ❌'}</b> hai.",
        parse_mode="HTML",
        reply_markup=get_menu_keyboard()
    )

# ─── STOP LOOP ───────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "🛑 STOP LOOP")
def stop_loop(message):
    if not is_admin(message): return
    global LOOP_RUNNING
    LOOP_RUNNING = False
    bot.reply_to(message, "🛑 <b>LOOP STOPPED!</b>", parse_mode="HTML")

# ─── DM Target ───────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "📤 Send to User (DM)")
def ask_user_dm(message):
    if not is_admin(message): return
    if not BOT_ACTIVE: return bot.reply_to(message, "❌ Bot OFF hai.")
    user_data[message.chat.id] = {'step': 'dm_target'}
    bot.reply_to(message, "👤 Username (@username) ya Chat ID daalo:")

# ─── Group Target ────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "📢 Send to Group/Channel")
def ask_group_target(message):
    if not is_admin(message): return
    if not BOT_ACTIVE: return bot.reply_to(message, "❌ Bot OFF hai.")
    user_data[message.chat.id] = {'step': 'group_target'}
    bot.reply_to(message, "📢 Group/Channel ka @username ya Chat ID daalo:")

# ─── Main Handler ────────────────────────────────────────────
@bot.message_handler(func=lambda m: True)
def handle_input(message):
    if not is_admin(message): return
    uid = message.chat.id
    if uid not in user_data: return

    step = user_data[uid].get('step')
    text = message.text.strip() if message.text else ""

    # --- DM ---
    if step == 'dm_target':
        user_data[uid]['target'] = text
        user_data[uid]['step'] = 'dm_message'
        bot.reply_to(message, "📝 Message likho (lagatar safe speed mein jayega):")

    elif step == 'dm_message':
        target = user_data[uid]['target']
        msg_text = text
        del user_data[uid]
        global LOOP_RUNNING
        LOOP_RUNNING = True

        bot.reply_to(
            message,
            f"🚀 <b>Loop ON!</b>\nTarget: <code>{target}</code>\n"
            f"Rokne ke liye 🛑 STOP LOOP dabao.",
            parse_mode="HTML"
        )

        def loop_dm():
            while LOOP_RUNNING and BOT_ACTIVE:
                try:
                    bot.send_message(target, msg_text)
                    time.sleep(SAFE_DELAY)  # Safe speed
                except telebot.apihelper.ApiTelegramException as e:
                    if e.error_code == 429:
                        retry = e.result_json.get('parameters', {}).get('retry_after', 30)
                        print(f"⏳ FloodWait: {retry}s")
                        time.sleep(retry)
                    else:
                        print(f"Error: {e}")
                        break

        threading.Thread(target=loop_dm, daemon=True).start()

    # --- GROUP ---
    elif step == 'group_target':
        user_data[uid]['target'] = text
        user_data[uid]['step'] = 'group_message'
        bot.reply_to(message, "📝 Message likho (lagatar safe speed mein jayega):")

    elif step == 'group_message':
        target = user_data[uid]['target']
        msg_text = text
        del user_data[uid]
        LOOP_RUNNING = True

        bot.reply_to(
            message,
            f"🚀 <b>Group Loop ON!</b>\nTarget: <code>{target}</code>\n"
            f"Rokne ke liye 🛑 STOP LOOP dabao.",
            parse_mode="HTML"
        )

        def loop_group():
            while LOOP_RUNNING and BOT_ACTIVE:
                try:
                    bot.send_message(target, msg_text)
                    time.sleep(SAFE_DELAY)
                except telebot.apihelper.ApiTelegramException as e:
                    if e.error_code == 429:
                        retry = e.result_json.get('parameters', {}).get('retry_after', 30)
                        print(f"⏳ FloodWait: {retry}s")
                        time.sleep(retry)
                    else:
                        print(f"Error: {e}")
                        break

        threading.Thread(target=loop_group, daemon=True).start()

# ─── Run ─────────────────────────────────────────────────────
if __name__ == '__main__':
    print("🚀 Zentrix AutoSender Safe Mode chalu ho gaya...")
    bot.polling(none_stop=True, interval=2, timeout=60)
