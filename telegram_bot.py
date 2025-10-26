import logging
import subprocess  # For running external script like job_scraper.py
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext
import os

# Set up logging to track the bot's activity
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)
logger = logging.getLogger(__name__)

# Define the start command
async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text("Welcome! Type /start_scraping to begin the job search scraping.")

# Define the start_scraping command
async def start_scraping(update: Update, context: CallbackContext) -> None:
    # Ask the user for the job title keyword
    await update.message.reply_text("Please enter the job title keyword you want to search for:")

# Function to handle the user's input (job title keyword)
async def handle_keyword(update: Update, context: CallbackContext) -> None:
    job_title_input = update.message.text.lower()  # Get the input keyword
    await update.message.reply_text(f"Scraping job listings for '{job_title_input}'... Please wait.")

    # Run the job_scraper.py script with the user's input as the keyword
    # Save the Excel file with the keyword in the name
    output_file = f"filtered_job_listings_{job_title_input}.xlsx"
    subprocess.run(['python', 'job_scraper.py', job_title_input, output_file])

    # Send the Excel file once scraping is complete
    if os.path.exists(output_file):
        await update.message.reply_text(f"Scraping done! Here's the file for '{job_title_input}':")
        await update.message.reply_document(open(output_file, 'rb'))
        os.remove(output_file)  # Delete the file after sending
    else:
        await update.message.reply_text("Sorry, no job listings were found or there was an error.")

# Define the main function to set up the bot and the command handler
def main() -> None:
    # Replace 'YOUR_BOT_API_KEY' with your actual token
    application = Application.builder().token("8207804363:AAES8QAoCTp6aZ7hJEBrDuT7ltareJUs6l8").build()

    # Register the handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("start_scraping", start_scraping))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_keyword))

    # Start polling the bot for updates
    application.run_polling()

if __name__ == '__main__':
    main()
