import json,html,sys
from urllib.parse import quote
SITE='https://dudubike.com'
WA='https://wa.me/84843008008'
BIKE='du-du-bike-vinfast-evo-grand-lite.webp';LOGO='du-du-bike-logo.webp'
FLEET='electric-motorbike-fleet-da-nang.webp';RIDE='riders-electric-motorbike-da-nang.webp'
SHOPS=['120 Nguyễn Văn Thoại','14 Thạch Lam','69A Hà Bổng']
# Ho so Google Maps chinh chu: cid, so danh gia (kiem tra 31/12/2026), toa do
MAP=[('11740925293668066298',485,16.0554006,108.2433099),('706416168767227213',148,16.0582667,108.2440038),('364959093866390289',79,16.0671408,108.2444529)]
TEL=['0843 008 008','0981 969 082','0966 329 777'] # so tren ho so Google Maps tung co so
def tel(i): return '+84'+TEL[i].replace(' ','')[1:]
def embed(i,l): return f'https://www.google.com/maps/embed?origin=mfe&pb=!1m4!3m2!1m1!4s{MAP[i][0]}!6i17!3m1!1s{l}!5m1!1s{l}'
def place(i): return f'https://www.google.com/maps?cid={MAP[i][0]}'
def go(i): return f'https://www.google.com/maps/dir/?api=1&destination={MAP[i][2]},{MAP[i][3]}'
L={
'en':dict(url='/',other='/vi/',ol='Tiếng Việt',
 title='Electric Motorbike Rental Da Nang | Du Du Bike from 130K/day',
 desc='Rent a VinFast electric motorbike in Da Nang from 130,000 VND/day. Free battery swaps, passport stays with you, 3 shops near the beach. Book on WhatsApp.',
 nav=[('bike','The bike'),('price','Prices'),('how','How it works'),('shops','Shops & maps'),('faq','FAQ')],
 book='Book a bike',h1='Electric motorbike rental in Da Nang',
 lead='A quiet VinFast Evo Grand Lite, free battery swaps and three shops in the city. Pick up your bike and ride to the beach.',
 top=[('No licence needed','foreign visitors included'),('Your passport stays with you','we only take a photo')],frm='From',per='VND a day',see='See prices',
 facts=[('90–100 km','per charge with the upgraded 2.4 kWh battery'),('Free','battery swaps, 08:00–20:00 daily'),('48 km/h','top speed'),('3 shops','in Da Nang')],
 bh='VinFast Evo Grand Lite',bp='Light, almost silent and easy to ride, even if you have never been on an electric bike. Twist, go, park, done.',
 bl=[('No fuel stops','Battery under 15%? Come in and we swap it for a full one, free.'),('Your passport stays with you','We never keep your original documents. We only take a photo.'),('No motorbike licence needed','That includes foreign visitors. The bike tops out at 48 km/h, and riders must be 16 or older.'),('Real people on chat','Message us on WhatsApp or Zalo from 08:00 to 20:00 and our team will help.')],
 ph='Simple daily prices',pp='The longer you ride, the less you pay. Battery swaps are included.',
 pr=[('1–2 days','150,000'),('3–6 days','140,000'),('7 days or more','130,000')],unit='VND / day',mon='Monthly rental',monv='2,100,000 VND',monp='about 70,000 VND a day',late='Late return: 20,000 VND per hour.',
 ch='Work out your price',days='Number of days',bikes='Number of bikes',date='Pick-up date',shop='Pick-up shop',tot='Estimated total',send='Send booking on WhatsApp',
 long='For a long stay, ask about the monthly price of 2,100,000 VND.',msg='Hi Du Du Bike! I would like to rent {b} bike(s) for {d} day(s), from {t}, pick-up at {s}. Estimated total: {p} VND.',soon='a date to confirm',
 hh='On the road in four steps',hs=[('Message us','Tell us your dates and how many bikes you need.'),('Pick up','Come to the nearest shop. We show you how the bike works.'),('Ride and swap','Battery getting low? Swap it free at 120 Nguyễn Văn Thoại.'),('Bring it back','Return the bike to us. No fuel tank to refill.')],
 qh='Ride the city your way',qp='Mỹ Khê Beach, the Dragon Bridge, Marble Mountains and the coast road are all an easy ride away. Heading to Hội An? Leave with at least 80% battery, or stop by and swap first.',
 sh='Three shops in Da Nang',sp='Choose the one closest to your hotel and tap for directions.',rev='5.0 on Google, {n} reviews',dir='Get directions',swap='Battery swap point, 08:00–20:00',pick='Rental shop',
 fh='Before you ride',faq=[('Do I need a licence to rent an electric motorbike in Da Nang?','The VinFast Evo Grand Lite we rent has a top speed of 48 km/h and does not need a motorbike licence in Vietnam. This applies to foreign visitors too. Riders must be at least 16. Always wear a helmet, and check that your travel insurance covers you.'),('Do you keep my passport?','No. Your original passport always stays with you. We only take a photo of it.'),('How far can I go on one battery?','About 90–100 km with the upgraded 2.4 kWh battery. Hills, two riders and higher speed reduce the range.'),('How much does a battery swap cost?','Nothing. Swaps are free at 120 Nguyễn Văn Thoại, from 08:00 to 20:00 every day. Please come in before the battery drops below 15%.'),('Can I ride to Hội An?','Yes. Make sure you leave with at least 80% battery, or swap to a full one before you go.'),('What if I return the bike late?','Late return is 20,000 VND per hour. Send us a message if your plans change.')],
 nh='From our blog',np='Articles in Vietnamese',eh='Ready to ride?',ep='Send us your dates and we will get back to you.',call='Call',hours='Support 08:00–20:00 daily',
 alt=['Yellow VinFast Evo Grand Lite electric motorbike for rent in Da Nang','Row of Du Du Bike electric motorbikes for rent in Da Nang','Travellers riding Du Du Bike electric motorbikes in Da Nang'],skip='Skip to content',loc='en-US'),
'vi':dict(url='/vi/',other='/',ol='English',
 title='Thuê xe máy điện Đà Nẵng từ 130K/ngày | Đu Đu Bike',
 desc='Thuê xe máy điện VinFast tại Đà Nẵng từ 130.000đ/ngày. Đổi pin miễn phí, không giữ giấy tờ gốc, 3 cơ sở. Đặt xe nhanh qua Zalo 0843 008 008.',
 nav=[('bike','Xe'),('price','Bảng giá'),('how','Cách thuê'),('shops','Cơ sở & bản đồ'),('faq','Hỏi đáp')],
 book='Đặt xe',h1='Thuê xe máy điện tại Đà Nẵng',
 lead='VinFast Evo Grand Lite chạy êm, đổi pin miễn phí, ba cơ sở ngay trong thành phố. Nhận xe rồi thẳng ra biển thôi.',
 top=[('Không cần bằng lái','kể cả khách nước ngoài'),('Không giữ giấy tờ gốc','chỉ chụp ảnh')],frm='Chỉ từ',per='đồng một ngày',see='Xem bảng giá',
 facts=[('90–100 km','mỗi lần đầy pin, với pin nâng cấp 2,4 kWh'),('Miễn phí','đổi pin, 08:00–20:00 mỗi ngày'),('48 km/h','tốc độ tối đa'),('3 cơ sở','tại Đà Nẵng')],
 bh='VinFast Evo Grand Lite',bp='Xe nhẹ, êm và dễ chạy, kể cả khi bạn chưa đi xe điện bao giờ. Vặn ga là đi, tới nơi là dựng, khỏi lo gì thêm.',
 bl=[('Không cần đổ xăng','Pin dưới 15%? Ghé cơ sở, tụi mình đổi pin đầy miễn phí.'),('Không giữ giấy tờ gốc','Hộ chiếu, căn cước bản gốc luôn ở bên bạn. Tụi mình chỉ chụp ảnh.'),('Không cần bằng lái','Khách nước ngoài cũng vậy. Xe chạy tối đa 48 km/h, người lái phải đủ 16 tuổi.'),('Có người thật hỗ trợ','Nhắn Zalo hoặc WhatsApp từ 08:00 đến 20:00, đội Đu Đu hỗ trợ bạn.')],
 ph='Giá thuê rõ ràng theo ngày',pp='Thuê càng dài, giá càng nhẹ. Đã gồm đổi pin miễn phí.',
 pr=[('1–2 ngày','150.000'),('3–6 ngày','140.000'),('Từ 7 ngày','130.000')],unit='đồng / ngày',mon='Thuê tháng',monv='2.100.000 đồng',monp='khoảng 70.000 đồng một ngày',late='Trả trễ: 20.000 đồng mỗi giờ.',
 ch='Tính nhanh tiền thuê',days='Số ngày',bikes='Số xe',date='Ngày nhận xe',shop='Cơ sở nhận xe',tot='Tạm tính',send='Gửi đặt xe qua WhatsApp',
 long='Bạn thuê dài ngày? Hỏi giá tháng 2.100.000 đồng nhé.',msg='Chào Đu Đu Bike! Mình muốn thuê {b} xe trong {d} ngày, từ {t}, nhận tại {s}. Tạm tính: {p} đồng.',soon='ngày sẽ báo sau',
 hh='Bốn bước là lên đường',hs=[('Nhắn tin','Cho tụi mình biết ngày thuê và số xe.'),('Nhận xe','Ghé cơ sở gần nhất, có người hướng dẫn chạy xe.'),('Đi chơi và đổi pin','Pin gần hết? Đổi miễn phí tại 120 Nguyễn Văn Thoại.'),('Trả xe','Mang xe về cơ sở, khỏi phải đổ đầy bình xăng.')],
 qh='Dạo phố theo cách của bạn',qp='Biển Mỹ Khê, Cầu Rồng, Ngũ Hành Sơn hay cung đường biển đều gần. Đi Hội An thì nhớ xuất phát với pin từ 80% trở lên, hoặc ghé đổi pin trước cho chắc.',
 sh='Ba cơ sở tại Đà Nẵng',sp='Chọn cơ sở gần chỗ bạn ở nhất rồi bấm chỉ đường.',rev='5,0 trên Google, {n} đánh giá',dir='Chỉ đường',swap='Điểm đổi pin, 08:00–20:00',pick='Cơ sở cho thuê xe',
 fh='Trước khi lên xe',faq=[('Thuê xe máy điện ở Đà Nẵng có cần bằng lái không?','Xe VinFast Evo Grand Lite bên mình có tốc độ tối đa 48 km/h và không cần bằng lái, kể cả với khách nước ngoài. Người lái phải đủ 16 tuổi và luôn đội mũ bảo hiểm.'),('Có phải để lại giấy tờ không?','Không. Tụi mình không giữ giấy tờ gốc, chỉ chụp ảnh hộ chiếu hoặc căn cước.'),('Một lần đầy pin đi được bao xa?','Khoảng 90–100 km với pin nâng cấp 2,4 kWh. Đi đường dốc, chở hai người hoặc chạy nhanh thì quãng đường sẽ ngắn hơn.'),('Đổi pin mất bao nhiêu tiền?','Hoàn toàn miễn phí tại 120 Nguyễn Văn Thoại, từ 08:00 đến 20:00 mỗi ngày. Bạn nhớ ghé trước khi pin xuống dưới 15%.'),('Đi Hội An được không?','Được. Bạn xuất phát với pin từ 80% trở lên, hoặc đổi pin đầy trước khi đi.'),('Trả xe trễ thì sao?','Phí trả trễ là 20.000 đồng mỗi giờ. Đổi lịch thì nhắn tụi mình một tiếng nhé.')],
 nh='Tin tức',np='Kinh nghiệm thuê xe tại Đà Nẵng',eh='Sẵn sàng lên đường chưa?',ep='Gửi ngày thuê, tụi mình sẽ phản hồi bạn.',call='Gọi',hours='Hỗ trợ 08:00–20:00 mỗi ngày',
 alt=['Xe máy điện VinFast Evo Grand Lite màu vàng cho thuê tại Đà Nẵng','Dàn xe máy điện Đu Đu Bike cho thuê tại Đà Nẵng','Khách chạy xe máy điện Đu Đu Bike trên phố Đà Nẵng'],skip='Đến nội dung',loc='vi-VN')}
