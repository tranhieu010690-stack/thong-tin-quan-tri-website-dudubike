"""Trang dich vu, bang gia, dia diem (tieng Anh). Chay: python3 landing.py -> pages/ + publish.json + redirects.csv"""
import json,html,re,os,csv
import build,posts
S=build.SITE;e=html.escape
WA=build.WA
def A(slug,t):return f'<a href="{S}/{slug}/">{t}</a>'
HOIAN=posts.LN['ehoian'];LIC=posts.LN['elic'];ITI=posts.LN['elich']
PRICE='''<table><thead><tr><th>Rental length</th><th>Price per day</th><th>Example for one bike</th></tr></thead><tbody><tr><td>1–2 days</td><td>150,000 VND</td><td>2 days: 300,000 VND</td></tr><tr><td>3–6 days</td><td>140,000 VND</td><td>5 days: 700,000 VND</td></tr><tr><td>7 days or more</td><td>130,000 VND</td><td>7 days: 910,000 VND</td></tr><tr><td>One month</td><td>about 70,000 VND</td><td>2,100,000 VND</td></tr></tbody></table>'''
SHOP='<ul>'+''.join(f'<li><a href="{e(build.go(i))}">{s}</a>, phone {build.TEL[i]}</li>' for i,s in enumerate(build.SHOPS))+'</ul>'
P=[
dict(slug='scooter-rental-price',name='Rental prices',title='Scooter Rental Price in Da Nang: Daily, Weekly, Monthly',
 desc='Electric scooter rental price in Da Nang from 70,000 VND a day by the month, 130,000 by the week, 150,000 for a single day. No deposit.',
 h1='Scooter rental prices in Da Nang',lead='From 70,000 VND a day when you rent by the month, 130,000 VND a day by the week. No deposit, free battery swaps and free hotel delivery.',
 body=f'''<h2>Price list</h2>{PRICE}<p>Late return is 20,000 VND per hour. If your plans change, message us before the bike is due.</p>
<h2 id="daily">Daily rental</h2><p>Best for a beach day or a quick look around the city. One day is 150,000 VND. From the third day the daily price drops to 140,000 VND for the whole rental.</p>
<h2 id="weekly">Weekly rental</h2><p>Seven days costs 910,000 VND, only 70,000 VND more than six. A week gives you time for the beach, the Marble Mountains and a day in Hoi An.</p>
<h2>What is included?</h2><ul><li>The VinFast Evo Grand Lite, with a top speed of 50 km/h</li><li>Unlimited free battery swaps at all three shops, so there is no fuel to pay for</li><li>Free delivery to your hotel</li><li>Help on WhatsApp or Zalo from 08:00 to 20:00</li></ul><p>There is no deposit to pay.</p>
<h2>How to compare cheap scooter rentals</h2><p>A low daily price can hide other costs. Before you choose any shop, ask about fuel, late fees, deposit and who pays for repairs. Take photos of the bike before you leave.</p>''',
 faq=[('How much is scooter rental in Da Nang?','At Du Du Bike, 150,000 VND a day for 1–2 days, 140,000 VND for 3–6 days and 130,000 VND from 7 days. A month is 2,100,000 VND.'),('Is there a deposit?','No. You pay the rental price only.'),('Do I pay for charging?','No. Battery swaps are free and unlimited at all three shops.')]),
dict(slug='vinfast-scooter-rental',name='VinFast Evo Grand Lite',title='VinFast Electric Scooter Rental Da Nang | Evo Grand Lite',
 desc='Rent a VinFast Evo Grand Lite in Da Nang. 90–100 km per charge, 50 km/h top speed, free battery swaps at three shops near My Khe Beach.',
 h1='VinFast electric scooter rental in Da Nang',lead='One model, chosen for the city: the VinFast Evo Grand Lite. Quiet, light and simple to ride.',
 body=f'''<h2>The numbers that matter</h2><table><tbody><tr><th>Top speed</th><td>50 km/h</td></tr><tr><th>Range</th><td>About 90–100 km with the upgraded 2.4 kWh battery</td></tr><tr><th>Gears</th><td>None. Twist and go</td></tr><tr><th>Minimum age</th><td>16</td></tr></tbody></table>
<h2>How far does a VinFast electric scooter go?</h2><p>Around 90–100 km on a full battery. Hills, a passenger, headwind and riding flat out all bring that down. For a normal day between the beach and the city, one battery is plenty.</p>
<h2>Charging or swapping?</h2><p>You do not need to find a charger. Come to any of our shops and we change the battery for a full one, free, as often as you like. Come in before it drops below 15%.</p>{SHOP}
<h2>Electric or petrol?</h2><p>Electric wins in the city: no noise, no fuel stops and no hot exhaust next to your leg. For mountain roads such as Son Tra or the Hai Van Pass, this is not the right bike. Take a car or a tour instead.</p>
<h2>Do you need a licence?</h2><p>Not for this model. Other electric scooters are faster or more powerful and do need one. Our <a href="{LIC}">licence guide</a> explains where the line is.</p>''',
 faq=[('Where can I swap the battery?','At 120 Nguyễn Văn Thoại, 14 Thạch Lam or 69A Hà Bổng. Swaps are free.'),('Can two people ride one bike?','Yes, with a helmet each. Expect less range than when riding alone.')]),
dict(slug='hotel-delivery',name='Hotel delivery',title='Free Hotel Delivery Scooter Rental Da Nang | No Deposit',
 desc='Electric scooter rental with free hotel delivery in Da Nang and no deposit. Send your hotel, date and time on WhatsApp and we confirm the time.',
 h1='Free scooter delivery to your hotel in Da Nang',lead='Tell us where you are staying and when you want to ride. Delivery is free and there is no deposit.',
 body='''<h2>What to send us</h2><ul><li>Hotel name and address, or a Google Maps pin</li><li>Date and time you want the bike</li><li>How many bikes and for how many days</li><li>A name and a WhatsApp or Zalo number</li></ul>
<h2>At the handover</h2><ol><li>Check the bike together and take a few photos of it.</li><li>We photograph your passport or ID. The original stays with you.</li><li>We show you how to start, brake and read the battery level.</li><li>Take a short test ride before we leave.</li></ol>
<h2>No deposit scooter rental</h2><p>We do not take a cash deposit and we do not keep your passport. You pay the rental price and that is it.</p>
<h2>Staying close to a shop?</h2><p>If your hotel is around My Khe Beach or An Thuong, walking over is often quicker than waiting. See <a href="https://dudubike.com/#shops">all three shops on the map</a>.</p>''',
 faq=[('How much is delivery?','It is free.'),('How do I book delivery?','Message us on WhatsApp with your hotel, date and time. We reply between 08:00 and 20:00.'),('Can you collect the bike too?','Ask when you book. We will confirm whether pick-up at your hotel is possible for your return time.')]),
dict(slug='monthly-rental',name='Monthly and long-term rental',title='Monthly Scooter Rental Da Nang | Long-Term from 2.1M VND',
 desc='Long-term electric scooter rental in Da Nang for 2,100,000 VND a month, about 70,000 VND a day, with free battery swaps. For remote workers and long stays.',
 h1='Monthly scooter rental in Da Nang',lead='2,100,000 VND a month, about 70,000 VND a day, with free battery swaps the whole time.',
 body='''<h2>When does monthly make sense?</h2><p>At 130,000 VND a day, 17 days already costs 2,210,000 VND. If you are staying longer than 16 days, the monthly price is cheaper.</p>
<table><thead><tr><th>Your stay</th><th>Daily price</th><th>Monthly price</th></tr></thead><tbody><tr><td>14 days</td><td>1,820,000 VND</td><td>2,100,000 VND</td></tr><tr><td>17 days</td><td>2,210,000 VND</td><td>2,100,000 VND</td></tr><tr><td>30 days</td><td>3,900,000 VND</td><td>2,100,000 VND</td></tr></tbody></table>
<h2>Living with an electric scooter</h2><p>You will not need a socket in your apartment. Swap the battery at whichever shop is on your way: 120 Nguyễn Văn Thoại, 14 Thạch Lam or 69A Hà Bổng. If you ride 15 km a day, that is about one swap every five days.</p>
<h2>Good to agree at the start</h2><ul><li>Start and end dates, and what happens if you extend</li><li>Who to call if something on the bike needs fixing</li><li>Where you will park it at night</li></ul>''',
 faq=[('Can I extend my monthly rental?','Message us a few days before it ends and we will check that your bike is free.'),('Is the battery swap still free on a monthly rental?','Yes, as many times as you need, at all three shops.')]),
dict(slug='scooter-rental-my-khe-beach',name='Near My Khe Beach',title='Electric Scooter Rental near My Khe Beach, Da Nang',
 desc='Rent an electric scooter near My Khe Beach. Shops at 69A Hà Bổng and 14 Thạch Lam, from 70,000 VND a day by the month, plus parking and riding tips.',
 h1='Electric scooter rental near My Khe Beach',lead='Two of our shops, 69A Hà Bổng and 14 Thạch Lam, sit in the streets just behind the beach.',
 body=f'''<h2>Which shop is closer?</h2><ul><li><strong>69A Hà Bổng:</strong> the most northern of the three, handy for hotels at the northern end of the beach. <a href="{e(build.go(2))}">Directions</a></li><li><strong>14 Thạch Lam:</strong> better for the middle of My Khe. <a href="{e(build.go(1))}">Directions</a></li></ul>
<h2>A half-day ride from the beach</h2><ol><li>Start early for the sunrise. The beach faces east.</li><li>Ride south along Võ Nguyên Giáp with the sea on your left.</li><li>Stop for coffee in An Thuong.</li><li>Cross the river for lunch, then swim again when the sun is lower.</li></ol>
<h2>Parking at the beach</h2><p>Use a parking area with an attendant and keep the ticket. Take your phone, wallet and passport with you. Do not ride on the sand or the promenade.</p>
<h2>After a swim</h2><p>Rinse off and put shoes on before you ride. Wet feet slip, and sand in your eyes at 40 km/h is no fun.</p>''',
 faq=[('Can I walk from My Khe Beach to your shop?','Yes. 14 Thạch Lam and 69A Hà Bổng are both in the streets behind the beach.'),('Can I rent just for a day at the beach?','Yes. One day is 150,000 VND.')]),
dict(slug='scooter-rental-an-thuong',name='Near An Thuong',title='Scooter Rental An Thuong, Da Nang | Du Du Bike',
 desc='Scooter rental near An Thuong, Da Nang. Pick up an electric VinFast at 120 Nguyễn Văn Thoại, from 70,000 VND a day by the month, free battery swaps.',
 h1='Scooter rental near An Thuong',lead='Our shop at 120 Nguyễn Văn Thoại is right by the An Thuong streets, where many visitors stay, eat and work.',
 body=f'''<h2>Pick up at 120 Nguyễn Văn Thoại</h2><p>This is our busiest shop on Google, with 485 reviews and a 5.0 rating when we checked on 31 December 2026. <a href="{e(build.go(0))}">Get directions</a> or call {build.TEL[0]}.</p>
<h2>Do you need a scooter in An Thuong?</h2><p>Not for dinner. Cafés, restaurants and the beach are walkable. A scooter earns its keep when you want to cross the river, visit the markets or head down the coast.</p>
<h2>Riding in the small streets</h2><ul><li>Go slowly. People step out between parked cars.</li><li>An electric bike is quiet, so use the horn lightly at blind corners.</li><li>Ask your hotel where to park overnight.</li><li>Out for drinks? Leave the bike and walk home.</li></ul>
<h2>Staying for a while?</h2><p>Many people in An Thuong stay for weeks. After 16 days, our {A('monthly-rental','monthly rental')} costs less than paying by the day.</p>''',
 faq=[('Which Du Du Bike shop is closest to An Thuong?','120 Nguyễn Văn Thoại.'),('Can I swap batteries there?','Yes, free, and also at our other two shops.')]),
dict(slug='scooter-rental-ngu-hanh-son',name='To the Marble Mountains',title='Motorbike Rental for Ngu Hanh Son and Marble Mountains',
 desc='Rent an electric motorbike for Ngu Hanh Son and the Marble Mountains. Route from our Da Nang shops, 2026 ticket prices, parking and battery tips.',
 h1='Rent a bike for Ngu Hanh Son and the Marble Mountains',lead='We have no shop in Ngu Hanh Son itself. Pick up near the beach and enjoy the ride south along the coast.',
 body=f'''<h2>How to get there</h2><p>From 120 Nguyễn Văn Thoại, our most southern shop, go to the coast road and turn right. Follow Võ Nguyên Giáp, then Trường Sa, until the mountains appear on your right.</p>
<h2>Tickets</h2><table><tbody><tr><th>Thủy Sơn, the main mountain</th><td>40,000 VND</td></tr><tr><th>Lift, one way</th><td>15,000 VND</td></tr><tr><th>Âm Phủ Cave</th><td>20,000 VND</td></tr></tbody></table><p>Adult prices published in 2026. The lift only takes you part of the way, so expect stairs.</p>
<h2>Make a day of it</h2><p>Go to the mountains first while it is cool, have lunch, then continue to Hoi An in the afternoon. Check our <a href="{HOIAN}">Da Nang to Hoi An guide</a> for battery planning.</p>
<h2>Parking</h2><p>People near the entrance may wave you into a shop to park. Look for the official parking, or agree on the price first.</p>
<h2>Staying in Ngu Hanh Son?</h2><p>We offer {A('hotel-delivery','free delivery to your hotel')}. Remember that battery swaps are at our three shops near My Khe.</p>''',
 faq=[('Is one battery enough for the Marble Mountains?','Yes. A full battery covers about 90–100 km.'),('Do you have a shop in Ngu Hanh Son?','No. The closest is 120 Nguyễn Văn Thoại.')]),
dict(slug='how-to-rent-a-scooter-da-nang',name='How to rent and ride safely',title='How to Rent a Scooter in Da Nang: Guide for Tourists',
 desc='How tourists rent a scooter in Da Nang: documents, licence rules, what to check on the bike, and how to ride safely in local traffic.',
 h1='How to rent a scooter in Da Nang',lead='A short guide for first-time visitors, from booking to your first roundabout.',
 body=f'''<h2>Before you book</h2><ul><li>Decide what you need. City and beach: a light electric scooter is enough.</li><li>Check the licence rules for that exact bike. <a href="{LIC}">They depend on speed and power</a>.</li><li>Ask your travel insurer whether scooters are covered.</li><li>Avoid leaving your original passport with anyone. You may need it.</li></ul>
<h2>Five checks at pick-up</h2><ol><li>Both brakes grip.</li><li>Front light, brake light and indicators work.</li><li>Tyres look good and are not soft.</li><li>The battery or fuel level is what you were told.</li><li>You have photos of every existing scratch.</li></ol>
<h2>Is it safe to ride a scooter in Da Nang?</h2><p>The streets are wide by Vietnamese standards, but any scooter carries risk, more so if you have never ridden one. If you cannot ride, learn somewhere quiet or take a taxi. There is no shame in it.</p>
<ul><li>Keep right and hold a steady speed.</li><li>Look both ways at green lights too.</li><li>Leave space around trucks and buses.</li><li>Slow down in rain, above all on painted lines.</li></ul>
<h2>Renting with us</h2><p>Choose your dates in the <a href="{S}/#book">price calculator</a> and send them on WhatsApp. Pick up at one of three shops or get {A('hotel-delivery','free hotel delivery')}. There is no deposit.</p>{SHOP}''',
 faq=[('Can tourists rent electric scooters in Vietnam?','Yes. Bikes up to 4 kW and 50 km/h do not need a motorbike licence, and riders must be at least 16. Faster or stronger bikes do need one.'),('What documents do I need at Du Du Bike?','Your passport or ID, which we photograph and hand straight back.'),('Where can I rent an electric scooter in Da Nang?','Du Du Bike has shops at 120 Nguyễn Văn Thoại, 14 Thạch Lam and 69A Hà Bổng.')]),
dict(slug='da-nang-travel-guide',name='Da Nang travel guide',title='Da Nang Travel Guide by Scooter | Du Du Bike',
 desc='Da Nang by scooter: what to see near the beach, in the city and along the coast, which roads to avoid, and guides for three days or a Hoi An trip.',
 h1='Da Nang travel guide by scooter',lead='Where to go on two wheels, what to leave for a car, and how to plan your days.',
 body=f'''<h2>Easy rides</h2><ul><li><strong>My Khe Beach:</strong> best at sunrise. {A('scooter-rental-my-khe-beach','Riding and parking near the beach')}</li><li><strong>Dragon Bridge:</strong> fire and water at 21:00 on Saturdays, Sundays and major holidays.</li><li><strong>Marble Mountains:</strong> caves, pagodas and views. {A('scooter-rental-ngu-hanh-son','Route and tickets')}</li><li><strong>Museum of Cham Sculpture:</strong> 60,000 VND, a good plan for a rainy morning.</li></ul>
<h2>A longer day</h2><p>Hoi An is about 25–35 km away. <a href="{HOIAN}">Read the route, battery and parking guide</a>.</p>
<h2>Not on a scooter</h2><p>Scooters are not allowed on the sightseeing routes of Son Tra Peninsula, according to Tuoi Tre in August 2026. We also do not recommend a 50 km/h bike for the Hai Van Pass. Go by car or join a tour.</p>
<h2>Plan your trip</h2><ul><li><a href="{ITI}">Da Nang 3-day itinerary</a></li><li>{A('how-to-rent-a-scooter-da-nang','How to rent a scooter in Da Nang')}</li><li><a href="{LIC}">Do tourists need a licence?</a></li></ul>''',
 faq=[('Is Da Nang easy to explore by scooter?','For most sights in the city and along the beach, yes. Mountain roads are a different story.')])]
