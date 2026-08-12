import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

URF_ODAT_SAVOLLARI = [
    {
        "q": "1. Bola tug‘ilganda uning beshikka yotqizilishi munosabati bilan o‘tkaziladigan marosim qanday nomlanadi?",
        "opts": ["Sunnat to‘yi", "Muchal to‘yi", "Aqiyqa marosimi", "Beshik to‘yi"],
        "ans": 3
    },
    {
        "q": "2. Kelin yangi xonadonga kelganda kuyovning ota-onasi va yaqinlariga ta’zim qilib, salom berishi nima deyiladi?",
        "opts": ["Fotiha to‘yi", "Yuz ochdi", "Kelin salom", "Gap-gashat"],
        "ans": 2 
    },
    {
        "q": "3. O‘zbek xalqida qo‘ni-qo‘shni yoki mahalla ahli bilan birgalikda, ixtiyoriy ravishda hasharlashib qilinadigan ommaviy ish qanday ataladi?",
        "opts": ["Ma’raka", "Ziyofat", "Ko‘pkarilar", "Hashar"],
        "ans": 3
    },
    {
        "q": "4. Navro‘z bayramida tayyorlanadigan, bug‘doy nihollaridan pishiriladigan eng mashhur milliy taom qaysi?",
        "opts": ["Halim", "Sumalak", "Ko‘k somsa", "Palov"],
        "ans": 1 
    },
    {
        "q": "5. Qiz uzatishdan oldin yigit va qiz tomonning roziligini rasmiylashtirish maqsadida o‘tkaziladigan marosim qanday nomlanadi?",
        "opts": ["Nikoh kechasi", "Qizlar bazmi", "Fotiha to‘yi (Non sindirish)", "Kuyov navkar"],
        "ans": 2 
    },
    {
        "q": "6. Kelin tushgan xonadonda to‘ydan bir necha kun o‘tgach, kelinning ota-onasi kuyov va uning yaqinlarini mehmonga taklif qilishi qanday ataladi?",
        "opts": ["Challahonlik", "Kuyov chaqirdi (Kuyov salom)", "Quva-quva", "Gap yeyish"],
        "ans": 1 
    },
    {
        "q": "7. Inson hayotida har 12 yilda bir marta nishonlanadigan va yosh davrining almashinishini anglatuvchi an’anaviy marosim qaysi?",
        "opts": ["Aqiyqa", "Payg‘ambar yoshi", "Muchal to‘yi", "Beshik to‘yi"],
        "ans": 2 
    },
    {
        "q": "8. To‘ydan oldin kelinning dugonalari va yaqinlari bilan xayrlashish maqsadida o‘tkaziladigan ayollar davrasi qanday nomlanadi?",
        "opts": ["Qizlar bazmi", "Kelin salom", "Andisha marosimi", "Chorshanba oqligi"],
        "ans": 0
    },
    {
        "q": "9. Chaqaloqning ilk bor sochi olinishi munosabati bilan yoki u tug‘ilganda qo‘y so‘yib o‘tkaziladigan diniy-milliy marosim qanday ataladi?",
        "opts": ["Sunnat to‘yi", "Beshik to‘yi", "Ism qo‘yish", "Aqiyqa"],
        "ans": 3 
    },
    {
        "q": "10. Do‘stlar, tengdoshlar yoki kasbdoshlarning navbat bilan yig‘ilib, suhbat qurishi va taomlanishi qanday nomlanadi?",
        "opts": ["Hashar", "Ma’raka", "Gap (Gap-gashat)", "Sayil"],
        "ans": 2
    },
    {
        "q": "11. Kelin kuyovning uyiga birinchi marta qadam qo‘yganda, uning poyiga nima to‘shaladi?",
        "opts": ["Poyandoz", "Gilam", "Ko‘rpacha", "Dasturxon"],
        "ans": 0 
    },
    {
        "q": "12. O‘zbeklarda yoshi ulug‘ insonlar (masalan, 63 yoshga to‘lganda) qanday muborak yoshni nishonlash urf-odatiga ega?",
        "opts": ["Nuroniylik yoshi", "Tabarruk yosh", "Payg‘ambar yoshi", "Keksalik to‘yi"],
        "ans": 2
    },
    {
        "q": "13. To‘ydan keyin kelinning sepini kuyovning yaqinlariga ko‘rsatish va unga baho berish marosimi qanday ataladi?",
        "opts": ["Kelin salom", "Yuz ochdi", "Chilla qochdi", "Sep yoydi (Kelin ko‘rdi)"],
        "ans": 3 
    },
    {
        "q": "14. Chaqaloq tug‘ilganidan keyingi dastlabki qirq kunlik davr xalq orasida nima deb ataladi?",
        "opts": ["Go‘daklik davri", "Chilla davri", "Emizish davri", "Parvarish davri"],
        "ans": 1 
    },
    {
        "q": "15. To‘y boshlanishidan oldin yoki ertalab mahalla ahliga taqdim etiladigan ommaviy taom berish marosimi qanday nomlanadi?",
        "opts": ["Fotiha oshi", "Hashar oshi", "Nahor gi oshi (To‘y oshi)", "Sabzi tog‘rar"],
        "ans": 2 
    },
    {
        "q": "16. O‘zbek xalqida to‘y va sayillarda chavandozlar o‘rtasida ot chopib, uloqni qo‘lga kiritish uchun o‘tkaziladigan milliy o‘yin qaysi?",
        "opts": ["Kurash", "Ko‘pkari (Uloq)", "Arqon tortish", "Chovgan"],
        "ans": 1 
    },
    {
        "q": "17. Nikoh to‘yidan bir kun oldin kuyov jo‘ralar va qarindoshlar yig‘ilib, to‘y uchun sabzavotlarni tozalash marosimi qanday ataladi?",
        "opts": ["Go‘sht maydalar", "Oshpazlik kuni", "Sabzi to‘g‘rar", "Non yopar"],
        "ans": 2 
    },
    {
        "q": "18. Kelin yangi xonadonga kelgandan so‘ng, chillasi davrida (yoki undan keyin) kuyovning ota-onasi kelinning ota-onasi uyiga mehmondorchilikka borishi nima deyiladi?",
        "opts": ["Chilla qochdi", "Quvlashmachoq", "Qudachaqirdi", "Yuz ko‘rdi"],
        "ans": 0 
    },
    {
        "q": "19. Yosh bolali oilalarda bola tezroq yurib ketsin degan niyatda oyoqlariga ip bog‘lab, uni kesish marosimi qanday nomlanadi?",
        "opts": ["Qadam bosish", "Chilburon", "Tushov kesish", "Ip uzdi"],
        "ans": 2  
    },
    {
        "q": "20. O‘zbek xonadonlariga aziz mehmon kelganda, uni kutib olishda ko‘rsatiladigan eng birinchi hurmat belgisi nima?",
        "opts": ["Sovg‘a ulashish", "Qo‘lga suv quyish va dasturxonga taklif qilish", "Qo‘shiq kuylash", "To‘n kiygizish"],
        "ans": 1 
    }
]
MAQOL_SAVOLLARI = [
    {
        "q": "1. Maqolni toʻldiring: \"Mehnat, mehnatning tagi — ...\"",
        "opts": ["Boylik", "Baxt", "Rohat", "Azob"],
        "ans": 2 
    },
    {
        "q": "2. Maqolni toʻldiring: \"Dono bilsa ham soʻrar, nodon bilmasa ham ...\"",
        "opts": ["Toʻxtar", "Soʻrar", "Kular", "Gapirar"],
        "ans": 3 
    },
    {
        "q": "3. Maqolni toʻldiring: \"Ona yurting — ...\"",
        "opts": ["Oltin beshiging", "Baxt eshigi", "Katta uying", "Goʻzal joying"],
        "ans": 0
    },
    {
        "q": "4. Maqolni toʻldiring: \"Yaxshi topib gapirar, yomon — ...\"",
        "opts": ["Kulib gapirar", "Qopib gapirar", "Qochib gapirar", "Baqirib gapirar"],
        "ans": 1 
    },
    {
        "q": "5. Maqolni toʻldiring: \"Ilm aql chirogʻi, odob — ...\"",
        "opts": ["Koʻzgusi", "Qanoti", "Husni", "Baxti"],
        "ans": 2
    },
    {
        "q": "6. Maqolni toʻldiring: \"Yetti oʻlchab, ...\"",
        "opts": ["Ikki kes", "Bir kes", "Tez kes", "Toʻgʻri kes"],
        "ans": 1
    },
    {
        "q": "7. Maqolni toʻldiring: \"Doʻst achitib gapirar, dushman — ...\"",
        "opts": ["Maqtab", "Aldab", "Kuldirib", "Yashirib"],
        "ans": 2
    },
    {
        "q": "8. Maqolni toʻldiring: \"Birlashgan oʻzar, birlashmagan — ...\"",
        "opts": ["Sinardi", "Toʻzar", "Yutar", "Qolar"],
        "ans": 1
    },
    {
        "q": "9. Maqolni toʻldiring: \"Kattaga hurmatda boʻl, kichikka — ...\"",
        "opts": ["Izzatda", "Xizmatda", "Suhbatda", "Ragʻbatda"],
        "ans": 0
    },
    {
        "q": "10. Maqolni toʻldiring: \"Til bilgan — ...\"",
        "opts": ["Yoʻl bilar", "Koʻp bilar", "El bilar", "Sir bilar"],
        "ans": 2
    },
    {
        "q": "11. Maqolni toʻldiring: \"Bugungi ishni ... qoʻyma.\"",
        "opts": ["Indinga", "Ertaga", "Kechga", "Keyinga"],
        "ans": 1 
    },
    {
        "q": "12. Maqolni toʻldiring: \"Er yigitga ... hunar ham oz.\"",
        "opts": ["Oltmish", "Ellik", "Yetmish", "Oʻttiz"],
        "ans": 2 
    },
    {
        "q": "13. Maqolni toʻldiring: \"Oz soʻz — soz soʻz, koʻp soʻz — ...\"",
        "opts": ["Boʻz soʻz", "Bevaqt soʻz", "Yomon soʻz", "Quruq soʻz"],
        "ans": 0 
    },
    {
        "q": "14. Maqolni toʻldiring: \"Oz-ozdan oʻrganib ... boʻlur.\"",
        "opts": ["Dono", "Boy", "Olim", "Ustoz"],
        "ans": 2
    },
    {
        "q": "15. Maqolni toʻldiring: \"Sinalmagan otning ... oʻtma.\"",
        "opts": ["Oldidan", "Yonidan", "Ortidan", "Ustidan"],
        "ans": 2 
    },
    {
        "q": "16. Maqolni toʻldiring: \"Toʻgʻri gap tuqqaningga ...\"",
        "opts": ["Yoqar", "Yoqmas", "Kelishmas", "Toʻgʻri kelmas"],
        "ans": 1
    },
    {
        "q": "17. Maqolni toʻldiring: \"Hunardan baxt unar, hunarsizning barmogʻi ...\"",
        "opts": ["Qunar", "Qonar", "Shunar", "Unar"],
        "ans": 2 
    },
    {
        "q": "18. Maqolni toʻldiring: \"Yolgʻonchining rost gapi ham ... oʻtadi.\"",
        "opts": ["Xatoga", "Yolgʻonga", "Zayanga", "Shubhaga"],
        "ans": 1 
    },
    {
        "q": "19. Maqolni toʻldiring: \"Kitob koʻrmagan kalla — giyoh unmagan ...\"",
        "opts": ["Dala", "Qoya", "Choʻl", "Dalla"],
        "ans": 3  
    },
    {
        "q": "20. Maqolni toʻldiring: \"Vatan gadosi — ... gadosi.\"",
        "opts": ["Non", "Kafan", "Uy", "Baxt"],
        "ans": 1
    }
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    
    welcome_text = (
        f"Assalomu alaykum, {user.first_name}! 👋\n\n"
        "O'zbek milliy qadriyatlari va maqollari bo'yicha **Viktorina boti**ga xush kelibsiz! 🇺🇿\n\n"
        "Qaysi yo'nalishda bilimlaringizni sinab ko'rmoqchisiz? Qayd etilgan bo'limlardan birini tanlang:"
    )
    
    keyboard = [
        [InlineKeyboardButton("🎭 O'zbek milliy urf-odatlari", callback_data="category_urf")],
        [InlineKeyboardButton("📖 O'zbek maqollari", callback_data="category_maqol")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.message:
        await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        await update.callback_query.edit_message_text(welcome_text, reply_markup=reply_markup, parse_mode="Markdown")

async def show_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    category = context.user_data.get('category')
    q_index = context.user_data.get('current_index', 0)
    
    questions = URF_ODAT_SAVOLLARI if category == "urf" else MAQOL_SAVOLLARI
    if q_index >= len(questions):
        score = context.user_data.get('score', 0)
        total = len(questions)
        category_name = "O'zbek milliy urf-odatlari" if category == "urf" else "O'zbek maqollari"
        
        final_text = (
            f"🎉 **Viktorina yakunlandi!**\n\n"
            f"📌 Bo'lim: **{category_name}**\n"
            f"🏆 Sizning natijangiz: **{score} / {total} ball**\n\n"
        )
        
        if score == total:
            final_text += "Ajoyib! Siz barcha savollarga to'g'ri javob berdingiz! 🥇"
        elif score >= total // 2:
            final_text += "Yaxshi natija! Bilimingiz yuqori darajada. 👍"
        else:
            final_text += "Ko'proq o'rganishni tavsiya etamiz. Yana urinib ko'ring! 📚"
            
        keyboard = [[InlineKeyboardButton("🔙 Bosh menyuga qaytish", callback_data="main_menu")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text=final_text, reply_markup=reply_markup, parse_mode="Markdown")
        return

    q_data = questions[q_index]
    keyboard = []
    
    for idx, opt in enumerate(q_data["opts"]):
        keyboard.append([InlineKeyboardButton(opt, callback_data=f"ans_{idx}")])
        
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = f"{q_data['q']}"
    
    await query.edit_message_text(text=text, reply_markup=reply_markup)

async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "main_menu":
        await start(update, context)
        return

    if data in ["category_urf", "category_maqol"]:
        context.user_data['category'] = "urf" if data == "category_urf" else "maqol"
        context.user_data['score'] = 0
        context.user_data['current_index'] = 0
        await show_question(update, context)
        return

    if data.startswith("ans_"):
        selected_idx = int(data.split("_")[1])
        category = context.user_data.get('category')
        q_index = context.user_data.get('current_index', 0)
        
        questions = URF_ODAT_SAVOLLARI if category == "urf" else MAQOL_SAVOLLARI
        q_data = questions[q_index]

        if selected_idx == q_data["ans"]:
            context.user_data['score'] += 1
            feedback = "✅ **To'g'ri javob!**"
        else:
            correct_opt = q_data["opts"][q_data["ans"]]
            feedback = f"❌ **Noto'g'ri javob!** (Ball berilmadi)\n\nTo'g'ri javob: *{correct_opt}*"

        context.user_data['current_index'] += 1
        
        keyboard = [[InlineKeyboardButton("Keyingi savol ➡️", callback_data="next_q")]]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(text=feedback, reply_markup=reply_markup, parse_mode="Markdown")
        return

    if data == "next_q":
        await show_question(update, context)
        return

def main():
    TOKEN = "8979760139:AAE3EMtMBkmdz2Sd5ACaiBwfu987CiUUuqM"

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(handle_buttons))

    print("Bot muvaffaqiyatli ishga tushdi...")
    application.run_polling()

if __name__ == "__main__":
    main()