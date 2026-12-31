"""Bai viet du lich. Chay: python3 posts.py -> posts/*.html va posts/posts.json (dung de dang len WordPress).
Du kien kiem tra ngay 31/12/2026; nguon ghi trong posts/NGUON.md."""
import json,html
SITE='https://dudubike.com';DATE='2026-12-31T20:30:00'
BASE=SITE+'/2026/12/31/'
def u(s):return f'{BASE}{s}/'
VI_CTA='<p><strong>Cần xe cho chuyến đi?</strong> Đu Đu Bike cho thuê VinFast Evo Grand Lite từ 130.000 đồng một ngày khi thuê từ 7 ngày, đổi pin miễn phí tại ba cơ sở, giao xe tận khách sạn miễn phí và không thu cọc. <a href="https://dudubike.com/vi/#price">Xem bảng giá</a> hoặc <a href="https://zalo.me/0843008008">nhắn Zalo 0843 008 008</a>.</p>'
EN_CTA='<p><strong>Need a bike for the trip?</strong> Du Du Bike rents the VinFast Evo Grand Lite from 130,000 VND a day on rentals of 7 days or more, with free battery swaps, free hotel delivery and no deposit. <a href="https://dudubike.com/#price">See prices</a> or <a href="https://wa.me/84843008008">message us on WhatsApp</a>.</p>'
P=[
dict(lang='vi',slug='lich-trinh-da-nang-3-ngay-2-dem',title='Lịch trình Đà Nẵng 3 ngày 2 đêm bằng xe máy điện',
desc='Lịch trình Đà Nẵng 3 ngày 2 đêm tự đi bằng xe máy điện: biển Mỹ Khê, Cầu Rồng, Ngũ Hành Sơn, Hội An. Có giá vé, giờ đi hợp lý và chỗ đổi pin.',
body='''<p>Ba ngày là vừa đủ để tắm biển, xem Cầu Rồng, leo Ngũ Hành Sơn và ăn một bữa tối ở Hội An. Lịch dưới đây xếp theo từng khu, nên mỗi ngày bạn chỉ chạy một hướng.</p>
<h2>Ngày 1: Biển Mỹ Khê và Cầu Rồng</h2>
<p><strong>Buổi chiều:</strong> nhận xe, gửi đồ ở khách sạn rồi ra biển Mỹ Khê. Cả ba cơ sở của Đu Đu Bike đều nằm bên phía biển, nên chạy ra bãi tắm rất nhanh.</p>
<p><strong>Buổi tối:</strong> qua sông Hàn ăn tối và dạo bờ sông. Nếu đúng cuối tuần, ở lại xem Cầu Rồng phun lửa lúc 21:00. Lịch cụ thể có trong bài <a href="%(rong)s">Cầu Rồng phun lửa mấy giờ</a>.</p>
<h2>Ngày 2: Ngũ Hành Sơn và Hội An</h2>
<p><strong>Buổi sáng:</strong> đi Ngũ Hành Sơn sớm cho mát. Theo bảng giá tháng 1/2026 của cổng du lịch Đà Nẵng, vé người lớn ở ngọn Thủy Sơn là 40.000 đồng, động Âm Phủ 20.000 đồng. Có thang máy 15.000 đồng một lượt, nhưng vẫn phải đi bộ thêm một số bậc.</p>
<p><strong>Buổi chiều:</strong> chạy tiếp vào Hội An. Trước khi đi, ghé cơ sở đổi pin đầy, hoặc chắc chắn pin còn từ 80%% trở lên. Xem thêm <a href="%(hoian)s">hướng dẫn đi Hội An bằng xe máy điện</a>.</p>
<h2>Ngày 3: Bảo tàng Chăm và cà phê sáng</h2>
<p>Dành buổi sáng cho Bảo tàng Điêu khắc Chăm, vé 60.000 đồng một người. Các nguồn ghi giờ mở cửa khác nhau, nên bạn xem lại trước khi tới. Sau đó uống cà phê, mua quà rồi trả xe.</p>
<h2>Có nên thêm bán đảo Sơn Trà?</h2>
<p>Sơn Trà rất đẹp, nhưng xe tay ga không được chạy trên các tuyến tham quan ở đây. Bạn đọc kỹ <a href="%(sontra)s">quy định xe lên Sơn Trà</a> trước khi xếp lịch.</p>
<h2>Mẹo nhỏ khi đi xe điện</h2>
<ul><li>Xe chạy khoảng 90–100 km mỗi lần đầy pin. Chở hai người hoặc chạy nhanh thì quãng đường ngắn hơn.</li><li>Đổi pin khi còn trên 15%%. Đừng để cạn.</li><li>Luôn đội mũ bảo hiểm, và mang áo mưa mỏng trong cốp.</li></ul>'''),
dict(lang='vi',slug='da-nang-di-hoi-an-bang-xe-may-dien',title='Đi Hội An từ Đà Nẵng bằng xe máy điện: đường đi, pin và chỗ gửi xe',
desc='Đà Nẵng đi Hội An khoảng 30 km, đi xe máy điện được không? Hướng dẫn đường ven biển, cách tính pin, giờ cấm xe trong phố cổ và lưu ý khi về tối.',
body='''<p><strong>Trả lời nhanh:</strong> đi được. Trung tâm Đà Nẵng cách phố cổ Hội An khoảng 25–35 km tùy điểm xuất phát, cả đi lẫn về khoảng 60 km. Xe đầy pin chạy được khoảng 90–100 km.</p>
<h2>Đường đi đẹp nhất</h2>
<p>Chọn đường ven biển: Võ Nguyên Giáp, nối sang Trường Sa rồi đi thẳng về phía Hội An. Đường rộng, dễ đi, và đi ngang khu Ngũ Hành Sơn nên ghé tham quan rất tiện. Bạn nên tính khoảng một tiếng đến một tiếng rưỡi, vì xe chạy tối đa 48 km/h và kiểu gì cũng có lúc muốn dừng chụp ảnh.</p>
<h2>Tính pin sao cho chắc</h2>
<ul><li>Xuất phát với pin từ 80%% trở lên. Chắc nhất là ghé đổi pin đầy trước khi đi, miễn phí.</li><li>Tới Hội An, nhìn lại mức pin. Lượt về cần ít nhất bằng lượt đi.</li><li>Chở hai người, ngược gió hoặc chạy hết tốc độ sẽ hao pin hơn.</li><li>Đu Đu Bike chưa có điểm đổi pin ở Hội An, nên bạn tính luôn cả đường về.</li></ul>
<h2>Vào phố cổ có được chạy xe không?</h2>
<p>Có giờ cấm. Các cẩm nang du lịch năm 2026 ghi xe máy, kể cả xe máy điện, không được vào lõi phố cổ khoảng 9:00–11:00 và 15:00–21:30. Giờ này có thể đổi theo mùa và dịp lễ, nên bạn nhìn biển báo tại chỗ. Cách dễ nhất là gửi xe ở bãi có vé bên ngoài rồi đi bộ vào.</p>
<h2>Vé tham quan</h2>
<p>Giá vé Hội An trong năm 2026 được các nguồn ghi khác nhau, nên bạn hỏi trực tiếp tại quầy vé chính thức.</p>
<h2>Về buổi tối cần nhớ gì?</h2>
<p>Bật đèn, chạy chậm và mang áo khoác mỏng vì gió biển khá mát. Đã uống rượu bia thì đừng lái, gọi xe về rồi hôm sau quay lại lấy.</p>
<p>Đang xếp lịch cả chuyến? Xem <a href="%(lich)s">lịch trình Đà Nẵng 3 ngày 2 đêm</a>.</p>'''),
dict(lang='vi',slug='cau-rong-phun-lua-may-gio',title='Cầu Rồng phun lửa mấy giờ? Lịch xem và chỗ đứng đẹp',
desc='Cầu Rồng Đà Nẵng phun lửa, phun nước lúc 21:00 tối thứ Bảy, Chủ nhật và dịp lễ lớn. Xem nên tới lúc mấy giờ, đứng ở đâu và gửi xe thế nào.',
body='''<p><strong>Trả lời nhanh:</strong> Cầu Rồng phun lửa rồi phun nước lúc 21:00 tối thứ Bảy, Chủ nhật và các dịp lễ lớn.</p>
<h2>Thứ Sáu có phun lửa không?</h2>
<p>Các nguồn năm 2026 ghi không giống nhau. Có nơi ghi thứ Sáu là lịch thường xuyên, có nơi ghi chỉ vào dịp lễ hoặc mùa cao điểm. Nếu bạn chỉ có một tối để xem, chọn thứ Bảy hoặc Chủ nhật cho chắc.</p>
<h2>Dịp lễ, Tết thì sao?</h2>
<p>Thành phố thường tăng số đêm. Tết Bính Ngọ 2026, cầu phun 10 đêm liền từ 13/2 đến 22/2. Lễ Quốc khánh 2026 phun 6 đêm, từ 28/8 đến 2/9. Lịch Tết Đinh Mùi 2027 thì lúc viết bài này chưa thấy công bố, bạn theo dõi thông báo của thành phố.</p>
<h2>Đứng ở đâu dễ xem?</h2>
<ul><li><strong>Gần đầu rồng, phía bờ đông:</strong> thấy lửa rõ nhất, nhưng dễ ướt khi rồng phun nước.</li><li><strong>Dọc bờ sông Trần Hưng Đạo:</strong> chụp được cả thân cầu và mặt nước.</li><li><strong>Bờ tây, đường Bạch Đằng:</strong> xa hơn, thoáng hơn, hợp với gia đình có bé nhỏ.</li></ul>
<h2>Đi xe máy cần lưu ý gì?</h2>
<p>Tới trước khoảng 30–45 phút, gửi xe ở bãi cách cầu một đoạn rồi đi bộ. Đừng dừng xe trên cầu để xem. Lúc tan thì chờ thêm mười phút, đường sẽ thoáng hơn nhiều.</p>
<p>Còn ngày khác trong chuyến đi? Xem <a href="%(lich)s">lịch trình Đà Nẵng 3 ngày 2 đêm</a>.</p>'''),
dict(lang='vi',slug='xe-tay-ga-xe-may-dien-len-son-tra-duoc-khong',title='Xe tay ga, xe máy điện có được lên bán đảo Sơn Trà không?',
desc='Quy định xe lên bán đảo Sơn Trà năm 2026: xe tay ga không được chạy trên các tuyến tham quan. Xem từng tuyến và cách đi thay thế an toàn.',
body='''<p><strong>Trả lời nhanh:</strong> theo hướng dẫn báo Tuổi Trẻ đăng tháng 8/2026, xe tay ga không được chạy trên các tuyến tham quan ở bán đảo Sơn Trà. Xe máy điện của Đu Đu Bike cũng là xe không có số, nên bạn đừng chạy lên các tuyến này.</p>
<h2>Quy định từng tuyến</h2>
<ul><li><strong>Yết Kiêu – đỉnh Bàn Cờ – Bãi Bắc:</strong> đường một chiều. Không cho xe đạp, xe tay ga và xe trên 24 chỗ.</li><li><strong>Tiên Sa – Suối Ôm – đỉnh Bàn Cờ:</strong> cho xe đạp, xe máy số và người đi bộ. Tháng 8/2026 tuyến này tạm đóng để sửa chữa sau bão.</li><li><strong>Ngã ba Bãi Bắc – cây đa di sản:</strong> chỉ dành cho người đi bộ.</li></ul>
<h2>Vì sao cấm xe tay ga?</h2>
<p>Đường Sơn Trà dốc dài và nhiều cua gắt. Xe tay ga không có số thấp để ghì xe khi đổ đèo, nên phải bóp phanh liên tục và phanh dễ quá nóng.</p>
<h2>Còn chùa Linh Ứng thì sao?</h2>
<p>Tụi mình chưa tìm được văn bản nói rõ xe tay ga trên đoạn đường tới chùa Linh Ứng. Bạn hỏi Ban Quản lý bán đảo Sơn Trà hoặc nhìn biển báo trước khi chạy.</p>
<h2>Muốn lên Sơn Trà thì đi bằng gì?</h2>
<p>Thuê ô tô có tài xế hoặc đi tour là nhẹ nhàng nhất. Xe máy điện thì để dành cho những cung đường hợp hơn: biển Mỹ Khê, đường ven biển Võ Nguyên Giáp, Ngũ Hành Sơn và <a href="%(hoian)s">đường đi Hội An</a>.</p>
<p>Quy định có thể thay đổi, nên bạn kiểm tra lại trước ngày đi.</p>'''),
dict(lang='en',slug='da-nang-3-day-itinerary-electric-motorbike',title='Da Nang 3-Day Itinerary by Electric Motorbike',
desc='A relaxed 3-day Da Nang itinerary by electric motorbike: My Khe Beach, Dragon Bridge, Marble Mountains and Hoi An, with ticket prices and battery tips.',
body='''<p>Three days is enough for the beach, the Dragon Bridge, the Marble Mountains and dinner in Hoi An. This plan groups places by area, so you only ride in one direction each day.</p>
<h2>Day 1: My Khe Beach and the Dragon Bridge</h2>
<p><strong>Afternoon:</strong> pick up your bike, drop your bags and head to My Khe Beach. All three Du Du Bike shops are on the beach side of the river.</p>
<p><strong>Evening:</strong> cross the Han River for dinner. On Saturdays, Sundays and major holidays the Dragon Bridge breathes fire and then water at 21:00. Some sources also list Fridays, but Saturday and Sunday are the safe choice. Stand close to the head and you may get wet.</p>
<h2>Day 2: Marble Mountains and Hoi An</h2>
<p><strong>Morning:</strong> go early, before the heat. The January 2026 price list on the Da Nang tourism portal gives 40,000 VND for adults at Thuy Son, the main mountain, and 20,000 VND for Am Phu Cave. The lift is 15,000 VND each way, and there are still stairs after it.</p>
<p><strong>Afternoon:</strong> carry on to Hoi An. Swap your battery first, or make sure you have at least 80%%. Our guide to <a href="%(ehoian)s">riding from Da Nang to Hoi An</a> covers the route and parking.</p>
<h2>Day 3: Cham sculpture and coffee</h2>
<p>Spend the morning at the Museum of Cham Sculpture, 60,000 VND per person. Published opening hours differ, so check before you go. Then find a good coffee, pick up some gifts and return the bike.</p>
<h2>Should you add Son Tra Peninsula?</h2>
<p>Not on a scooter. According to Tuoi Tre in August 2026, scooters are not allowed on the peninsula's sightseeing routes, because the roads are steep with sharp bends. Our electric bikes have no gears either, so please take a car or a tour for this one.</p>
<h2>Riding tips</h2>
<ul><li>Expect about 90–100 km per full battery, less with two riders or at top speed.</li><li>Come in for a swap before the battery drops below 15%%.</li><li>Always wear a helmet and keep a light raincoat with you.</li><li>New to this? Read <a href="%(elic)s">whether you need a licence</a> first.</li></ul>'''),
dict(lang='en',slug='da-nang-to-hoi-an-by-scooter',title='Da Nang to Hoi An by Electric Motorbike: Route, Battery and Parking',
desc='Can you ride an electric motorbike from Da Nang to Hoi An? Yes. Here is the coastal route, how much battery you need, and where motorbikes are restricted.',
body='''<p><strong>Short answer:</strong> yes. Hoi An is about 25–35 km from central Da Nang depending on where you start, so a round trip is roughly 60 km. A full battery takes you about 90–100 km.</p>
<h2>The best route</h2>
<p>Follow the coast: Vo Nguyen Giap Street, then Truong Sa Street, and straight on towards Hoi An. The road is wide and easy, and it passes the Marble Mountains, which make a good stop. Allow an hour to an hour and a half. The bike tops out at 48 km/h, and you will want to stop for photos.</p>
<h2>How much battery do you need?</h2>
<ul><li>Leave with at least 80%%. A free swap to a full battery before you go is even better.</li><li>Check the level when you arrive. You need as much to get back as you used to get there.</li><li>Two riders, headwind and top speed all use more battery.</li><li>We do not have a swap point in Hoi An, so plan for the ride home.</li></ul>
<h2>Can you ride into the Ancient Town?</h2>
<p>Not all day. Travel guides from 2026 say motorbikes, electric ones included, are kept out of the old centre from around 9:00 to 11:00 and 15:00 to 21:30. Hours can change with the season and on holidays, so follow the signs. The easy option is to use a ticketed parking lot outside and walk in.</p>
<h2>Tickets</h2>
<p>Sources disagree on Hoi An ticket prices for 2026, so ask at an official ticket counter.</p>
<h2>Riding back at night</h2>
<p>Lights on, take it slowly, and bring a light jacket for the sea breeze. If you have been drinking, do not ride. Take a taxi and collect the bike the next day.</p>
<p>Planning the whole trip? See our <a href="%(elich)s">3-day Da Nang itinerary</a>.</p>'''),
dict(lang='en',slug='electric-scooter-licence-vietnam-tourists',title='Do Tourists Need a Licence for an Electric Motorbike in Vietnam?',
desc='When you need a licence to ride an electric motorbike in Vietnam, and when you do not: speed and power limits, minimum age, helmets and insurance.',
body='''<p><strong>Short answer:</strong> it depends on the bike. Electric motorbikes with a motor of up to 4 kW and a design speed of up to 50 km/h do not need a motorbike licence. Riders must be at least 16.</p>
<h2>Where the line is</h2>
<ul><li><strong>Up to 4 kW and up to 50 km/h:</strong> no motorbike licence, minimum age 16.</li><li><strong>Above either limit:</strong> you need a licence, class A1 or higher.</li></ul>
<p>Before you rent from anyone, ask for the bike's top speed and motor power. The shape tells you nothing. Two scooters that look the same can fall on different sides of the line.</p>
<h2>What about the bikes at Du Du Bike?</h2>
<p>We rent the VinFast Evo Grand Lite, with a top speed of 48 km/h. It does not need a motorbike licence, and that includes foreign visitors. You need to be 16 or older.</p>
<h2>No licence does not mean no rules</h2>
<ul><li>Wear a helmet, and so must your passenger.</li><li>Never ride after drinking alcohol.</li><li>Keep to the right and stop at red lights, even when others do not.</li><li>Keep a photo of your passport on your phone.</li></ul>
<h2>Check your travel insurance</h2>
<p>Some policies exclude motorbikes, or only cover you if you hold a licence from home. Ask your insurer before the trip and get the answer in writing.</p>
<h2>First time on a scooter?</h2>
<p>Practise on a quiet street in the morning before you join the traffic. We show every customer how the bike works at pick-up. When you feel ready, try our <a href="%(elich)s">3-day Da Nang itinerary</a>.</p>
<p><em>This is general information, not legal advice. Rules can change.</em></p>''')]
K=dict(lich=0,hoian=1,rong=2,sontra=3,elich=4,ehoian=5,elic=6)
LN={k:u(P[i]['slug']) for k,i in K.items()}
def content(p):return p['body']%LN+'\n'+(VI_CTA if p['lang']=='vi' else EN_CTA)
def links(lang):return [(u(p['slug']),p['title'],p['lang']) for p in P if p['lang']==('vi' if lang=='vi' else 'en')]
if __name__=='__main__':
    json.dump([dict(slug=p['slug'],lang=p['lang'],title=p['title'],meta_description=p['desc'],date=DATE,categories=[1],status='publish',content=content(p)) for p in P],open('posts/posts.json','w'),ensure_ascii=False,indent=1)
    for p in P:
        c=content(p); open(f"posts/{p['slug']}.html",'w').write(f'<!DOCTYPE html><html lang="{p["lang"]}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(p["title"])}</title><meta name="description" content="{html.escape(p["desc"])}"><body style="max-width:42rem;margin:2rem auto;padding:0 1rem;font:17px/1.65 system-ui"><h1>{html.escape(p["title"])}</h1>{c}</body></html>')
        import re;print(p['slug'],len(p['title']),len(p['desc']),len(re.sub('<[^>]+>',' ',c).split()),'tu')
