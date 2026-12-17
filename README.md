# 🤖 Zentrix AutoSender Bot (Safe Mode)

Ek powerful aur lightweight **Telegram AutoSender Bot** — Python mein bana hua, jo admin ke liye messages ko lagatar (safe speed ke saath) kisi bhi user, group ya channel mein bhejne mein madad karta hai.

> ⚡ Safe delay system ke saath — FloodWait (429) handle karke automatic retry — taaki bot smooth chale.

---

## ✨ Features

- 📤 **DM AutoSender** — Kisi bhi user ko (`@username` ya `Chat ID`) lagatar message bhejo
- 📢 **Group/Channel AutoSender** — Group ya channel mein loop mode mein message send karo
- ⚙️ **ON/OFF Toggle** — Ek tap mein bot ko start ya pause karo
- 🛑 **Emergency STOP LOOP** — Kisi bhi waqt loop ko turant roko
- ⏳ **Safe Speed Delay** — Configurable delay (`SAFE_DELAY`) se ban se bacho
- 🔄 **Auto FloodWait Handling** — Telegram ka 429 error automatic retry ke saath handle hota hai
- 🔐 **Admin Only Access** — Sirf admin hi bot control kar sakta hai, koi aur access nahi
- 🧵 **Threading** — Loop background mein chalta hai, baaki commands kaam karte rehte hain
- 📱 **Reply Keyboard Menu** — Easy button-based interface

---

## 🚀 Installation

### 1. Repository clone karo
```bash
git clone https://github.com/saifix7/Telegram_autosender_bot.git
cd Telegram_autosender_bot
```

### 2. Dependencies install karo
```bash
pip install pyTelegramBotAPI python-dotenv
```

### 3. Telegram Bot Token banao
- [@BotFather](https://t.me/BotFather) par jao
- `/newbot` command se apna bot banao
- Token copy kar lo (jaise: `123456:ABC-DEF...`)

### 4. Apna Admin ID lo
- [@userinfobot](https://t.me/userinfobot) par `/start` bhejo
- Apna numeric Chat ID note kar lo

### 5. `.env` file banao (root folder mein)
```env
BOT_TOKEN=123456:ABC-DEF_your_token_here
ADMIN_ID=123456789
SAFE_DELAY=0.05
```
> ⚠️ `.env` file ko kabhi GitHub pe mat push karna — sirf local rakho!

### 6. Bot run karo
```bash
python Bot.py
```
Console mein dikhega: `🚀 Zentrix AutoSender Safe Mode chalu ho gaya...` — matlab bot ready hai! ✅

---

## 📖 Usage (Kaise use karein)

1. Apne bot ko Telegram par `/start` bhejo (sirf admin ke account se)
2. Menu se option chuno:
   - **📤 Send to User (DM)** → Username/Chat ID daalo → Message likho
   - **📢 Send to Group/Channel** → Group ka @username daalo → Message likho
3. Loop shuru ho jayega — rokna ho to **🛑 STOP LOOP** dabao
4. Bot band/start karna ho to **⚙️ Bot: ON/OFF** button use karo

---

## ⚠️ Disclaimer
Ye bot sirf educational/automation purposes ke liye hai. Telegram ke [Terms of Service](https://core.telegram.org/api/terms) ka palan karna user ki zimmedari hai. Spam ya misuse ke liye author responsible nahi hai.

---

## ⭐ Support

Agar ye project useful lage to **GitHub Star ⭐ zarur dena!** — Bilkul FREE hai aur mujhe motivate karta hai aur bhi acche tools banane ke liye! 🙏

1. Repo page ke **top-right** mein ⭐ **Star** button dabao
2. GitHub profile follow karo: [@saifix7](https://github.com/saifix7)

**Made with ❤️ by [Saifix](https://github.com/saifix7)**
