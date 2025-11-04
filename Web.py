import gradio as gr
from CB import rates_CB

rates=rates_CB()
country=list(rates.keys())#отбираем коды стран

def convert(v, f, t): #перевод валют
    try:
        r_f=rates[f]#исходная валюта
        r_t=rates[t]#ковентируемая валюта
        converted=v*(r_f/r_t)
        return f"{v:.2f} {f} = {converted:.2f} {t}"
    except KeyError:
        return 'Выбрана неверная валюта'


output = gr.Textbox(label="Результат")#вывод
iface = gr.Interface(fn=convert,
    inputs=[gr.Number(label="Сумма", value=1),
        gr.Dropdown(choices=country, label="Из"),
        gr.Dropdown(choices=country, label="В")],#подписи
    outputs=output,
    title="Конвертер валют",#заголовок
    description="Курсы валют ЦБ РФ на https://cbr.ru/",#описание
    theme=gr.themes.Soft(primary_hue="pink", secondary_hue="rose"))#оформление

if __name__ == "__main__":
    iface.launch()