CSS=open('style.css').read()
def body(l,img,links,preview=False):
    t=L[l];e=html.escape
    links=links or {'/':'/','/vi/':'/vi/'}
    def I(f,a,w,h,x='loading="lazy"'):return f'<img src="{img[f]}" alt="{e(a)}" width="{w}" height="{h}" decoding="async" {x}>'
    nav=''.join(f'<a href="#{a}">{e(b)}</a>' for a,b in t['nav'])
    lang='en' if l=='vi' else 'vi'
    shops=''
    for i,s in enumerate(SHOPS):
        m=(f'<div class="nomap"><b>{s}</b><span>Google Maps chạy trên website thật</span></div>' if preview else
           f'<iframe src="{e(embed(i,l))}" title="Google Maps: Đu Đu Bike, {s}, Đà Nẵng" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>')
        shops+=f'<article>{m}<h3>{s}</h3><p>Đà Nẵng. {e(t["swap"] if i==0 else t["pick"])}<br><a href="{place(i)}" target="_blank" rel="noopener">{e(t["rev"].format(n=MAP[i][1]))}</a><br><a href="tel:{tel(i)}">{TEL[i]}</a></p><a class="btn dark" href="{e(go(i))}" target="_blank" rel="noopener">{e(t["dir"])}</a></article>'
    ld=[{"@context":"https://schema.org","@graph":[
      {"@type":"Organization","@id":SITE+"/#org","name":"Đu Đu Bike","alternateName":["Du Du Bike","Đu Đu e-Bike Rental"],"url":SITE+"/","logo":SITE+"/wp-content/uploads/2026/04/Decal-Tron-1.png","email":"thuexedudubike@gmail.com","telephone":["+84843008008","+84966329777"],"sameAs":["https://www.facebook.com/dudubikedanang"]},
      *[{"@type":"AutoRental","@id":f"{SITE}/#shop{i+1}","name":f"Đu Đu Bike – {s}","url":SITE+t['url'],"image":SITE+"/wp-content/uploads/2026/04/thuexe1.jpg","telephone":tel(i),"priceRange":"130,000–150,000 VND/day","address":{"@type":"PostalAddress","streetAddress":s,"addressLocality":"Đà Nẵng","addressCountry":"VN"},"hasMap":place(i),"geo":{"@type":"GeoCoordinates","latitude":MAP[i][2],"longitude":MAP[i][3]},"parentOrganization":{"@id":SITE+"/#org"},**({"openingHours":"Mo-Su 08:00-20:00"} if i==0 else {})} for i,s in enumerate(SHOPS)],
      {"@type":"FAQPage","inLanguage":l,"mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in t['faq']]}]}]
    js={k:t[k] for k in('msg','soon','loc')}
    alt=[('en',SITE+'/'),('vi',SITE+'/vi/'),('x-default',SITE+'/')]
    head='' if preview else "<script>document.documentElement.lang="+json.dumps(l)+";for(const[l,u]of "+json.dumps(alt)+"){const a=document.createElement('link');a.rel='alternate';a.hreflang=l;a.href=u;document.head.append(a)}</script>"
    return f'''<div class="dd" lang="{l}"><style>{CSS}</style>
<a class="skip" href="#top">{e(t['skip'])}</a>
<header><div class="w"><a class="logo" href="{links[t['url']]}">{I(LOGO,'Đu Đu Bike',52,52,'')}<b>Đu Đu Bike</b></a><nav aria-label="Menu">{nav}</nav><a class="lang" href="{links[t['other']]}" hreflang="{lang}" lang="{lang}">{t['ol']}</a><a class="btn red" href="#book">{e(t['book'])}</a></div></header>
<section class="hero" id="top"><div class="w"><div><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p><ul class="top">{''.join(f'<li><b>{e(a)}</b>, {e(b)}</li>' for a,b in t['top'])}</ul><div class="from"><span>{e(t['frm'])}</span><strong>{t['pr'][2][1]}</strong><span>{e(t['per'])}</span></div><div class="acts"><a class="btn red" href="#book">{e(t['book'])}</a><a class="btn line" href="#price">{e(t['see'])}</a></div></div>{I(BIKE,t['alt'][0],677,900,'fetchpriority="high"')}</div></section>
<section class="facts"><dl class="w">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in t['facts'])}</dl></section>
<section class="bike" id="bike"><div class="pic">{I(FLEET,t['alt'][1],1600,1200)}</div><div class="txt"><h2>{e(t['bh'])}</h2><p>{e(t['bp'])}</p><ul>{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in t['bl'])}</ul></div></section>
<section class="price" id="price"><div class="w"><div><h2>{e(t['ph'])}</h2><p>{e(t['pp'])}</p><ul>{''.join(f'<li><span>{e(a)}</span><span><strong>{b}</strong> {e(t["unit"])}</span></li>' for a,b in t['pr'])}<li class="mon"><span>{e(t['mon'])}</span><span><strong>{t['monv']}</strong><br>{e(t['monp'])}</span></li></ul><p class="small">{e(t['late'])}</p></div>
<form id="book"><h2>{e(t['ch'])}</h2><div class="two"><label for="dd-days">{e(t['days'])}<input id="dd-days" type="number" inputmode="numeric" min="1" max="90" value="3"></label><label for="dd-bikes">{e(t['bikes'])}<input id="dd-bikes" type="number" inputmode="numeric" min="1" max="30" value="1"></label></div><label for="dd-date">{e(t['date'])}<input id="dd-date" type="date"></label><label for="dd-shop">{e(t['shop'])}<select id="dd-shop">{''.join(f'<option>{s}</option>' for s in SHOPS)}</select></label><p class="total" aria-live="polite"><span>{e(t['tot'])}</span><strong><span id="dd-total">{'420,000' if l=='en' else '420.000'}</span> VND</strong></p><p class="small" id="dd-long" hidden>{e(t['long'])}</p><a class="btn red" id="dd-send" href="{WA}" target="_blank" rel="noopener">{e(t['send'])}</a><p class="small">Zalo: <a href="https://zalo.me/0843008008">0843 008 008</a>. {e(t['call'])}: <a href="tel:+84966329777">0966 329 777</a></p></form></div></section>
<section class="how" id="how"><div class="w"><h2>{e(t['hh'])}</h2><ol>{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in t['hs'])}</ol></div></section>
<section class="ride">{I(RIDE,t['alt'][2],1600,1200)}<div><h2>{e(t['qh'])}</h2><p>{e(t['qp'])}</p></div></section>
<section class="shops" id="shops"><div class="w"><h2>{e(t['sh'])}</h2><p>{e(t['sp'])}</p><div class="three">{shops}</div></div></section>
<section class="faq" id="faq"><div class="w"><h2>{e(t['fh'])}</h2><div>{''.join(f'<details{" open" if i==0 else ""}><summary>{e(a)}</summary><p>{e(b)}</p></details>' for i,(a,b) in enumerate(t['faq']))}</div></div></section>
<section class="news"><div class="w"><div><h2>{e(t['nh'])}</h2><p>{e(t['np'])}</p></div><ul lang="vi"><li><a href="{SITE}/2026/04/23/abc/">Dịch vụ thuê xe số 1 tại Đà Nẵng – Trải nghiệm di chuyển tiện lợi cùng Đu Đu e-Bike</a></li><li><a href="{SITE}/2026/04/22/dudubike-new/">Cho thuê xe máy điện tại Đà Nẵng giá rẻ | Đu Đu e-Bike Rental</a></li></ul></div></section>
<footer><div class="w"><div><h2>{e(t['eh'])}</h2><p>{e(t['ep'])}</p><div class="acts"><a class="btn red" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn yel" href="https://zalo.me/0843008008" target="_blank" rel="noopener">Zalo</a></div></div><address><b>Đu Đu Bike</b><a href="tel:+84843008008">0843 008 008</a><a href="tel:+84966329777">0966 329 777</a><a href="mailto:thuexedudubike@gmail.com">thuexedudubike@gmail.com</a><a href="https://www.facebook.com/dudubikedanang">Facebook</a><span>{e(t['hours'])}</span></address><address><b>Đà Nẵng</b>{''.join(f'<a href="{e(go(i))}">{s}</a>' for i,s in enumerate(SHOPS))}</address></div></footer>
<div class="bar"><a href="tel:+84843008008">{e(t['call'])}</a><a href="https://zalo.me/0843008008">Zalo</a><a href="{WA}">WhatsApp</a></div>
<script type="application/ld+json">{json.dumps(ld[0],ensure_ascii=False)}</script>
{head}<script>{{const T={json.dumps(js,ensure_ascii=False)},$=i=>document.getElementById('dd-'+i),n=(i,m)=>Math.min(m,Math.max(1,parseInt($(i).value)||1));
const now=new Date();$('date').min=[now.getFullYear(),String(now.getMonth()+1).padStart(2,'0'),String(now.getDate()).padStart(2,'0')].join('-');
const calc=()=>{{const d=n('days',90),b=n('bikes',30),r=d>6?130000:d>2?140000:150000,p=(d*b*r).toLocaleString(T.loc);$('total').textContent=p;$('long').hidden=d<17;
const day=$('date').value.split('-').reverse().join('/')||T.soon;
const v={{b,d,t:day,s:$('shop').value,p}};$('send').href='{WA}?text='+encodeURIComponent(T.msg.replace(/{{(\\w)}}/g,(_,k)=>v[k]))}};
for(const i of['days','bikes','date','shop'])$(i).addEventListener('input',calc);calc()}}</script></div>'''
def page(l,img,links=None,preview=False):
    t=L[l];e=html.escape
    return f'''<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><title>{e("Website mới Đu Đu Bike" if preview and l=="vi" else t['title'])}</title><meta name="claude:search" content="Bản xem trước trang chủ mới của Đu Đu Bike, cho thuê xe máy điện tại Đà Nẵng, có bảng giá, tính tiền thuê, cơ sở và hỏi đáp. Màu vàng, đỏ, đen."><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(t['desc'])}"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800&display=swap"><style>body{{margin:0}}</style></head><body>{body(l,img,links,preview)}</body></html>'''
if __name__=='__main__':
    img={f:'img/'+f for f in(BIKE,LOGO,FLEET,RIDE)}
    for l,f in(('vi','index.html'),('en','en.html')):open(f,'w').write(page(l,img,{'/vi/':'index.html','/':'en.html'},True))
    for l in L:
        print(l,len(L[l]['title']),len(L[l]['desc']))
