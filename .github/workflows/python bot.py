import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# جلب التوكن من متغير البيئة
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN غير موجود في متغيرات البيئة!")

# --- الأوامر ---
async def ابدأ(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat
    await update.message.reply_text(
        f"👤 آيدي المستخدم: {user.id}\n"
        f"💬 آيدي الدردشة: {chat.id}\n"
        f"📛 اسم المستخدم: @{user.username if user.username else 'لا يوجد'}"
    )

async def ايدي(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🆔 آيديك: {update.effective_user.id}"
    )

async def مساعدة(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 أوامر البوت:\n"
        "/ابدأ - عرض آيدي المستخدم والدردشة\n"
        "/ايدي - عرض آيديك فقط\n"
        "/مساعدة - عرض الأوامر"
    )

# --- تشغيل البوت ---
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("ابدأ", ابدأ))
    app.add_handler(CommandHandler("ايدي", ايدي))
    app.add_handler(CommandHandler("مساعدة", مساعدة))
    print("✅ البوت يعمل الآن...")
    app.run_polling()

if __name__ == "__main__":
    main()