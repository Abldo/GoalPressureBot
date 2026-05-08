from telegram import Update
from telegram.ext import Application, CommandHandler
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context):
    await update.message.reply_text("🚀 GoalPressureBot iniciado com sucesso! Use /help para ver os comandos disponíveis.")

async def help_command(update: Update, context):
    await update.message.reply_text("Comandos disponíveis:\n/start - Iniciar o bot\n/help - Ver ajuda\n/goal - Simular pressão de gol")

async def goal(update: Update, context):
    await update.message.reply_text("⚽ Pressão de gol ativada! Vamos marcar!")

def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("goal", goal))

    application.run_polling()

if __name__ == "__main__":
    main()