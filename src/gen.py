import json,html,urllib.parse as u,numpy as np
from PIL import Image,ImageOps
B='https://almohandesautomation.tech/';MAP='https://maps.app.goo.gl/CLeG4JR8ZZm9oE6KA'
# images
if 0: s=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/c3756ef2-image.jpg')).convert('RGB');s=s.crop((0,380,s.width,s.height-60));s.thumbnail((1000,1200));s.save('dist/shop.jpg',quality=78,optimize=True)
src=Image.open('/mnt/user-data/uploads/67b012b0-image.png').convert('RGB').crop((0,664,1290,757));a=np.array(src).astype(float);al=np.clip((a[...,0]-a[...,2]-60)/90,0,1)
xs=np.where((al>.5).any(0))[0];ys=np.where((al>.5).any(1))[0];al=al[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
L=np.zeros(al.shape+(4,),'uint8');L[...,:3]=(255,193,32);L[...,3]=(al*255).astype('uint8');lg=Image.fromarray(L);pass


T={
'ar':dict(f='index.html',path='',dir='rtl',name='عربي',
 title='المهندس Al Mohandes | صيانة موبايل في مدينة نصر',
 desc='محل المهندس لصيانة الموبايل والتابلت في مدينة نصر: تغيير شاشات وبطاريات وصيانة بوردة. تكنولوجي مول، شارع مكرم عبيد، محل 201. ت 01099188477',
 h1='صيانة موبايل في مدينة نصر',lead='محمد مصطفى بيصلح جهازك بإيده في تكنولوجي مول، شارع مكرم عبيد. شاشات وبطاريات وبوردة، لكل الأنواع.',
 wa='ابعت على واتساب',call='اتصل',dirb='افتح المكان على الخريطة',alt='محمد مصطفى بيصلح بوردة تحت الميكروسكوب في محل المهندس',
 ask='جهازك فيه إيه؟',askp='اختار الجهاز والعطل، والرسالة تتكتب لوحدها على الواتساب.',dev='الجهاز',prob='العطل',
 devs=['آيفون','سامسونج','أوبو','شاومي','هواوي','آيباد أو تابلت','نوع تاني'],
 probs=['الشاشة مكسورة','البطارية بتخلص بسرعة','مش بيشحن','وقع في المية','مش بيفتح','الكاميرا','الصوت أو المايك','مشكلة سوفت وير'],
 msg='السلام عليكم، عندي {d} والمشكلة: {p}. ممكن أعرف التفاصيل؟',send='ابعت الرسالة دي',
 sh='اللي بنصلحه',sv=[('تغيير شاشات','آيفون وسامسونج وكل الأنواع، لو مكسورة أو فيها خطوط أو اللمس مش شغال.'),('تغيير بطاريات','لو الشحن بيطير أو الجهاز بيفصل فجأة.'),('صيانة بوردة','أعطال الهاردوير الدقيقة تحت الميكروسكوب.'),('سوكت الشحن','لو الكابل بيلعب أو الجهاز مش بيشحن.'),('ضهر الموبايل','تغيير الضهر المكسور.'),('إصلاح الكاميرا','صورة مهزوزة أو كاميرا مش بتفتح.'),('آيباد وتابلت','شاشات وبطاريات وشحن.'),('سوفت وير','جهاز بيعلق أو واقف على اللوجو.'),('إكسسوارات','شواحن وكابلات وجرابات في المحل.')],
 th='قبل ما تيجي',tips=[('وقع في المية؟','اقفله على طول وما تحطوش في الشاحن، وهاته بسرعة. الرز مش بيصلحه.'),('البطارية منفوخة؟','اقفل الجهاز وما تضغطش عليه وما تشحنوش.'),('الشاشة اتكسرت؟','لو اللمس لسه شغال، خد نسخة من صورك وأرقامك دلوقتي.')],
 fh='أسئلة بتتسأل كتير',faq=[('فين محل المهندس لصيانة الموبايلات؟','في تكنولوجي مول، شارع مكرم عبيد، مدينة نصر، القاهرة. الدور الأول بعد الأرضي، محل 201، بجوار السراج مول.'),('مواعيد الشغل إيه؟','كل يوم من 12 الظهر لحد 11 بالليل، والجمعة من 2 الظهر لحد 11 بالليل.'),('بكام تغيير الشاشة أو البطارية؟','السعر حسب الموديل. ابعت نوع الجهاز على الواتساب 01116437366 ونقولك.'),('بتصلحوا أنواع إيه؟','آيفون وآيباد وسامسونج وأوبو وشاومي وهواوي وباقي الأنواع.'),('لازم أحجز قبل ما آجي؟','لأ، تعالى في مواعيد الشغل. ولو بعت الموديل قبلها على الواتساب يبقى أحسن.'),('الدفع إزاي؟','في المحل عند الاستلام.')],
 vh='تعالى المحل',addr=['تكنولوجي مول، شارع مكرم عبيد','مدينة نصر، القاهرة','الدور الأول بعد الأرضي، محل 201','بجوار السراج مول'],vp='اطلع السلم، هتلاقي محل 201 واليافطة الحمرا قدامك.',shopalt='واجهة محل المهندس لصيانة الموبايل، محل 201 في تكنولوجي مول، مدينة نصر',
 hrs=[('السبت للخميس','12 الظهر – 11 بالليل'),('الجمعة','2 الظهر – 11 بالليل')],lw='واتساب',lc='مكالمات',fol='تابعنا'),
'en':dict(f='en.html',path='en.html',dir='ltr',name='English',
 title='Al Mohandes | Phone Repair in Nasr City, Cairo',
 desc='Al Mohandes repairs phones and tablets in Nasr City, Cairo: screen and battery replacement and motherboard repair. Technology Mall, Makram Ebeid St, shop 201. Call 01099188477.',
 h1='Phone repair in Nasr City, Cairo',lead='Mohamed Mostafa repairs your device himself at Technology Mall, Makram Ebeid Street. Screens, batteries and motherboards, all brands.',
 wa='Message on WhatsApp',call='Call',dirb='Open in Google Maps',alt='Mohamed Mostafa repairing a circuit board under a microscope at Al Mohandes',
 ask='What is wrong with your device?',askp='Pick the device and the fault. Your WhatsApp message writes itself.',dev='Device',prob='Fault',
 devs=['iPhone','Samsung','Oppo','Xiaomi','Huawei','iPad or tablet','Other'],
 probs=['Broken screen','Battery drains fast','Not charging','Fell in water','Will not turn on','Camera','Sound or microphone','Software problem'],
 msg='Hello, I have: {d}. Problem: {p}. Can you help?',send='Send this message',
 sh='What we repair',sv=[('Screen replacement','iPhone, Samsung and every other brand: cracks, lines or dead touch.'),('Battery replacement','When the charge drops fast or the phone shuts off.'),('Motherboard repair','Fine hardware faults, repaired under a microscope.'),('Charging port','Loose cable or no charging.'),('Back cover','Broken back glass or cover replaced.'),('Camera repair','Shaky picture or a camera that will not open.'),('iPad and tablets','Screens, batteries and charging.'),('Software','Freezing, or stuck on the logo.'),('Accessories','Chargers, cables and cases in the shop.')],
 th='Before you come',tips=[('Fell in water?','Turn it off, do not charge it, and bring it quickly. Rice does not fix it.'),('Swollen battery?','Turn the device off. Do not press on it or charge it.'),('Broken screen?','If touch still works, back up your photos and contacts now.')],
 fh='Common questions',faq=[('Where is Al Mohandes phone repair?','Technology Mall, Makram Ebeid Street, Nasr City, Cairo. One floor above the ground floor, shop 201, next to El Serag Mall.'),('What are the opening hours?','Every day from 12 noon to 11 pm. On Friday, from 2 pm to 11 pm.'),('How much is a new screen or battery?','It depends on the model. Send your model on WhatsApp, 01116437366, and we will tell you.'),('Which brands do you repair?','iPhone, iPad, Samsung, Oppo, Xiaomi, Huawei and other brands.'),('Do I need to book?','No, just come during opening hours. Sending the model on WhatsApp first helps.'),('How do I pay?','At the shop, when you collect your device.')],
 vh='Visit the shop',addr=['Technology Mall, Makram Ebeid Street','Nasr City, Cairo','One floor above ground, shop 201','Next to El Serag Mall'],vp='Go up the stairs and look for number 201 and the red sign.',shopalt='Al Mohandes shop front, number 201, beside the stairs in Technology Mall',
 hrs=[('Saturday to Thursday','12 noon – 11 pm'),('Friday','2 pm – 11 pm')],lw='WhatsApp',lc='Calls',fol='Follow us'),
'ru':dict(f='ru.html',path='ru.html',dir='ltr',name='Русский',
 title='Al Mohandes | Ремонт телефонов в Наср-Сити, Каир',
 desc='Al Mohandes: ремонт телефонов и планшетов в Наср-Сити, Каир. Замена экрана и батареи, ремонт платы. Technology Mall, улица Макрам Эбейд, магазин 201. Тел. 01099188477.',
 h1='Ремонт телефонов в Наср-Сити, Каир',lead='Мохамед Мостафа сам ремонтирует ваше устройство в Technology Mall на улице Макрам Эбейд. Экраны, батареи и платы, все марки.',
 wa='Написать в WhatsApp',call='Позвонить',dirb='Открыть на карте',alt='Мохамед Мостафа ремонтирует плату под микроскопом в Al Mohandes',
 ask='Что случилось с устройством?',askp='Выберите устройство и неисправность. Сообщение для WhatsApp составится само, на английском.',dev='Устройство',prob='Неисправность',
 devs=['iPhone','Samsung','Oppo','Xiaomi','Huawei','iPad или планшет','Другое'],
 probs=['Разбит экран','Быстро садится батарея','Не заряжается','Упал в воду','Не включается','Камера','Звук или микрофон','Проблема с программой'],
 msg='',send='Отправить сообщение',
 sh='Что мы ремонтируем',sv=[('Замена экрана','iPhone, Samsung и другие марки: трещины, полосы, не работает сенсор.'),('Замена батареи','Если заряд быстро падает или телефон выключается.'),('Ремонт платы','Сложные неисправности, работа под микроскопом.'),('Разъём зарядки','Кабель шатается или нет зарядки.'),('Задняя крышка','Замена разбитой крышки.'),('Ремонт камеры','Дрожит изображение или камера не открывается.'),('iPad и планшеты','Экраны, батареи, зарядка.'),('Программы','Телефон зависает или не идёт дальше логотипа.'),('Аксессуары','Зарядки, кабели и чехлы в магазине.')],
 th='До визита',tips=[('Упал в воду?','Выключите, не заряжайте и скорее приносите. Рис не помогает.'),('Вздулась батарея?','Выключите устройство, не нажимайте на него и не заряжайте.'),('Разбит экран?','Если сенсор ещё работает, сразу сохраните фото и контакты.')],
 fh='Частые вопросы',faq=[('Где находится Al Mohandes?','Technology Mall, улица Макрам Эбейд, Наср-Сити, Каир. Этаж над первым (наземным), магазин 201, рядом с El Serag Mall.'),('Какие часы работы?','Ежедневно с 12:00 до 23:00, в пятницу с 14:00 до 23:00.'),('Сколько стоит экран или батарея?','Цена зависит от модели. Напишите модель в WhatsApp 01116437366, и мы ответим.'),('Какие марки вы ремонтируете?','iPhone, iPad, Samsung, Oppo, Xiaomi, Huawei и другие.'),('Нужна ли запись?','Нет, приходите в часы работы. Лучше заранее написать модель в WhatsApp.'),('Как оплатить?','В магазине, когда забираете устройство.')],
 vh='Как нас найти',addr=['Technology Mall, Makram Ebeid Street','Nasr City, Cairo','Этаж над наземным, магазин 201','Рядом с El Serag Mall'],vp='Поднимитесь по лестнице: номер 201 и красная вывеска.',shopalt='Вход в магазин Al Mohandes, номер 201, рядом с лестницей',
 hrs=[('Суббота – четверг','12:00 – 23:00'),('Пятница','14:00 – 23:00')],lw='WhatsApp',lc='Звонки',fol='Мы в соцсетях'),
'ms':dict(f='ms.html',path='ms.html',dir='ltr',name='Melayu',
 title='Al Mohandes | Baiki Telefon di Nasr City, Kaherah',
 desc='Al Mohandes membaiki telefon dan tablet di Nasr City, Kaherah: tukar skrin, tukar bateri dan baiki papan litar. Technology Mall, Makram Ebeid, kedai 201. Tel 01099188477.',
 h1='Baiki telefon di Nasr City, Kaherah',lead='Mohamed Mostafa sendiri yang membaiki peranti anda di Technology Mall, Jalan Makram Ebeid. Skrin, bateri dan papan litar, semua jenama.',
 wa='Mesej di WhatsApp',call='Telefon',dirb='Buka di Google Maps',alt='Mohamed Mostafa membaiki papan litar di bawah mikroskop di Al Mohandes',
 ask='Apa masalah peranti anda?',askp='Pilih peranti dan kerosakan. Mesej WhatsApp ditulis sendiri dalam bahasa Inggeris.',dev='Peranti',prob='Kerosakan',
 devs=['iPhone','Samsung','Oppo','Xiaomi','Huawei','iPad atau tablet','Lain-lain'],
 probs=['Skrin pecah','Bateri cepat habis','Tidak boleh cas','Jatuh dalam air','Tidak boleh hidup','Kamera','Bunyi atau mikrofon','Masalah perisian'],
 msg='',send='Hantar mesej ini',
 sh='Apa yang kami baiki',sv=[('Tukar skrin','iPhone, Samsung dan jenama lain: retak, bergaris atau sentuhan tidak berfungsi.'),('Tukar bateri','Jika cas cepat habis atau telefon mati sendiri.'),('Baiki papan litar','Kerosakan halus, dibaiki di bawah mikroskop.'),('Port pengecas','Kabel longgar atau tidak mengecas.'),('Penutup belakang','Tukar penutup belakang yang pecah.'),('Baiki kamera','Gambar bergegar atau kamera tidak dibuka.'),('iPad dan tablet','Skrin, bateri dan pengecasan.'),('Perisian','Telefon tersekat atau berhenti pada logo.'),('Aksesori','Pengecas, kabel dan sarung di kedai.')],
 th='Sebelum datang',tips=[('Jatuh dalam air?','Matikan, jangan cas, dan bawa segera. Beras tidak membaikinya.'),('Bateri kembung?','Matikan peranti. Jangan tekan dan jangan cas.'),('Skrin pecah?','Jika sentuhan masih berfungsi, simpan salinan gambar dan nombor sekarang.')],
 fh='Soalan lazim',faq=[('Di mana kedai Al Mohandes?','Technology Mall, Jalan Makram Ebeid, Nasr City, Kaherah. Satu tingkat di atas tingkat bawah, kedai 201, sebelah El Serag Mall.'),('Apakah waktu buka?','Setiap hari 12 tengah hari hingga 11 malam. Jumaat 2 petang hingga 11 malam.'),('Berapa harga skrin atau bateri?','Bergantung pada model. Hantar model di WhatsApp 01116437366 dan kami akan beritahu.'),('Jenama apa yang dibaiki?','iPhone, iPad, Samsung, Oppo, Xiaomi, Huawei dan jenama lain.'),('Perlu tempah dahulu?','Tidak, datang sahaja pada waktu buka. Lebih mudah jika hantar model di WhatsApp dahulu.'),('Bagaimana hendak bayar?','Di kedai, semasa mengambil peranti.')],
 vh='Datang ke kedai',addr=['Technology Mall, Makram Ebeid Street','Nasr City, Kaherah','Satu tingkat di atas tingkat bawah, kedai 201','Sebelah El Serag Mall'],vp='Naik tangga dan cari nombor 201 serta papan tanda merah.',shopalt='Kedai Al Mohandes nombor 201 di sebelah tangga dalam Technology Mall',
 hrs=[('Sabtu – Khamis','12 tengah hari – 11 malam'),('Jumaat','2 petang – 11 malam')],lw='WhatsApp',lc='Panggilan',fol='Ikuti kami')}
e=html.escape
G={'ar':('من شغلنا في المحل',['آيفون 13 برو: تغيير ضهر وبطارية','سامسونج S22 ألترا: تغيير شاشة','آيفون 13 برو ماكس: تركيب ضهر','هونر X7b: تغيير شاشة']),
'en':('Real repairs from our shop',['iPhone 13 Pro: back glass and battery','Samsung S22 Ultra: new screen','iPhone 13 Pro Max: back glass fitted','Honor X7b: new screen']),
'ru':('Наши работы',['iPhone 13 Pro: задняя крышка и батарея','Samsung S22 Ultra: замена экрана','iPhone 13 Pro Max: установка крышки','Honor X7b: замена экрана']),
'ms':('Kerja sebenar di kedai kami',['iPhone 13 Pro: penutup belakang dan bateri','Samsung S22 Ultra: tukar skrin','iPhone 13 Pro Max: pasang penutup belakang','Honor X7b: tukar skrin'])}
SHOW_SHOP=True
def SHOP(t): return f'<img src="shop.jpg" alt="{e(t["shopalt"])}" loading="lazy">' if SHOW_SHOP else ''
BR='<a class="brand" href="index.html"><img src="icon.png" alt="لوجو المهندس Al Mohandes" width="192" height="192"><span>المهندس<small>Al Mohandes</small></span></a>'
AB={'ar':('محمد مصطفى، في الصيانة من 2008','من 2008 وأنا بصلح موبايلات. الجهاز بيتفحص الأول، وبقولك العطل إيه قبل ما نغير أي حاجة. الشغل بيتعمل هنا في المحل، والبوردة تحت الميكروسكوب.','كلم محمد على واتساب'),
'en':('Mohamed Mostafa, repairing since 2008','I have been repairing phones since 2008. I check the device first and tell you the fault before changing any part. The work is done here in the shop, and boards go under the microscope.','Message Mohamed on WhatsApp'),
'ru':('Мохамед Мостафа, в ремонте с 2008 года','Я ремонтирую телефоны с 2008 года. Сначала проверяю устройство и говорю, в чём неисправность, и только потом меняю деталь. Работаю здесь, в магазине, платы ремонтирую под микроскопом.','Написать Мохамеду в WhatsApp'),
'ms':('Mohamed Mostafa, membaiki sejak 2008','Saya membaiki telefon sejak 2008. Peranti diperiksa dahulu dan saya beritahu kerosakannya sebelum menukar apa-apa. Kerja dibuat di kedai ini, dan papan litar di bawah mikroskop.','Mesej Mohamed di WhatsApp')}
GI=['work-13pro.jpg','work-s22.jpg','work-13promax.jpg','work-x7b.jpg']
SP={0:'screen.html',1:'battery.html',2:'board.html'}
IC=['<svg viewBox="0 0 24 24" aria-hidden="true">'+x+'</svg>' for x in [
'<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M12 6l-2 4 4 2-2 5"/>',
'<rect x="2" y="7" width="17" height="10" rx="2.5"/><path d="M22 10.5v3M6 10.5v3"/>',
'<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M10 10h4v4h-4zM9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
'<path d="M9 2.5V7M15 2.5V7M6.5 7h11v3.5a5.5 5.5 0 0 1-11 0zM12 16v5.5"/>',
'<rect x="6" y="2" width="12" height="20" rx="3"/><rect x="8.5" y="4.5" width="5" height="5" rx="1.5"/>',
'<path d="M4 7.5h3L8.7 5h6.6L17 7.5h3a1.5 1.5 0 0 1 1.5 1.5v8.5A1.5 1.5 0 0 1 20 19H4a1.5 1.5 0 0 1-1.5-1.5V9A1.5 1.5 0 0 1 4 7.5z"/><circle cx="12" cy="13" r="3.5"/>',
'<rect x="3.5" y="2.5" width="17" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
'<path d="M20 12a8 8 0 1 1-2.4-5.7M20 3.5v4h-4"/>',
'<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6.5" rx="1.5"/><rect x="17" y="14" width="4" height="6.5" rx="1.5"/>']]
CSS=open('style.css').read();JS=open('app.js').read()
for k,t in T.items():
    t['msg']=t['msg'] or T['en']['msg']
    D=t['devs'];P=t['probs']
    sd,sp=(D,P) if k=='ar' else (T['en']['devs'],T['en']['probs'])
    ld={"@context":"https://schema.org","@graph":[{"@type":"MobilePhoneStore","@id":B+"#shop","name":"المهندس Al Mohandes","alternateName":["المهندس لصيانة الموبايل","Al Mohandes Mobile Repair","محمد مصطفى المهندس"],"description":t['desc'],"url":B,"image":[B+"share.jpg",B+"shop.jpg"],"logo":B+"badge.jpg","telephone":"+201099188477","address":{"@type":"PostalAddress","streetAddress":"تكنولوجي مول، شارع مكرم عبيد، الدور الأول بعد الأرضي، محل 201" if k=='ar' else "Technology Mall, Makram Ebeid Street, shop 201","addressLocality":"مدينة نصر" if k=='ar' else "Nasr City","addressRegion":"القاهرة" if k=='ar' else "Cairo","addressCountry":"EG"},"geo":{"@type":"GeoCoordinates","latitude":30.0509,"longitude":31.3482},"hasMap":MAP,"areaServed":["Nasr City","Cairo"],"founder":{"@type":"Person","name":"محمد مصطفى","alternateName":"Mohamed Mostafa","jobTitle":"فني صيانة موبايل"},"contactPoint":{"@type":"ContactPoint","contactType":"WhatsApp","telephone":"+201116437366"},"sameAs":["https://www.facebook.com/1031729796974112","https://www.instagram.com/al_mohandes.repair/",MAP],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday"],"opens":"12:00","closes":"23:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"14:00","closes":"23:00"}],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":t['sh'],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a,"description":b}} for a,b in t['sv'][:9]]}},
     {"@type":"FAQPage","inLanguage":k,"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in t['faq']]}]}
    alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{B+v["path"]}">' for x,v in T.items())+f'<link rel="alternate" hreflang="x-default" href="{B}">'
    chips=lambda n,A,S:''.join(f'<button type="button" id="{n}{i}" data-g="{n}" data-v="{e(S[i])}" aria-pressed="{"true" if i==0 else "false"}">{e(x)}</button>' for i,x in enumerate(A))
    first=t['msg'].format(d=sd[0],p=sp[0]);W='https://wa.me/201116437366'
    nav=''.join(f'<a href="{v["f"]}" lang="{x}"{" aria-current=page" if x==k else ""}>{v["name"]}</a>' for x,v in T.items())
    H=f'''<!DOCTYPE html>
<html lang="{k}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="claude:search" content="Website of Al Mohandes (المهندس), a phone repair shop in Nasr City, Cairo. Lists repairs, first-aid tips, common questions, hours, address and contacts, with a helper that writes a WhatsApp message. Charcoal, white and soft orange, in Arabic, English, Russian and Malay.">
<meta name="description" content="{e(t['desc'])}"><link rel="canonical" href="{B+t['path']}">{alt}
<meta property="og:type" content="website"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:image" content="{B}share.jpg"><meta property="og:url" content="{B+t['path']}"><meta name="theme-color" content="#151417">
<link rel="icon" href="icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
<div class="top"><header>{BR}<nav>{nav}</nav><a class="btn" href="{W}">{e(t['lw'])}</a></header></div>
<main><section class="hero"><div class="in"><div><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p><div class="cta"><a class="btn" href="{W}">{e(t['wa'])} <b dir="ltr">01116437366</b></a><a class="btn alt" href="tel:+201099188477">{e(t['call'])} <b dir="ltr">01099188477</b></a></div></div><img src="repair.jpg" alt="{e(t['alt'])}" width="1290" height="1326"></div></section>
<section class="ask"><div class="in"><h2>{e(t['ask'])}</h2><p>{e(t['askp'])}</p><h3>{e(t['dev'])}</h3><div class="chips">{chips('d',D,sd)}</div><h3>{e(t['prob'])}</h3><div class="chips">{chips('p',P,sp)}</div><div class="msg"><p id="msg" data-t="{e(t['msg'])}" dir="{'rtl' if k=='ar' else 'ltr'}" aria-live="polite">{e(first)}</p><a class="btn dark" id="go" href="{W}?text={u.quote(first)}">{e(t['send'])}</a></div></div></section>
<section class="in"><h2>{e(t['sh'])}</h2><ul class="sv">{''.join(f'<li>{IC[i]}<h3>'+(f'<a href="{SP[i]}">{e(a)}</a>' if k=='ar' and i in SP else e(a))+f'</h3><p>{e(b)}</p></li>' for i,(a,b) in enumerate(t['sv']))}</ul></section>
<section class="in work"><h2>{e(G[k][0])}</h2><div class="gal">{''.join(f'<figure><img src="{i}" alt="{e(c)}" width="600" height="800" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for i,c in zip(GI,G[k][1]))}</div></section>
<section class="about"><div class="in"><img src="logo.jpg" alt="لوجو المهندس Al Mohandes" width="720" height="584" loading="lazy"><div><h2>{e(AB[k][0])}</h2><p>{e(AB[k][1])}</p><a class="btn dark" href="{W}">{e(AB[k][2])}</a></div></div></section>
<section class="tips"><div class="in"><h2>{e(t['th'])}</h2><div class="g3">{''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a,b in t['tips'])}</div></div></section>
<section class="in visit{"" if SHOW_SHOP else " solo"}">{SHOP(t)}<div><h2>{e(t['vh'])}</h2><address>{'<br>'.join(e(x) for x in t['addr'])}</address><p>{e(t['vp'])}</p><dl>{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in t['hrs'])}</dl><a class="btn" href="{MAP}">{e(t['dirb'])}</a></div></section>
<section class="qa"><div class="in"><h2>{e(t['fh'])}</h2><div class="faq">{''.join(f'<details{" open" if i==0 else ""}><summary>{e(a)}</summary><p>{e(b)}</p></details>' for i,(a,b) in enumerate(t['faq']))}</div></div></section></main>
<footer><div class="in"><p class="big"><a href="tel:+201099188477">{e(t['lc'])} <b dir="ltr">01099188477</b></a><a href="{W}">{e(t['lw'])} <b dir="ltr">01116437366</b></a></p><p>المهندس Al Mohandes · {e(t['fol'])}: <a href="https://www.facebook.com/1031729796974112">Facebook</a> · <a href="https://www.instagram.com/al_mohandes.repair/">Instagram</a></p></div></footer>
<div class="bar"><a class="btn" href="{W}">{e(t['lw'])}</a><a class="btn alt" href="tel:+201099188477">{e(t['call'])}</a></div>
<script>{JS}</script></body></html>'''
    open('dist/'+t['f'],'w').write(H)
P={
'screen.html':('تغيير شاشة موبايل في مدينة نصر','تغيير شاشات آيفون وسامسونج وأوبو وشاومي وهواوي وهونر في محل المهندس، تكنولوجي مول، مكرم عبيد.','work-s22.jpg','سامسونج S22 ألترا في محل المهندس',
 'شاشة مكسورة أو فيها خطوط أو اللمس مش بيستجيب؟ هات الجهاز محل المهندس في تكنولوجي مول، مكرم عبيد، ونشوفه معاك.',
 [('إمتى تحتاج شاشة جديدة؟',['خط أخضر أو خطوط ملونة ثابتة','اللمس مش شغال في جزء من الشاشة','بقعة سودا بتكبر','الصورة سودا بس الموبايل بيرن']),('قبل ما تيجي',['خد نسخة من صورك وأرقامك لو اللمس لسه شغال','حط لازق شفاف على الكسر عشان ما يعورش إيدك','اعرف موديل الجهاز من الإعدادات'])],
 [('بكام تغيير شاشة الموبايل؟','السعر حسب الموديل ونوع الشاشة. ابعت الموديل على الواتساب 01116437366 ونقولك.'),('الشاشة اتكسرت واللمس شغال، أغيرها؟','مش لازم فورًا، بس الكسر بيدخل مية وتراب وممكن يكبر. هات الجهاز نبص عليه.')]),
'battery.html':('تغيير بطارية موبايل في مدينة نصر','تغيير بطارية آيفون وسامسونج وكل الأنواع في محل المهندس، تكنولوجي مول، مكرم عبيد.','work-13pro.jpg','فك ضهر آيفون 13 برو وتغيير البطارية في محل المهندس',
 'الشحن بيطير أو الموبايل بيفصل فجأة؟ غالبًا البطارية تعبت. تعالى نتأكد الأول قبل ما نغير حاجة.',
 [('علامات البطارية التعبانة',['الجهاز بيفصل وهو لسه فيه شحن','بيسخن في الشحن أو الاستخدام العادي','الشاشة أو الضهر مرفوعين عن مكانهم','الشحن ما بيكملش اليوم زي الأول']),('افحصها بنفسك',['آيفون: الإعدادات، البطارية، صحة البطارية','لو ظهرت كلمة صيانة، هات الجهاز يتفحص','لو البطارية منفوخة، اقفل الجهاز وما تشحنوش'])],
 [('بكام تغيير بطارية الآيفون؟','حسب الموديل. ابعت الموديل على الواتساب 01116437366 ونقولك.'),('الموبايل بيخلص شحن بسرعة، لازم بطارية؟','مش دايمًا. ممكن يكون تطبيق بيسحب أو عطل تاني، عشان كده بنفحص الأول.')]),
'board.html':('صيانة بوردة موبايل في مدينة نصر','صيانة بوردة موبايل وأعطال هاردوير تحت الميكروسكوب في محل المهندس، تكنولوجي مول، مكرم عبيد.','repair.jpg','محمد مصطفى بيشتغل على بوردة تحت الميكروسكوب',
 'جهاز مش بيفتح أو وقع في المية أو مش بيشحن بعد تغيير البطارية؟ ممكن العطل في البوردة. محمد مصطفى بيشتغل عليها بنفسه تحت الميكروسكوب.',
 [('أعطال بتبقى من البوردة',['مش بيفتح خالص','مش بيشحن مع أي شاحن','بيسخن وهو مقفول','مفيش شبكة أو واي فاي']),('وقع في المية؟',['اقفله على طول','ما تحطوش في الشاحن','ما تعتمدش على الرز','هاته بأسرع وقت'])],
 [('البوردة بتتصلح ولا لازم جهاز جديد؟','أعطال كتير بتتصلح، وفي حالات لأ. مش هنعرف غير بعد الفحص.'),('البيانات بتضيع؟','مفيش حد يقدر يوعدك قبل الفحص. لو الجهاز لسه بيفتح، خد نسخة قبل ما تيجي.')]),
}
t=T['ar']
for f,(h,ds,img,al,ld_,bl,fq) in P.items():
    msg=u.quote('السلام عليكم، عايز أسأل عن '+h.split(' في ')[0]+'. الموديل: ')
    J={"@context":"https://schema.org","@graph":[{"@type":"Service","name":h,"description":ds,"serviceType":h.split(' في ')[0],"areaServed":"مدينة نصر، القاهرة","url":B+f,"provider":{"@type":"MobilePhoneStore","@id":B+"#shop","name":"المهندس Al Mohandes","telephone":"+201099188477","url":B,"address":{"@type":"PostalAddress","streetAddress":"تكنولوجي مول، شارع مكرم عبيد، محل 201","addressLocality":"مدينة نصر","addressRegion":"القاهرة","addressCountry":"EG"}}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"المهندس","item":B},{"@type":"ListItem","position":2,"name":h,"item":B+f}]},{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in fq]}]}
    others=''.join(f'<a href="{x}">{e(v[0].split(" في ")[0])}</a>' for x,v in P.items() if x!=f)
    open('dist/'+f,'w').write(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(h)} | المهندس Al Mohandes</title><meta name="description" content="{e(ds)} ت 01099188477"><link rel="canonical" href="{B+f}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(h)} | المهندس"><meta property="og:description" content="{e(ds)}"><meta property="og:image" content="{B}{img}"><meta property="og:url" content="{B+f}"><meta name="theme-color" content="#151417">
