import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# إعدادات API الخاصة بموقع smmxstar.com
API_URL = "https://smmxstar.com/api/v2"
API_KEY = "1d8e112c08fd9f17b5811c23ff2955bd"

# توكن البوت من BotFather
BOT_TOKEN = "8136441419:AAEo6Ux5uOqeLAB0_ujwuzxfysmpwr8YBgo"

# بدء التطبيق
app = ApplicationBuilder().token(BOT_TOKEN).build()

# رسالة /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("عرض الخدمات 🛍️", callback_data="services")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("مرحباً بك في بوت الرشق 💎\nاختر من الأسفل:", reply_markup=reply_markup)

# عرض الخدمات من الموقع
async def get_services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    response = requests.post(API_URL, data={
        "key": API_KEY,
        "action": "services"
    }).json()

    text = "📋 *قائمة الخدمات:*\n\n"
    for service in response:
        text += f"🔹 {service['name']} - السعر: {service['rate']}$\n"

    await query.edit_message_text(text=text, parse_mode="Markdown")

# إضافة الأوامر
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(get_services, pattern="services"))

# تشغيل البوت
app.run_polling()
