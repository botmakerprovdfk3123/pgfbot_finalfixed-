import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
from reportlab.lib.pagesizes import landscape, inch
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors

BOT_TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("""Send the artist name, painting title, and price in format:
Name | Title | Price (e.g. John Doe | Sunset | 200 EUR)
""")

Name | Title | Price (e.g. John Doe | Sunset | 200 EUR)")

async def generate_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    text = update.message.text
    try:
        name, title, price = [x.strip() for x in text.split("|")]
    except ValueError:
    await update.message.reply_text("""Send the artist name, painting title, and price in format:
Name | Title | Price (e.g. John Doe | Sunset | 200 EUR)
""")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), generate_pdf))
    app.run_polling()

if __name__ == "__main__":
    main()