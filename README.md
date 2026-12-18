# 🤖 Zentrix AutoSender Bot (Safe Mode)

A lightweight, admin-only **Telegram AutoSender Bot** written in Python. It sends messages continuously to any user, group, or channel with a safe delay and automatic FloodWait handling. Built to run smoothly on **Termux (Android)** as well as any Linux/Windows machine.

> ⚠️ No token or credential is hardcoded anywhere — everything is loaded from your local `.env` file, which is protected by `.gitignore`.

---

## ✨ Features

- 📤 **DM AutoSender** — Send messages continuously to any user (`@username` or Chat ID)
- 📢 **Group/Channel AutoSender** — Loop messages into any group or channel
- ⚙️ **ON/OFF Toggle** — Start or pause the bot with one tap
- 🛑 **Emergency STOP LOOP** — Instantly stop any running message loop
- ⏳ **Safe Delay** — Configurable `SAFE_DELAY` to avoid rate limits/bans
- 🔄 **Auto FloodWait Handling** — Telegram 429 errors are handled with automatic retry
- 🔐 **Admin-Only Access** — Only the configured `ADMIN_ID` can control the bot
- 🧵 **Thread-Safe Loops** — Multiple loops can't conflict; old loops are safely stopped
- ✅ **Clear Config Errors** — Missing/invalid `.env` values show readable errors, not crashes

---

## 📁 Project Structure

```
Telegram_autosender_bot/
├── Bot.py              # Main bot code
├── requirements.txt    # Python dependencies
├── .env                # Your secrets (local only — NOT in the repo)
└── .gitignore          # Protects .env, *.enc and key files from being committed
```

---

## 🚀 Installation on Termux (Android)

### 1. Update packages & install Python + Git
```bash
pkg update && pkg upgrade -y
pkg install python git -y
```

### 2. Clone the repository
```bash
git clone https://github.com/saifix7/Telegram_autosender_bot.git
cd Telegram_autosender_bot
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file
```bash
nano .env
```
Paste this (replace with your own values):
```env
BOT_TOKEN=123456:ABC-DEF_your_token_here
ADMIN_ID=123456789
SAFE_DELAY=0.05
```
Save: `CTRL + X` → `Y` → `Enter`.

**Where to get the values:**
- `BOT_TOKEN` → Create a bot with [@BotFather](https://t.me/BotFather) via `/newbot`
- `ADMIN_ID` → Send `/start` to [@userinfobot](https://t.me/userinfobot) to get your numeric ID
- `SAFE_DELAY` → Delay in seconds between messages (e.g. `0.05`)

### 5. Run the bot
```bash
python Bot.py
```
You'll see: `🚀 Zentrix AutoSender Safe Mode chalu ho gaya...` — the bot is live! ✅

---

## 🌙 Run in Background (Termux)

To keep the bot running after you close Termux:

```bash
# Start in background with nohup, output goes to bot.log
nohup python Bot.py > bot.log 2>&1 &
```

```bash
# Check if it's running
ps aux | grep Bot.py

# View live logs
cat bot.log

# Stop the bot
pkill -f Bot.py
```

> 💡 Tip: Also enable **Termux wakelock** so Android doesn't kill the process:
> `termux-wake-lock`

---

## 🔄 Updating from GitHub

When the repo gets new updates:

```bash
cd Telegram_autosender_bot
git pull origin main
pip install -r requirements.txt
python Bot.py
```

Your local `.env` file stays untouched — `git pull` only updates tracked files.

---

## 🧹 Deleting Files (rm Commands)

Basic cleanup commands for Termux/Linux:

```bash
# Delete a single file
rm filename.txt

# Delete an empty directory
rmdir foldername

# Delete a directory with all its contents (⚠️ careful!)
rm -rf foldername

# Delete all log files in the folder
rm *.log
```

⚠️ **Warning:** `rm` permanently deletes files — there's no recycle bin! Double-check the name before pressing Enter, especially with `rm -rf`.

---

## ⚠️ Security Notes

- 🔒 **Never** commit your `.env` file — `.gitignore` already blocks it
- 🤫 Never share your `BOT_TOKEN` publicly; anyone with it can control your bot
- If a token leaks, revoke it immediately via [@BotFather](https://t.me/BotFather) (`/revoke`)

---

## ⚠️ Disclaimer

This project is for **educational and personal automation purposes only**. Misuse (spam, harassment) violates [Telegram's Terms of Service](https://core.telegram.org/api/terms). The author is not responsible for any misuse or account restrictions.

---

## ⭐ Support

If you find this project useful, please **give it a Star ⭐ on GitHub** — it's completely free and motivates me to build more awesome tools! 🙏

1. Click the ⭐ **Star** button at the top-right of this repo
2. Follow me on GitHub: [@saifix7](https://github.com/saifix7)

**Made with ❤️ by [Saifix](https://github.com/saifix7)**
