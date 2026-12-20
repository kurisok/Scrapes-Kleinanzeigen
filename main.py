from parser import offer, offer_page, get_next, get_img_byte
import time
from telegram import message_to_users
from datetime import datetime
from config import models_, profit, logging, skip_on
from sqlit import database
from ai import ai_analys


def add_seit_to_db(seit_url):
    logging.info(f"Начал парсинг объявлений на страничке: {seit_url}")
    while True:
        try:
            items = get_offers_carts(seit_url)
            logging.debug(f"Парсинг объявлений на страничке: {seit_url}")
            break
        except Exception:
            logging.exception(f"Парсинг объявлений на страничке: {seit_url}")
            time.sleep(8.88)

    db = database()
    skip_num = 0
    for item in items:
        item = offer_page(item)

        id = item.get_id()

        existing = db.get_info_db(id)
        if existing is not None:
            logging.info(f"-ID:{id}-Пропуск объявления: ID {id}")
            skip_num += 1
            continue
        else:
            logging.info(f"-ID:{id}-Парсинг объявления: ID {id}")
        if skip_num == 15 and skip_on == True:
            break

        url = item.get_url()
        title = item.get_title()


        while True:
            try:
                offer_item = offer(url)
                logging.debug(f"-ID:{id}-Парсинг объявления странички: {url}")
                break
            except Exception:
                logging.exception(f"-ID:{id}-Парсинг объявлений на страничке: {url}")
                time.sleep(9.99)

        price = offer_item.get_price().replace(".", "")

        description = offer_item.get_description()

        details = offer_item.get_details()
        model = details["Modell"] if "Modell" in details else None
        memory = details["Speicher (GB)"] if "Speicher (GB)" in details else None
        status = details["Zustand"] if "Zustand" in details else None
        akku = details["Akkuzustand"] if "Akkuzustand" in details else None

        try:
            price = int(price)
            if price <= 20:
                status = "False"
        except:
            status = "False"

        if not model or not memory or not akku or not status:
            status = "False"
        elif "suche" in description.lower().replace(",", "").replace(".", "").split() or "suche" in title.lower().replace(",", "").replace(".", "").split():
            status = "False"
        elif "defkt" in description.lower().replace(",", "").replace(".", "").split() or "defekt" in title.lower().replace(",", "").replace(".", "").split():
            status = "False"
        elif f"{model.split()[0]}-{model.split()[1]}".lower() not in models_:
            model = None
            status = "False"
        elif status == "Defekt":
            status = "False"
        logging.debug(f"-ID:{id}-За парсен: PRICE: {price}, DETAILS: {details}, RESULTAT: {status}")

        if status != "False":
            if memory == "8 GB":
                memory = "128 GB"
            try:
                avg = int(db.get_avg_price(model, memory, akku))
                logging.info(f"-ID:{id}- AVG: {avg}, PRICE: {price}")
                if price < avg:
                    logging.info(f"-ID:{id}- проверка через ИИ")
                    imgs_url = offer_item.get_img()

                    bytes_imgs = []

                    for img_url in imgs_url:
                        logging.debug(f"-ID:{id}-Получение БАЙТОВ фоток для ИИшки: {img_url}")
                        while True:
                            try:
                                bytes_imgs.append(get_img_byte(img_url))
                                logging.debug(f"-ID:{id}-Парсинг фото: {img_url}")
                                break
                            except Exception:
                                logging.exception(f"-ID:{id}-Парсинг фото: {img_url}")
                                time.sleep(9.99)

                    resultat_ai = ai_analys(f"Model: {model}\nDescription:\n{description}", bytes_imgs)
                    del bytes_imgs
                    logging.info(f"-ID:{id}-Результат ИИшки: {resultat_ai}")

                    if resultat_ai.lower() == "true":
                        if price < avg-profit:
                            logging.info(f"-ID:{id}-Объявление выгодное")
                            message_to_users(model, id, title, memory, akku, price, avg, url)
                            # model, id_offer, titel, price, avg, url = sms
                    elif resultat_ai.lower() == "false":
                        status = "False"
                    else:
                        status = "AI-ERROR"
            except Exception:
                logging.exception(f"-ID:{id}-")


        db.add_to_db(id, url, title, price, model, memory, akku, status)

    db.close()
    logging.info(f"Закончил парсинг объявлений на страничке: {seit_url}")





def get_page_list(url):
    urls = [url]
    while True:
        try:
            got_url = get_next(urls[-1])
            if not got_url:
                break
            urls.append(got_url)
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(7.77)
    return urls





def parsing():
    for model in models_:
        seit = f"https://www.kleinanzeigen.de/s-handy-telekom/hamburg/anbieter:privat/anzeige:angebote/{model}/{seit_url}"
        urls = get_page_list(seit)
        for url in urls:
            add_seit_to_db(url)



def main():
    while True:
        logging.info(f"Парсинг Начался!")

        parsing()

        logging.info(f"Парсинг закончился!")

        time.sleep(60*30)



def creat_db():
    a = database()
    a.creat_db()
    a.close()



if __name__ == "__main__":
    creat_db()
    main()