R=[('/en/','/'),('/electric-scooter-rental-da-nang/','/'),('/long-term-scooter-rental/','/monthly-rental/'),('/daily-rental/','/scooter-rental-price/#daily'),('/weekly-rental/','/scooter-rental-price/#weekly'),
 ('/da-nang-to-hoi-an-by-scooter/',HOIAN.replace(S,'')),('/electric-scooter-guide-vietnam/',LIC.replace(S,'')),('/2026/04/23/abc/','/2026/04/23/dich-vu-thue-xe-da-nang/')]
def full(p,img):
    b=build.body('en',img,None)
    head=b[:b.index('<section class="hero"')].replace('href="#','href="/#').replace('href="/#top"','href="#top"').replace('class="btn red" href="/#book"',f'class="btn red" href="{S}/#book"')
    foot=b[b.index('<footer>'):b.index('<script type="application/ld+json">')]
    url=f"{S}/{p['slug']}/"
    ld={"@context":"https://schema.org","@graph":[
     {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Du Du Bike","item":S+"/"},{"@type":"ListItem","position":2,"name":p['h1'],"item":url}]},
     {"@type":"FAQPage","inLanguage":"en","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":c}} for a,c in p['faq']]}]}
    more=''.join(f'<li><a href="{S}/{q["slug"]}/">{e(q["name"])}</a></li>' for q in P if q is not p)
    return head+f'''<section class="lead" id="top"><div class="w"><h1>{e(p['h1'])}</h1><p>{e(p['lead'])}</p><div class="acts"><a class="btn red" href="{S}/#book">Work out your price</a><a class="btn line" href="{WA}" target="_blank" rel="noopener">Ask on WhatsApp</a></div></div></section>
<section class="prose"><div class="w"><div class="main">{p['body']}<h2>Quick answers</h2>{''.join(f'<h3>{e(a)}</h3><p>{e(c)}</p>' for a,c in p['faq'])}</div><aside><h2>More from Du Du Bike</h2><ul>{more}</ul></aside></div></section>
'''+foot+f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><script>document.documentElement.lang="en"</script></div>'
IMG={f:f'{S}/wp-content/uploads/2026/12/{f}' for f in(build.BIKE,build.LOGO,build.FLEET,build.RIDE)}
if __name__=='__main__':
    os.makedirs('pages',exist_ok=True); out=[]
    for l,t in build.L.items(): out.append(dict(type='page',slug=t['url'].strip('/') or '(trang chu, page 140)',lang=l,title=t['title'],meta_description=t['desc'],content=build.body(l,IMG,None)))
    for p in P:
        out.append(dict(type='page',slug=p['slug'],lang='en',title=p['title'],meta_description=p['desc'],content=full(p,IMG)))
        print(p['slug'],len(p['title']),len(p['desc']),len(re.sub('<[^>]+>',' ',p['body']).split()),'words')
    for d in out: open(f"pages/{re.sub('[^a-z-]','',d['slug']) if '(' not in d['slug'] else 'home'}.html",'w').write(f'<!DOCTYPE html><html lang="{d["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(d["title"])}</title><meta name="description" content="{e(d["meta_description"])}"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800&display=swap"><style>body{{margin:0}}</style></head><body>{d["content"]}</body></html>')
    json.dump(out,open('publish.json','w'),ensure_ascii=False,indent=1)
    csv.writer(open('redirects.csv','w')).writerows([('from','to')]+R)
