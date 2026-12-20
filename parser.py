import requests
from bs4 import BeautifulSoup

def protected_conection():
    session = requests.Session()  # Создаём сессию — она автоматически сохраняет и передаёт куки между запросами
    session.headers.update({  # Задаём заголовки по умолчанию для всех запросов в этой сессии
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",  # Представляемся браузером Chrome на Windows 10/11 (64-бит)
        "Accept-Language": "de-DE,de;q=0.9",  # Указываем немецкий язык как основной предпочтительный
        "DNT": "1",  # Передаём флаг Do Not Track («не отслеживать меня»)
        "Upgrade-Insecure-Requests": "1",  # Сообщаем серверу, что предпочитаем защищённое HTTPS-соединение
    })
    return session

# обработка и парсинг обявления
class offer:
    def __init__(self, url, session=protected_conection()):
        self.url = url
        response = session.get(url)
        self.soup = BeautifulSoup(response.text, 'lxml')



    #   Парсинг верхней части сайта

    # получить ссылки на фото
    # возвращает list из ссылок
    def get_img(self):
        foto_attributs = self.soup.find_all("img", attrs={"itemprop": "image"})
        links = [img['src'] for img in foto_attributs]
        return links

    # получить название обявления
    # возвращает str
    def get_title(self):
        title = self.soup.find("h1", id="viewad-title").get_text(strip=True)
        return title

    # получить цену обявления
    # возвращает str, ввиде цены или слово vb если нету цены
    # vb означает что в обявление возможен только торг без цены
    def get_price(self):
        price_text = self.soup.find("h2", id="viewad-price").get_text(strip=True)
        price = price_text.split()[0]
        return price

    # получить откуда продавец
    # возврашает str
    def get_location(self):
        location = self.soup.find("span", id="viewad-locality").get_text(strip=True)
        return location

    # получить от когда активно обявление
    # возврашает str
    def get_date(self):
        pass

    # получить сколько людей посмотрело обявление
    # возврашает int
    # (временно не работает)
    def get_viewad(self): #-------------------------
        viewad = self.soup.find("span", id="viewad-cntr-num").get_text(strip=True)
        return int(viewad)



    #   Парсинг середины

    # получить характеристики про товар
    # возврашает dict
    # возвращает в виде списка по типу {'Marke': 'Apple', 'Modell': 'iPhone 15 Pro', 'Farbe': 'Schwarz', 'Speicher (GB)': '128 GB', 'Zustand': 'Sehr Gut', 'Betriebssystem': 'iOS', 'Akkuzustand': 'Sehr gut (95 – 99%)', 'Displaygröße (Zoll)': '6,0 – 6,4"', 'Arbeitsspeicher (RAM)': '8 GB', 'SIM-Karten-Steckplätze': 'Single SIM'}
    def get_details(self):
        detail_soup = self.soup.find("div", id="viewad-details")
        details = {}
        for li in detail_soup.find_all("li"):
            details[li.contents[0].get_text(strip=True)] = li.contents[1].get_text(strip=True)
        return details

    # получить описание товара
    # возврашает str
    def get_description(self):
        description = self.soup.find("p", id="viewad-description-text").get_text(separator="\n",strip=True)
        return description



    #    Парсинг инфы о продавце

    # функция не для вызова пользователем
    def get_profile(self):
        soup_profile = self.soup.find("div", id="viewad-contact")
        return soup_profile

    # получить имя продавца
    # возврашает str
    def get_name(self):
        soup_profile = self.get_profile()
        name = soup_profile.find("span", class_="iconlist-text").find("a").get_text(strip=True)
        return name

    # получить очивки (награды) продавца
    # возврашает list
    # если очивок нету возвращает пустой список
    def get_achievement(self):
        soup_profile = self.get_profile()
        achievements = soup_profile.find_all("a", class_ = "userbadge-tag", target="_blank")
        return achievements

    # получить приватный ли продавец или это компания
    # возврашает Boolean, True если это приватный продавец и False если нет
    def get_seller_type(self):
        soup_profile = self.get_profile()
        seller_type = soup_profile.find_all("span", class_="userprofile-vip-details-text")[0].get_text(strip=True)
        return seller_type == "Privater Nutzer"

    # получить от когда продавец на площадке
    # возврашает str, xx.xx.xxxx
    def get_wenn(self):
        soup_profile = self.get_profile()
        wenn = soup_profile.find_all("span", class_="userprofile-vip-details-text")[-1].get_text(strip=True)
        wenn_datum = wenn.split()[-1]
        return wenn_datum



    #    Парсинг конца

    # получить айди товара на страничке товара
    # возврашает int
    def get_id(self):
        offer_div = self.soup.find("div", id="viewad-ad-id-box")
        offer_id = offer_div.find_all("li")[-1].get_text(strip=True)
        return int(offer_id)





#    обработка и парсинг обялвений

# парсит все обявления на страничке
# возварщает list
# List с инфой о карточке товара которая в дальшейшем используеться для парсинга через другие функции
def get_offers_carts(url, session=protected_conection()):
    response = session.get(url)
    soup = BeautifulSoup(response.text, 'lxml')
    offers_carts = soup.find_all("article", attrs={"data-adid": True})
    return offers_carts

# обработка карточек обявлений на страничке
class offer_page:
    def __init__(self, offer_cart):
        self.soup = offer_cart

    # получить название товара
    # возварщает str
    def get_title(self):
        title = self.soup.find("h3").get_text(strip=True)
        return title

    # получить ссылку на товар
    # возварщает str
    def get_url(self):
        url = self.soup.find("a").get("href")
        return f"https://www.kleinanzeigen.de{url}"

    # получить цену обявления
    # возвращает str, ввиде цены или слово vb если нету цены
    # vb означает что в обявление возможен только торг без цены
    def get_price(self):
        price_text = self.soup.find("div", class_="flex").find("p").get_text(strip=True)
        price = price_text.split()[0]
        return price

    # получить айди товара на страничке товара
    # возврашает int
    def get_id(self):
        id = self.soup.get("data-adid")
        return int(id)

# получить ссылку на следующую страничку сайта
# возвращает str, или False если это последняя страничка
def get_next(url, session=protected_conection()):
    response = session.get(url)
    soup = BeautifulSoup(response.text, 'lxml')
    url_soup = soup.find("div", id="pagination-container").find(attrs={"title": "Nächste"})
    if url_soup is None:
        return False
    url = f"https://www.kleinanzeigen.de{url_soup.get("href") or url_soup.get("data-url")}"
    return url


# получить байты на изображение по ссылке а так же скачать его на компютер если указан путь скачивание и флаг save=True
# возвращает str, а так же скачивает изображение если поставить флаг
def get_img_byte(url, name_file=None, save=False, session=protected_conection()):
    response = session.get(url)
    if save:
        with open(name_file, "wb") as r:
            r.write(response.content)
    return response.content