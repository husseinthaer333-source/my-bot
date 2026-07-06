import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ضع هنا التوكن الخاص ببوتك
API_TOKEN = '8935428119:AAH8pmgExe0eNOfzNnYrkiWWuno4-C6psTg'
bot = telebot.TeleBot(API_TOKEN)

# الاستجابة لأمر /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    
    # نص الترحيب شبيه بالصورة التي أرفقتها سابقاً
    welcome_text = (
        f"🌟 مرحباً بك {user_name} في متجرنا 🌟\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎬 حسابات جاهزة للتسليم الفوري\n"
        f"💵 سعر الحساب: 500 د.ع\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💰 رصيدك الحالي: 0 د.ع\n"
        f"🆔 الآي دي الخاص بك: {user_id}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👇 اختر الخدمة المناسبة من الأسفل:"
    )
    
    # إنشاء الأزرار الشفافة (Inline Keyboard)
    markup = InlineKeyboardMarkup()
    btn_buy = InlineKeyboardButton("🎬 شراء حساب Netflix", callback_data="buy_netflix")
    btn_charge = InlineKeyboardButton("💰 شحن رصيد", callback_data="charge_balance")
    btn_support = InlineKeyboardButton("🚨 الدعم الفني", callback_data="support")
    
    # إضافة الأزرار إلى القائمة
    markup.add(btn_buy)
    markup.add(btn_charge, btn_support) # يظهران بجانب بعضهما
    
    # إرسال الرسالة مع الأزرار
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# التعامل مع ضغطات الأزرار (Callback Queries)
@bot.callback_query_handler(func=lambda call: True)
def callback_listener(call):
    if call.data == "buy_netflix":
        bot.answer_callback_query(call.id, "عذراً، رصيدك الحالي غير كافٍ!", show_alert=True)
    elif call.data == "charge_balance":
        bot.send_message(call.message.chat.id, "لشحن رصيدك، يرجى التواصل مع الإدارة.")
    elif call.data == "support":
        bot.send_message(call.message.chat.id, "يمكنك مراسلة الدعم الفني هنا: @YourSupportUsername")

# تشغيل البوت بشكل مستمر للاستماع للرسائل
print("البوت يعمل الآن بنجاح...")
bot.infinity_polling()
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ضع هنا التوكن الخاص ببوتك
API_TOKEN = '8935428119:AAH8pmgExe0eNOfzNnYrkiWWuno4-C6psTg'
bot = telebot.TeleBot(API_TOKEN)

# الاستجابة لأمر /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    
    # نص الترحيب شبيه بالصورة التي أرفقتها سابقاً
    welcome_text = (
        f"🌟 مرحباً بك {user_name} في متجرنا 🌟\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎬 حسابات جاهزة للتسليم الفوري\n"
        f"💵 سعر الحساب: 500 د.ع\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💰 رصيدك الحالي: 0 د.ع\n"
        f"🆔 الآي دي الخاص بك: {user_id}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👇 اختر الخدمة المناسبة من الأسفل:"
    )
    
    # إنشاء الأزرار الشفافة (Inline Keyboard)
    markup = InlineKeyboardMarkup()
    btn_buy = InlineKeyboardButton("🎬 شراء حساب Netflix", callback_data="buy_netflix")
    btn_charge = InlineKeyboardButton("💰 شحن رصيد", callback_data="charge_balance")
    btn_support = InlineKeyboardButton("🚨 الدعم الفني", callback_data="support")
    
    # إضافة الأزرار إلى القائمة
    markup.add(btn_buy)
    markup.add(btn_charge, btn_support) # يظهران بجانب بعضهما
    
    # إرسال الرسالة مع الأزرار
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# التعامل مع ضغطات الأزرار (Callback Queries)
@bot.callback_query_handler(func=lambda call: True)
def callback_listener(call):
    if call.data == "buy_netflix":
        bot.answer_callback_query(call.id, "عذراً، رصيدك الحالي غير كافٍ!", show_alert=True)
    elif call.data == "charge_balance":
        bot.send_message(call.message.chat.id, "لشحن رصيدك، يرجى التواصل مع الإدارة.")
    elif call.data == "support":
        bot.send_message(call.message.chat.id, "يمكنك مراسلة الدعم الفني هنا: @YourSupportUsername")

# تشغيل البوت بشكل مستمر للاستماع للرسائل
print("البوت يعمل الآن بنجاح...")
bot.infinity_polling()
