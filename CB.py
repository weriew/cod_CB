from re import findall
from bs4 import BeautifulSoup
import requests

def rates_CB():#курсы валют
    url='https://cbr.ru/currency_base/daily/'#сайт ЦБ
    response=requests.get(url)
    if response.status_code != 200:
        raise Exception('Не удалось загрузить данные с ЦБ РФ')#проверка работы севера
    soup=BeautifulSoup(response.text, "html.parser")
    table=soup.find('table', class_ = 'data')#таблица с валютами
    rates={}#список валют

    for i in table.find_all('tr')[1:]:#все строки таблицы с валютами
        ct=i.find_all('td')#все столбцы
        ccode=ct[1].text.strip()#код валюты, без лишних знаков
        nom=int(ct[2].text.strip())#номинал валюты, без лишних знаков
        value=float(ct[4].text.strip().replace(',', '.'))#значение курса в рублях
        rates[ccode]=value/nom
    rates['RUB']=1.0 #добавляем рубль
    return rates  #готовый список валют с их курсом