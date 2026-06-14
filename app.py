import os
import telebot
from flask import Flask, request
import logging

# تنظیم لاگ
logging.basicConfig(level=logging.INFO)

TOKEN = "8861382610:AAG45j_jO69NIXmNXGPGU6-JY7mOvSERPLc"
bot = telebot.TeleBot(TOKEN, threaded=False)  # مهم: threaded=False
app = Flask(__name__)

# ===================== منوی اصلی =====================
def main_menu():
    from telebot import types
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("🇨🇴 کشور گیری")
    btn2 = types.KeyboardButton("👤 ادمین ها")
    btn3 = types.KeyboardButton("🔗 لینک چنل")
    markup.add(btn1, btn2, btn3)
    return markup

# ===================== استارت =====================
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "سلام! به ربات خوش اومدی 👋", reply_markup=main_menu())

# ===================== هندلر دکمه‌ها =====================
@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    from telebot import types
    
    if message.text == "🇨🇴 کشور گیری":
        markup = types.InlineKeyboardMarkup(row_width=2)
        countries = [
            ("آمریکا 🇺🇸", "آمریکا"),
            ("ایران 🇮🇷", "ایران"),
            ("انگلیس 🏴󠁧󠁢󠁥󠁮󠁧󠁿", "انگلیس"),
            ("کره شمالی 🇰🇵", "کره شمالی"),
            ("چین 🇨🇳", "چین"),
            ("روسیه 🇷🇺", "روسیه"),
            ("آلمان 🇩🇪", "آلمان"),
            ("پرتغال 🇵🇹", "پرتغال"),
            ("دارک وب 🏴‍☠️", "دارک وب"),
            ("حزب الله 🇱🇧", "حزب الله"),
            ("کره جنوبی 🇰🇷", "کره جنوبی"),
            ("اسرائیل 🇮🇱", "اسرائیل"),
        ]
        for text, data in countries:
            markup.add(types.InlineKeyboardButton(text, callback_data=data))
        bot.send_message(message.chat.id, "لطفاً کشور خودت رو انتخاب کن:", reply_markup=markup)
    
    elif message.text == "👤 ادمین ها":
        bot.send_message(message.chat.id, "تنها ادمین های چنل♻️\n@Cod_Senzo\n@Worldwar3Admin")
    
    elif message.text == "🔗 لینک چنل":
        bot.send_message(message.chat.id, "تنها چنل معتبر جنگ جهانی ³ \nhttps://t.me/Worrld_War_3")

# ===================== ثبت کشور =====================
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    country = call.data
    user_id = call.from_user.id
    username = call.from_user.username or "ندارد"
    
    text = f"کاربر جدید ثبت شد\nکشور: {country}\nآیدی: {user_id}\nیوزرنیم: @{username}"
    
    try:
        bot.send_message("@Cod_Senzo", text)
    except:
        pass
    
    bot.answer_callback_query(call.id, "کشور ثبت شد ✅")
    bot.send_message(call.message.chat.id, "کشور با موفقیت ثبت شد ✅")

# ===================== Webhook =====================
WEBHOOK_URL = os.environ.get("RENDER_EXTERNAL_URL", "")
if WEBHOOK_URL:
    WEBHOOK_URL = f"https://{WEBHOOK_URL.replace('https://', '')}/{TOKEN}"

@app.route(f'/{TOKEN}', methods=['POST'])
def webhook():
    json_str = request.get_data().decode('UTF-8')
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

@app.route('/')
def home():
    return "ربات روشنه!", 200

# ===================== اجرا =====================
if name == "__main__":
    port = int(os.environ.get("PORT", 5000))
    
    if WEBHOOK_URL:
        bot.remove_webhook()
        bot.set_webhook(url=WEBHOOK_URL)
        print(f"Webhook set to: {WEBHOOK_URL}")
    
    app.run(host="0.0.0.0", port=port)()