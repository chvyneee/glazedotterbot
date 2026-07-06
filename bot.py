import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# This pulls your secret Telegram Token safely from Render's settings
BOT_TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

# 1. Triggered automatically when the user clicks the "Start" button
@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Create the button container
    markup = InlineKeyboardMarkup()

    # Create interactive buttons
    button1 = InlineKeyboardButton("yes ofc princess", callback_data="yesWhy")
    button2 = InlineKeyboardButton("no im too busy now", callback_data="noWhy")
    
    # Add buttons to the container
    markup.add(button1, button2)

    # The first message the user sees before they type anything manually
    welcome_text = (
        """hello love :) remember when you told me to start a passion project...?
        yep well here it is :p i honestly have no idea what im doing here and honestly i just hope this bot works right...
        
        to start off, would you like to find out why i created this bot/why it has the name it has?"""
    )
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# 2. Listen for button clicks
@bot.callback_query_handler(func=lambda call: True)
def callback_listener(call):
    if call.data == "yesWhy":
        bot.send_message(call.message.chat.id, """great! well let me tell you!
        
        yknow i wanted to make you a ns care package and all but i didnt have the time to make it all nice and cute right... i was going to include a few letters in there you could open when youre feeling a certain way. i didnt have the time to write those letters, we were together 24/7 LOL.
        and well you said i needed a passion project so here it is! i am no coding expert so like i said... hopefully it works right. anyway. i hope you know how much i love you to put myself through CODING HOLY FAWK.""")
    elif call.data == "noWhy":
        bot.send_message(call.message.chat.id, """oh ok... come back later then!
        
        LOL joke im telling you anyway you have no choice.
        
        yknow i wanted to make you a ns care package and all but i didnt have the time to make it all nice and cute right... i was going to include a few letters in there you could open when youre feeling a certain way. i didnt have the time to write those letters, we were together 24/7 LOL.
        and well you said i needed a passion project so here it is! i am no coding expert so like i said... hopefully it works right. anyway. i hope you know how much i love you to put myself through CODING HOLY FAWK.""")
    
    # Stop the loading spinner on the user's screen
    bot.answer_callback_query(call.id)

# Start the bot
if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
