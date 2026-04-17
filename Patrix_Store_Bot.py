import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8652801243:AAHWNO8iRArga28VIoqrA-TQ_FmCjUbuJcg"


CHANNEL_USERNAME = "Patrix_Store"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

async def is_subscribed(user_id: int, context: ContextTypes.DEFAULT_TYPE) -> bool:

    try:
 
        member = await context.bot.get_chat_member(chat_id=f"@{CHANNEL_USERNAME}", user_id=user_id)

        return member.status in ['member', 'administrator', 'creator']
    except Exception as e:

        logging.error(f"Error checking subscription for user {user_id}: {e}")
        return False

def get_main_keyboard():

    keyboard = [
        [InlineKeyboardButton("🌎 شدات ببجي العالمية 🌍", callback_data="btn_1"),
         InlineKeyboardButton("🇰🇷 شدات ببجي الكورية 🇰🇷", callback_data="btn_2")],
        [InlineKeyboardButton("👑 إشتراك برايم 👑", callback_data="btn_3"),
         InlineKeyboardButton("🌸 حزمة الإزدهار 🌸", callback_data="btn_4")],
        [InlineKeyboardButton("تأكيد الطلب", callback_data="btn_5"),
         InlineKeyboardButton("خدمة العملاء", callback_data="btn_6")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
 
    user_id = update.effective_user.id
    
    if not await is_subscribed(user_id, context):

        await update.message.reply_text(
            f"👋 أهلًا بك! هذا البوت حصري لمشتركي قناة @{CHANNEL_USERNAME}.\n"
            "يرجى الاشتراك في القناة ثم اضغط على /start مرة أخرى."
        )
        return

    await update.message.reply_text(
        "👋 مرحبًا بك! أنا البوت المساعد.\nاختر أحد الأزرار أدناه:",
        reply_markup=get_main_keyboard()
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
 
    query = update.callback_query
    await query.answer()  
    
    user_id = update.effective_user.id
 
    if not await is_subscribed(user_id, context):
        await query.edit_message_text(
            f"⚠️ عذرًا، هذا البوت حصري لمشتركي قناة @{CHANNEL_USERNAME} فقط.\n"
            "يرجى الاشتراك ثم حاول مرة أخرى."
        )
        return

   
    button_data = query.data

  
    reply_text = ""
    if button_data == "btn_1":
        reply_text =  """ ‏🎮 شحن سريع وآمن – خدمة 24/7
‏━━━━━━━━━━━━━━━
‏💠 60 UC
‏💰 تحويل: 8 دينار
‏📱 رصيد: 9 دينار
‏━━━━━━━━━━━━━━━
‏💠 325 UC
‏💰 تحويل: 40 دينار
‏📱 رصيد: 45 دينار
‏━━━━━━━━━━━━━━━
‏💠 660 UC
‏💰 تحويل: 80 دينار
‏📱 رصيد: 90 دينار
‏━━━━━━━━━━━━━━━
‏💠 1800 UC
‏💰 تحويل: 200 دينار
‏📱 رصيد: 225 دينار
‏━━━━━━━━━━━━━━━
‏💠 3850 UC
‏💰 تحويل: 400 دينار
‏📱 رصيد: 450 دينار
‏━━━━━━━━━━━━━━━
‏💠 8100 UC
‏💰 تحويل: 790 دينار
‏📱 رصيد: 890 دينار
‏━━━━━━━━━━━━━━━

‏🔥 ملاحظات:
‏✔️ التسليم فوري
‏✔️ دعم متواصل
‏✔️ طرق دفع متعددة
‏‏"""
    elif button_data == "btn_2":
        reply_text = "قريبآ.."
    elif button_data == "btn_3":
        reply_text = "قريبآ.."
    elif button_data == "btn_4":
        reply_text = "قريبآ.."
    elif button_data == "btn_5":
        reply_text = "لتأكيد الطلب يرجى التواصل مع أحد المشرفين     @ULx101     @So_so1906 "
    elif button_data == "btn_6":
        reply_text = " ‏نحن متجر باتريكس نسعى لتلبية جميع طلبات الزبائن يرجى التواصل مع أحد المشرفين للإبلاغ عن أي مشكلة     @ULx101     @So_so1906 "
    else:
        reply_text = "يرجى استخدام الأزرار فقط"

  
    await query.edit_message_text(
        f"{reply_text}\n",
        reply_markup=get_main_keyboard()
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
   
    user_id = update.effective_user.id
    user_message = update.message.text

   
    if not await is_subscribed(user_id, context):
        await update.message.reply_text(
            f"⚠️ هذا البوت حصري لمشتركي @CHANNEL_USERNAME. اشترك أولاً!"
        )
        return

   
    auto_reply = f"🤖 تلقيتُ رسالتك: '{user_message}'\n" \
                 f"شكرًا لتواصلك! هذه لوحة التحكم الرئيسية:"
    
    await update.message.reply_text(auto_reply, reply_markup=get_main_keyboard())


def main():
   
    application = Application.builder().token(BOT_TOKEN).build()

   
    application.add_handler(CommandHandler("start", start))  
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))  
    
    print("البوت يعمل الآن...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()