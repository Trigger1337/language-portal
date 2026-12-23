from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
parts = []
def box(x,y,w,h,fill='#fff',stroke='#c4c4c4'):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}"/>')
def text(x,y,value,size=16,bold=False,color='#222'):
    parts.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{color}" font-weight="{"bold" if bold else "normal"}">{escape(value)}</text>')
def button(x,y,w,value):
    box(x,y,w,40,'#285d98','#285d98')
    text(x+12,y+25,value,15,False,'white')
def start(h,title):
    parts.clear()
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="{h}" viewBox="0 0 1060 {h}">')
    box(0,0,1060,h,'#f5f5f5','#f5f5f5')
    box(0,0,1060,65,'#285d98','#285d98')
    text(32,40,'Языковой портал',22,True,'white')
    text(700,39,'Главная      Курсы      Записаться',16,False,'white')
def stop(name,y):
    box(0,y,1060,108,'#e5e5e5','#ccc')
    text(32,y+26,'Языковой портал',16,True)
    text(32,y+50,'Адрес, телефон, электронная почта',15)
    (ROOT/name).write_text(''.join(parts)+'</svg>',encoding='utf-8')
start(800,'Главная')
box(32,90,996,172,'#e7eef8','#cbd9ea')
text(55,137,'Девиз школы',32,True)
text(55,175,'Краткое описание обучения',17)
button(55,197,285,'Записаться на бесплатный урок')
button(355,197,175,'Посмотреть курсы')
box(32,285,996,190)
text(55,322,'Преимущества',23,True)
for i,t in enumerate(['Опытные преподаватели','Удобное расписание','Прозрачная стоимость']):
    x=55+i*320
    box(x,343,300,108)
    text(x+12,377,t,17,True)
    text(x+12,411,'Описание преимущества',15)
box(32,496,996,169)
text(55,533,'Отзывы учеников',23,True)
text(55,565,'01 / 03')
text(55,593,'Текст отзыва / имя ученика')
button(55,609,83,'Назад')
button(148,609,100,'Вперед')
stop('home.svg',692)

start(1070,'Курсы')
text(32,117,'Курсы',32,True)
text(32,147,'Ориентировочная стоимость обучения',16)
box(32,170,996,320)
for i,t in enumerate(['Английский язык','Французский язык','Немецкий язык']):
    x=55+i*320
    box(x,193,300,275)
    box(x,193,300,125,'#ddd')
    text(x+95,258,'Изображение',16)
    text(x+12,350,t,18,True)
    text(x+12,379,'Характеристика',15)
    text(x+12,406,'от 5 600 ₽',17,True)
    button(x+12,420,150,'Пробный урок')
box(32,513,996,413)
text(55,550,'Калькулятор стоимости',23,True)
text(55,586,'Длительность урока')
box(55,596,460,37)
text(67,620,'60 минут')
text(535,586,'Количество занятий')
box(535,596,470,37)
text(545,620,'8')
box(55,656,950,130)
text(70,678,'Тариф',16,True)
for i,t in enumerate(['○ Выгодный','○ Комфортный','○ Усиленный']):
    text(70,708+i*29,t)
box(55,803,950,105,'#e7eef8')
text(72,835,'Примерная стоимость: 5 600 ₽',22,True)
button(72,852,285,'Записаться на бесплатный урок')
stop('courses.svg',962)

start(960,'Запись')
text(32,118,'Запись на бесплатный урок',32,True)
text(32,151,'Оставьте контактные данные и выберите язык.')
box(32,175,680,645)
text(55,210,'Что дальше?',23,True)
for i,t in enumerate(['1. Отправьте заявку','2. Менеджер уточнит детали','3. Пробный урок']):
    text(55,243+i*27,t)
for i,t in enumerate(['ФИО','Телефон','Электронная почта','Курс']):
    y=342+i*90
    text(55,y,t+' *',16)
    box(55,y+9,635,35)
    if i == 0: text(55,y+62,'Место для ошибки валидации',13,False,'#b12222')
text(55,709,'□ Согласие на обработку персональных данных *')
button(55,751,150,'Записаться')
stop('signup.svg',852)
