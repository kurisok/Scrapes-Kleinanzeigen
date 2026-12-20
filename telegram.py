import telebot
from config import *

bot = telebot.TeleBot(token)

def message_to_users(model, id_offer, titel, memory, akku, price, avg, url):
    for id_user in telgram_ids:
        bot.send_message(id_user, f"Model: {model}\nID: {id_offer}\nTitel: {titel}\n\nMemory: {memory}\nAkku {akku}\n\nPrice: {price}\nAVG: {avg}\nProfit: +{avg-price}\n\nLink: {url}")