from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# لیست پایگاه‌ها
bases = [
    "امام حسین","امام محمدباقر","انصار الحسین","باب الحوایج","بلال حبشی","بيت المقدس",
    "جواد الائمه","حر جماران","حضرت ابوالفضل","سیدالشهدا","شهدای سقالکسار","شهدای لاکان",
    "شهید سلیمانی","شهید اسدپور","شهید اسدی","شهید باهنر","شهید پوراسماعیلی","شهید چمران",
    "شهید خجسته","شهید خیرخواه","شهید رجایی لاکان","شهید زمانی","شهید طاهرنیا","شهید مسافر",
    "شهید مطهری","صاحب الزمان","عمار","فاطمیه","محمد رسول الله","ولی عصر"
]

# لیست قرارگاه‌ها
ghargahs = [
    "تربیت بدنی","فضای مجازی","تعلیم و تربیت","فرهنگی هنری","بسیج سازندگی",
    "علمی پژوهشی","تحقق بسیج و محلات اسلامی","اردویی","مقاومت مردمی",
    "اجتماعی","نقش آفرینی اقشار"
]

def make_hashtag(text):
    # جایگزینی فاصله‌ها با _
    return text.replace(" ", "_")

# نمایش پرسش 1
async def show_base_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(base, callback_data=f"base|{base}")] for base in bases]
    keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="restart")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    if update.message:
        await update.message.reply_text("📌 پرسش 1: کدوم پایگاه هستید؟", reply_markup=reply_markup)
    else:
        await update.callback_query.message.reply_text("📌 پرسش 1: کدوم پایگاه هستید؟", reply_markup=reply_markup)

# نمایش پرسش 2
async def show_ghargah_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(g, callback_data=f"ghargah|{g}")] for g in ghargahs]
    keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="back_to_base")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.reply_text("📌 پرسش 2: قرارگاه انجام فعالیت را انتخاب کنید:", reply_markup=reply_markup)

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await show_base_question(update, context)

# هندلر دکمه‌ها
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data.split("|")

    if data[0] == "base":
        selected_base = data[1]
        context.user_data["base"] = selected_base
        await query.edit_message_text(text=f"✅ پایگاه انتخاب شد: {selected_base}")
        await show_ghargah_question(update, context)

    elif data[0] == "ghargah":
        selected_ghargah = data[1]
        context.user_data["ghargah"] = selected_ghargah
        await query.edit_message_text(text=f"✅ قرارگاه انتخاب شد: {selected_ghargah}")

        # فقط هشتگ‌ها بدون پیام اضافه
        final_message = (
            "#سپاه_ناحیه_مرکزی_رشت\n"
            "#حوزه_پنج_شهری_برادر\n\n"
            f"#پایگاه_{make_hashtag(context.user_data['base'])}\n"
            f"#قرارگاه_{make_hashtag(context.user_data['ghargah'])}"
        )

        keyboard = [[InlineKeyboardButton("✅ درست کردن هشتگ جدید", callback_data="restart")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.message.reply_text(final_message, reply_markup=reply_markup)

    elif data[0] == "back_to_base":
        await show_base_question(update, context)

    elif data[0] == "restart":
        context.user_data.clear()
        await show_base_question(update, context)

# اجرای ربات
app = ApplicationBuilder().token("8230292642:AAFnXQizkQdasIRPbamu3sjHFL6K3mpo_1I").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
