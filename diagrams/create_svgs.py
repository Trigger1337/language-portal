"""Создает редактируемые векторные диаграммы и прототипы без дополнительных библиотек."""
from pathlib import Path
from html import escape
ROOT = Path(__file__).resolve().parent.parent
parts = []
def svg(w,h,title):
    parts.clear()
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#fbfaf6"/><g font-family="Arial,sans-serif" fill="#172a2c">')
    text(w/2,36,title,23,anchor="middle",weight="bold")
def finish(path):
    (ROOT/path).write_text(''.join(parts)+'</g></svg>',encoding='utf-8')
def text(x,y,s,size=15,anchor="start",weight="normal",color="#172a2c"):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')
def rect(x,y,w,h,fill="white",stroke="#657469",r=8):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
def line(x1,y1,x2,y2,stroke="#657469",width=1.5):
    parts.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{stroke}" stroke-width="{width}" fill="none"/>')
def poly(points):
    parts.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in points)+'" stroke="#607970" stroke-width="1.4" fill="none"/>')
def actor(x,y,label):
    parts.append(f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#196658" stroke-width="2"/>')
    line(x,y+14,x,y+55,"#196658",2); line(x-27,y+30,x+27,y+30,"#196658",2);line(x,y+55,x-23,y+83,"#196658",2);line(x,y+55,x+23,y+83,"#196658",2)
    text(x,y+108,label,16,"middle","bold")
svg(1180,800,"Диаграмма прецедентов – школа «Языковой портал»")
rect(230,70,720,680,"#f1f5ee","#196658",10)
text(590,100,"Границы системы",16,"middle","bold")
cases=[
(375,165,"Выбрать курс"),(375,245,"Подать заявку"),(590,285,"Уточнить детали"),
(375,365,"Оплатить курс"),(590,410,"Проверить платежный документ"),(805,165,"Зачислить на курс"),
(805,245,"Вести учет слушателей и групп"),(805,515,"Разослать уведомления"),(590,615,"Выдать / получить сертификат"),(375,685,"Посещать занятия"),
(375,455,"Предоставить платежный документ")]
# Connections drawn first behind ovals
for i in [0,1,2,3,10]: line(137,180,cases[i][0],cases[i][1])
for i in [2,4,5,6,7,8]: line(1038,220,cases[i][0],cases[i][1])
for i in [7,8,9]: line(137,570,cases[i][0],cases[i][1])
actor(110,150,"Клиент");actor(1065,190,"Менеджер");actor(110,540,"Слушатель")
for x,y,label in cases:
    w=200 if len(label)<21 else 245
    parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="31" fill="white" stroke="#196658" stroke-width="1.5"/>')
    if len(label)>30:
        words=label.split();mid=len(words)//2
        text(x,y-3," ".join(words[:mid]),14,"middle");text(x,y+14," ".join(words[mid:]),14,"middle")
    else:text(x,y+5,label,14,"middle")
finish("diagrams/use-case.svg")

svg(1320,990,"Диаграмма классов – школа «Языковой портал»")
classes={
"Клиент":(40,100,230,["id: int","ФИО: string","телефон: string","email: string"],[]),
"Заявка":(340,100,260,["id: int","дата: date","согласие: bool","статус: string"],["подать()"]),
"Курс":(690,100,230,["id: string","название: string","базовая цена: decimal"],[]),
"Менеджер":(1040,100,240,["id: int","ФИО: string"],["уточнитьДетали()","зачислить()","отправитьПисьмо()"]),
"Оплата":(40,390,230,["id: int","сумма: decimal","документ: string","дата: date"],["проверить()"]),
"Зачисление":(340,390,260,["id: int","дата: date","статус: string"],[]),
"Группа":(690,390,230,["id: int","расписание: string","вместимость: int"],[]),
"Занятие":(1040,390,240,["id: int","дата: datetime","статус: string"],[]),
"Сертификат":(340,720,260,["id: int","дата выдачи: date"],[]),
"Уведомление":(850,720,250,["id: int","сообщение: string","дата отправки: datetime"],[])
}
heights={}
for k,(x,y,w,attrs,ops) in classes.items(): heights[k]=37+22*len(attrs)+15+(22*len(ops)+12 if ops else 0)
labels=[]
def connect(a,b,pts,la,lb):
    poly(pts)
    for (x,y),(nx,ny),label in [(pts[0],pts[1],la),(pts[-1],pts[-2],lb)]:
        dx,dy=nx-x,ny-y
        if abs(dx)>abs(dy):
            labels.append((x+(6 if dx>0 else -6),y-8,label,'start' if dx>0 else 'end'))
        else:
            labels.append((x+7,y+(15 if dy>0 else -6),label,'start'))
connect('Клиент','Заявка',[(270,160),(340,160)],'1','0..*')
connect('Заявка','Курс',[(600,160),(690,160)],'0..*','1')
connect('Менеджер','Заявка',[(1040,150),(980,150),(980,81),(470,81),(470,100)],'0..1','0..*')
connect('Заявка','Оплата',[(400,100+heights['Заявка']),(400,336),(160,336),(160,390)],'1','0..1')
connect('Заявка','Зачисление',[(500,100+heights['Заявка']),(500,390)],'1','0..1')
connect('Менеджер','Зачисление',[(1160,100+heights['Менеджер']),(1160,340),(560,340),(560,390)],'1','0..*')
connect('Курс','Группа',[(805,100+heights['Курс']),(805,390)],'1','0..*')
connect('Зачисление','Группа',[(600,455),(690,455)],'0..*','1')
connect('Группа','Занятие',[(920,455),(1040,455)],'1','0..*')
connect('Зачисление','Сертификат',[(470,390+heights['Зачисление']),(470,720)],'1','0..1')
connect('Занятие','Уведомление',[(1160,390+heights['Занятие']),(1160,670),(990,670),(990,720)],'1','0..*')
connect('Клиент','Уведомление',[(40,180),(20,180),(20,925),(970,925),(970,720+heights['Уведомление'])],'1','0..*')
for name,(x,y,w,attrs,ops) in classes.items():
    h=heights[name];rect(x,y,w,h,"white","#196658",4)
    rect(x,y,w,36,"#dbe8d9","#196658",4);text(x+w/2,y+24,name,18,"middle","bold")
    yy=y+58
    for a in attrs: text(x+13,yy,"+ "+a,15);yy+=22
    if ops:
        line(x,yy-10,x+w,yy-10)
        for o in ops:text(x+13,yy+9,"+ "+o,14);yy+=22
for x,y,label,anchor in labels: text(x,y,label,13,anchor)
finish("diagrams/classes.svg")