<link rel="icon" href="icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(J,ensure_ascii=False)}</script></head><body>
<div class="top"><header>{BR}<nav><a href="index.html">الرئيسية</a>{others}</nav></header></div>
<main><section class="hero"><div class="in"><div><h1>{e(h)}</h1><p>{e(ld_)}</p><div class="cta"><a class="btn" href="https://wa.me/201116437366?text={msg}">ابعت الموديل على واتساب</a><a class="btn alt" href="tel:+201099188477">اتصل <b dir="ltr">01099188477</b></a></div></div><img src="{img}" alt="{e(al)}"></div></section>
<section class="tips"><div class="in g2">{''.join(f'<div><h2>{e(a)}</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in b)}</ul></div>' for a,b in bl)}</div></section>
<section class="qa"><div class="in"><h2>أسئلة بتتسأل كتير</h2><div class="faq">{''.join(f'<details open><summary>{e(a)}</summary><p>{e(b)}</p></details>' for a,b in fq)}</div></div></section></main>
<footer><div class="in"><p class="big"><a href="tel:+201099188477">مكالمات <b dir="ltr">01099188477</b></a><a href="https://wa.me/201116437366">واتساب <b dir="ltr">01116437366</b></a></p><p>{e('، '.join(t['addr']))}. <a href="{MAP}">افتح الخريطة</a></p></div></footer><div class="bar"><a class="btn" href="https://wa.me/201116437366?text={msg}">واتساب</a><a class="btn alt" href="tel:+201099188477">اتصل</a></div></body></html>''')
open('dist/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: '+B+'sitemap.xml\n')
open('dist/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{B+v["path"]}</loc><lastmod>2026-12-31</lastmod></url>' for v in [*T.values(),*[dict(path=x) for x in P]])+'</urlset>')
