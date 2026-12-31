import json,html,sys
from urllib.parse import quote
import posts
FB='https://www.facebook.com/dudubikedanang';MS='https://m.me/dudubikedanang'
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
'en':dict(url='/',ol='English',
 title='Electric Scooter Rental Da Nang | VinFast from 70K/day',
 desc='Rent a VinFast electric scooter in Da Nang from 70,000 VND/day by the month. No deposit, free hotel delivery, free battery swaps, 3 shops near My Khe Beach.',
 nav=[('bike','The bike'),('price','Prices'),('how','How it works'),('shops','Shops & maps'),('faq','FAQ')],
 book='Book a bike',h1='Electric scooter rental in Da Nang',
 lead='A quiet VinFast electric motorbike, with free battery swaps at all three of our shops. Pick up your bike and ride to the beach.',
 top=['No licence needed', 'No deposit', 'Free delivery', 'Free unlimited battery swaps'],frm='From',lo='70,000',per='VND a day',pn='on monthly rental',see='See prices',
 facts=[('90–100 km','per charge with the upgraded 2.4 kWh battery'),('Unlimited','free battery swaps at all three shops'),('50 km/h','top speed'),('3 shops','in Da Nang')],
 bh='VinFast Evo Grand Lite',bp='Light, almost silent and easy to ride, even if you have never been on an electric bike. Twist, go, park, done.',
 bl=[('No fuel stops','Battery under 15%? Swap it for a full one, free, at any of our three shops.'),('Your passport stays with you','We never keep your original documents. We only take a photo.'),('No motorbike licence needed','That includes foreign visitors. The bike tops out at 50 km/h, and riders must be 16 or older.'),('Real people on chat','Message us on WhatsApp or Zalo from 08:00 to 20:00 and our team will help.')],
 ph='Simple daily prices',pp='The longer you ride, the less you pay. No deposit, free delivery and unlimited battery swaps included.',
 pr=[('1–2 days','150,000'),('3–6 days','140,000'),('7 days or more','130,000')],unit='VND / day',mon='Monthly rental',monv='2,100,000 VND',monp='about 70,000 VND a day',late='Late return: 20,000 VND per hour.',
 ch='Work out your price',days='Number of days',bikes='Number of bikes',date='Pick-up date',shop='Pick-up shop',tot='Estimated total',send='Send booking on WhatsApp',
 long='For a long stay, ask about the monthly price of 2,100,000 VND.',msg='Hi Du Du Bike! I would like to rent {b} bike(s) for {d} day(s), from {t}, pick-up at {s}. Estimated total: {p} VND.',soon='a date to confirm',
 hh='On the road in four steps',hs=[('Message us','Tell us your dates and how many bikes you need.'),('Pick up','Come to the nearest shop, or we bring it to your hotel for free. We show you how the bike works.'),('Ride and swap','Battery getting low? Swap it free at any of our three shops.'),('Bring it back','Return the bike to us. No fuel tank to refill.')],
 qh='Ride the city your way',qp='Mỹ Khê Beach, the Dragon Bridge, Marble Mountains and the coast road are all an easy ride away. Heading to Hội An? Leave with at least 80% battery, or stop by and swap first.',
 sh='Three shops in Da Nang',sp='Choose the one closest to your hotel and tap for directions.',rev='5.0 on Google, {n} reviews',dir='Get directions',swap='Bike rental and free battery swaps',
 fh='Before you ride',faq=[('Do I need a licence to rent an electric motorbike in Da Nang?','The VinFast Evo Grand Lite we rent has a top speed of 50 km/h and does not need a motorbike licence in Vietnam. This applies to foreign visitors too. Riders must be at least 16. Always wear a helmet, and check that your travel insurance covers you.'),('Do you keep my passport?','No. Your original passport always stays with you. We only take a photo of it.'),('How far can I go on one battery?','About 90–100 km with the upgraded 2.4 kWh battery. Hills, two riders and higher speed reduce the range.'),('How much does a battery swap cost?','Nothing. Swaps are free, as many times as you need, at all three shops: 120 Nguyễn Văn Thoại, 14 Thạch Lam and 69A Hà Bổng. Please come in before the battery drops below 15%.'),('Can I ride to Hội An?','Yes. Make sure you leave with at least 80% battery, or swap to a full one before you go.'),('What if I return the bike late?','Late return is 20,000 VND per hour. Send us a message if your plans change.'),('Can you deliver the scooter to my hotel?', 'Yes, and delivery is free. Send us your hotel, date and time on WhatsApp and we confirm when we will be there.'),('Do I have to pay a deposit?','No. There is no deposit, and we do not keep your passport.'),('Which shop is closest to My Khe Beach and An Thuong?', 'For An Thuong, 120 Nguyễn Văn Thoại. For My Khe Beach, 14 Thạch Lam or 69A Hà Bổng.')],
 nh='From our blog',np='Da Nang travel guides',eh='Ready to ride?',ep='Send us your dates and we will get back to you.',call='Call',hours='Support 08:00–20:00 daily',
 alt=['Yellow VinFast Evo Grand Lite electric motorbike for rent in Da Nang','Row of Du Du Bike electric motorbikes for rent in Da Nang','Travellers riding Du Du Bike electric motorbikes in Da Nang'],skip='Skip to content',menu='Language',fan=('Follow us on Facebook', 'See the bikes, the team and new trips on our page, or send us a message there.', 'Open Facebook page', 'Chat on Messenger'),loc='en-US'),
'vi':dict(url='/vi/',ol='Tiếng Việt',
 title='Thuê xe máy điện Đà Nẵng, xe điện VinFast từ 70K/ngày',
 desc='Thuê xe máy điện VinFast tại Đà Nẵng từ 70.000đ/ngày khi thuê tháng. Không cọc, giao khách sạn miễn phí, đổi pin miễn phí. Đặt qua Zalo 0843 008 008.',
 nav=[('bike','Xe'),('price','Bảng giá'),('how','Cách thuê'),('shops','Cơ sở & bản đồ'),('faq','Hỏi đáp')],
 book='Đặt xe',h1='Thuê xe máy điện tại Đà Nẵng',
 lead='VinFast Evo Grand Lite chạy êm, đổi pin miễn phí tại cả ba cơ sở trong thành phố. Nhận xe rồi thẳng ra biển thôi.',
 top=['Không cần bằng lái', 'Không thu cọc', 'Giao xe miễn phí', 'Đổi pin miễn phí không giới hạn'],frm='Chỉ từ',lo='70.000',per='đồng một ngày',pn='khi thuê tháng',see='Xem bảng giá',
 facts=[('90–100 km','mỗi lần đầy pin, với pin nâng cấp 2,4 kWh'),('Không giới hạn','số lần đổi pin miễn phí tại ba cơ sở'),('50 km/h','tốc độ tối đa'),('3 cơ sở','tại Đà Nẵng')],
 bh='VinFast Evo Grand Lite',bp='Xe nhẹ, êm và dễ chạy, kể cả khi bạn chưa đi xe điện bao giờ. Vặn ga là đi, tới nơi là dựng, khỏi lo gì thêm.',
 bl=[('Không cần đổ xăng','Pin dưới 15%? Ghé bất kỳ cơ sở nào trong ba cơ sở để đổi pin đầy miễn phí.'),('Không giữ giấy tờ gốc','Hộ chiếu, căn cước bản gốc luôn ở bên bạn. Tụi mình chỉ chụp ảnh.'),('Không cần bằng lái','Khách nước ngoài cũng vậy. Xe chạy tối đa 50 km/h, người lái phải đủ 16 tuổi.'),('Có người thật hỗ trợ','Nhắn Zalo hoặc WhatsApp từ 08:00 đến 20:00, đội Đu Đu hỗ trợ bạn.')],
 ph='Giá thuê rõ ràng theo ngày',pp='Thuê càng dài, giá càng nhẹ. Không cọc, giao xe miễn phí, đổi pin miễn phí không giới hạn số lần.',
 pr=[('1–2 ngày','150.000'),('3–6 ngày','140.000'),('Từ 7 ngày','130.000')],unit='đồng / ngày',mon='Thuê tháng',monv='2.100.000 đồng',monp='khoảng 70.000 đồng một ngày',late='Trả trễ: 20.000 đồng mỗi giờ.',
 ch='Tính nhanh tiền thuê',days='Số ngày',bikes='Số xe',date='Ngày nhận xe',shop='Cơ sở nhận xe',tot='Tạm tính',send='Gửi đặt xe qua WhatsApp',
 long='Bạn thuê dài ngày? Hỏi giá tháng 2.100.000 đồng nhé.',msg='Chào Đu Đu Bike! Mình muốn thuê {b} xe trong {d} ngày, từ {t}, nhận tại {s}. Tạm tính: {p} đồng.',soon='ngày sẽ báo sau',
 hh='Bốn bước là lên đường',hs=[('Nhắn tin','Cho tụi mình biết ngày thuê và số xe.'),('Nhận xe','Ghé cơ sở gần nhất, hoặc tụi mình giao tận khách sạn miễn phí. Có người hướng dẫn chạy xe.'),('Đi chơi và đổi pin','Pin gần hết? Đổi miễn phí tại cả ba cơ sở.'),('Trả xe','Mang xe về cơ sở, khỏi phải đổ đầy bình xăng.')],
 qh='Dạo phố theo cách của bạn',qp='Biển Mỹ Khê, Cầu Rồng, Ngũ Hành Sơn hay cung đường biển đều gần. Đi Hội An thì nhớ xuất phát với pin từ 80% trở lên, hoặc ghé đổi pin trước cho chắc.',
 sh='Ba cơ sở tại Đà Nẵng',sp='Chọn cơ sở gần chỗ bạn ở nhất rồi bấm chỉ đường.',rev='5,0 trên Google, {n} đánh giá',dir='Chỉ đường',swap='Thuê xe và đổi pin miễn phí',
 fh='Trước khi lên xe',faq=[('Thuê xe máy điện ở Đà Nẵng có cần bằng lái không?','Xe VinFast Evo Grand Lite bên mình có tốc độ tối đa 50 km/h và không cần bằng lái, kể cả với khách nước ngoài. Người lái phải đủ 16 tuổi và luôn đội mũ bảo hiểm.'),('Có phải để lại giấy tờ không?','Không. Tụi mình không giữ giấy tờ gốc, chỉ chụp ảnh hộ chiếu hoặc căn cước.'),('Một lần đầy pin đi được bao xa?','Khoảng 90–100 km với pin nâng cấp 2,4 kWh. Đi đường dốc, chở hai người hoặc chạy nhanh thì quãng đường sẽ ngắn hơn.'),('Đổi pin mất bao nhiêu tiền?','Hoàn toàn miễn phí, không giới hạn số lần, tại cả ba cơ sở: 120 Nguyễn Văn Thoại, 14 Thạch Lam và 69A Hà Bổng. Bạn nhớ ghé trước khi pin xuống dưới 15%.'),('Đi Hội An được không?','Được. Bạn xuất phát với pin từ 80% trở lên, hoặc đổi pin đầy trước khi đi.'),('Trả xe trễ thì sao?','Phí trả trễ là 20.000 đồng mỗi giờ. Đổi lịch thì nhắn tụi mình một tiếng nhé.'),('Có giao xe máy điện tới khách sạn không?', 'Có, và giao miễn phí. Bạn nhắn tên khách sạn, ngày và giờ qua Zalo, tụi mình xác nhận giờ giao.'),('Thuê xe có phải đặt cọc không?','Không. Tụi mình không thu tiền cọc và cũng không giữ giấy tờ gốc.'),('Cơ sở nào gần biển Mỹ Khê và khu An Thượng nhất?', 'Gần An Thượng thì ghé 120 Nguyễn Văn Thoại. Gần biển Mỹ Khê thì ghé 14 Thạch Lam hoặc 69A Hà Bổng.')],
 nh='Tin tức',np='Kinh nghiệm du lịch Đà Nẵng',eh='Sẵn sàng lên đường chưa?',ep='Gửi ngày thuê, tụi mình sẽ phản hồi bạn.',call='Gọi',hours='Hỗ trợ 08:00–20:00 mỗi ngày',
 alt=['Xe máy điện VinFast Evo Grand Lite màu vàng cho thuê tại Đà Nẵng','Dàn xe máy điện Đu Đu Bike cho thuê tại Đà Nẵng','Khách chạy xe máy điện Đu Đu Bike trên phố Đà Nẵng'],skip='Đến nội dung',menu='Ngôn ngữ',fan=('Theo dõi fanpage Đu Đu Bike', 'Xem xe, đội ngũ và những chuyến đi mới, hoặc nhắn tin cho tụi mình ngay trên fanpage.', 'Mở fanpage', 'Nhắn Messenger'),loc='vi-VN'),
'ko':dict(url='/ko/',ol='한국어',iso=1,
 title='다낭 전기 오토바이 렌트·스쿠터 대여 | 하루 7만 동부터',
 desc='다낭에서 VinFast 전기 오토바이를 월 렌트 기준 하루 70,000동부터 빌리세요. 보증금 없음, 호텔 무료 배달, 배터리 교환 무료, 다낭 시내 매장 3곳. WhatsApp으로 예약하세요.',
 nav=[('bike','오토바이'),('price','요금'),('how','이용 방법'),('shops','매장·지도'),('faq','자주 묻는 질문')],
 book='예약하기',h1='다낭 전기 오토바이 렌트',
 lead='조용하게 달리는 VinFast Evo Grand Lite. 매장 세 곳 어디서나 배터리를 무료로 교환해 드려요. 오토바이를 받아 바로 해변으로 떠나 보세요.',
 top=['면허 필요 없음', '보증금 없음', '무료 배달', '배터리 교환 무료·무제한'],frm='하루',lo='70,000',per='동부터',pn='월 단위 렌트 기준',see='요금 보기',
 facts=[('90–100 km','2.4 kWh 업그레이드 배터리 1회 충전 기준'),('무제한','매장 세 곳에서 배터리 무료 교환'),('50 km/h','최고 속도'),('매장 3곳','다낭 시내')],
 bh='VinFast Evo Grand Lite',bp='가볍고 조용해서 전기 오토바이가 처음이어도 쉽게 탈 수 있어요. 손잡이를 돌리면 출발, 도착하면 세우기만 하면 돼요.',
 bl=[('주유할 필요가 없어요','배터리가 15% 아래로 내려갔나요? 매장 세 곳 어디서나 완충 배터리로 무료 교환해 드려요.'),('여권은 직접 보관하세요','신분증 원본은 맡지 않아요. 사진만 찍어요.'),('오토바이 면허가 필요 없어요','외국인 여행객도 마찬가지예요. 최고 속도는 50 km/h이고, 만 16세 이상만 운전할 수 있어요.'),('직원이 직접 답해요','08:00부터 20:00까지 WhatsApp이나 Zalo로 연락 주시면 도와드려요.')],
 ph='알기 쉬운 하루 요금',pp='오래 빌릴수록 하루 요금이 내려가요. 보증금 없이 무료 배달, 배터리 무제한 교환까지 포함이에요.',
 pr=[('1–2일','150,000'),('3–6일','140,000'),('7일 이상','130,000')],unit='동 / 일',mon='월 단위 렌트',monv='2,100,000동',monp='하루 약 70,000동',late='반납이 늦으면 시간당 20,000동이 추가돼요.',
 ch='예상 요금 계산',days='대여 일수',bikes='대수',date='받는 날짜',shop='받는 매장',tot='예상 합계',send='WhatsApp으로 예약 보내기',
 long='오래 머무르세요? 월 요금 2,100,000동도 문의해 주세요.',msg='안녕하세요, Du Du Bike! 오토바이 {b}대를 {d}일 동안 빌리고 싶어요. 받는 날짜: {t}. 매장: {s}. 예상 합계: {p}동.\n(EN: {b} bike(s), {d} day(s), pick-up {u}, {s}, {p} VND)',soon='추후 안내',
 hh='네 단계면 출발',hs=[('메시지 보내기','날짜와 필요한 대수를 알려 주세요.'),('오토바이 받기','가까운 매장으로 오시거나, 호텔에서 무료로 받으세요. 타는 방법을 알려 드려요.'),('타고, 교환하고','배터리가 얼마 안 남았나요? 매장 세 곳 어디서나 무료로 교환하세요.'),('반납하기','매장으로 가져오시면 끝이에요. 기름을 채울 필요가 없어요.')],
 qh='내 마음대로 다낭 한 바퀴',qp='미케 해변, 용다리, 오행산, 해안 도로까지 모두 가볍게 다녀올 수 있어요. 호이안에 가신다면 배터리 80% 이상으로 출발하거나, 먼저 매장에 들러 교환하세요.',
 sh='다낭 매장 세 곳',sp='숙소에서 가장 가까운 매장을 골라 길찾기를 눌러 주세요.',rev='Google 평점 5.0, 리뷰 {n}개',dir='길찾기',swap='오토바이 렌트, 배터리 무료 교환',
 fh='타기 전에 확인하세요',faq=[('다낭에서 전기 오토바이를 빌리려면 면허가 필요한가요?','저희가 빌려 드리는 VinFast Evo Grand Lite는 최고 속도가 50 km/h라서 베트남에서 오토바이 면허가 필요 없어요. 외국인 여행객도 마찬가지예요. 만 16세 이상이어야 하고, 헬멧은 꼭 써 주세요. 가입한 여행자 보험이 적용되는지도 확인해 주세요.'),('여권을 맡겨야 하나요?','아니요. 여권 원본은 항상 직접 가지고 계세요. 저희는 사진만 찍어요.'),('배터리 하나로 얼마나 갈 수 있나요?','2.4 kWh 업그레이드 배터리로 약 90–100 km를 갈 수 있어요. 언덕길, 2인 탑승, 빠른 속도에서는 거리가 줄어들어요.'),('배터리 교환 비용은 얼마인가요?','무료이고 횟수 제한도 없어요. 120 Nguyễn Văn Thoại, 14 Thạch Lam, 69A Hà Bổng 매장 세 곳 모두에서 교환할 수 있어요. 배터리가 15% 아래로 내려가기 전에 들러 주세요.'),('호이안까지 갈 수 있나요?','네. 배터리 80% 이상으로 출발하거나, 출발 전에 완충 배터리로 교환하세요.'),('반납이 늦어지면 어떻게 되나요?','시간당 20,000동이 추가돼요. 일정이 바뀌면 메시지로 알려 주세요.'),('호텔로 오토바이를 배달해 주나요?', '네, 무료로 배달해 드려요. WhatsApp으로 호텔 이름, 날짜, 시간을 보내 주시면 배달 시간을 확인해 드릴게요.'),('보증금이 있나요?','아니요. 보증금은 받지 않고, 여권 원본도 맡지 않아요.'),('미케비치와 안트엉에서 가까운 매장은 어디인가요?', '안트엉은 120 Nguyễn Văn Thoại, 미케비치는 14 Thạch Lam 또는 69A Hà Bổng 매장이 가까워요.')],
 nh='블로그',np='다낭 여행 가이드 (영어)',eh='떠날 준비 되셨나요?',ep='날짜를 보내 주시면 답장드릴게요.',call='전화',hours='매일 08:00–20:00 상담',
 alt=['다낭에서 빌릴 수 있는 노란색 VinFast Evo Grand Lite 전기 오토바이','다낭 Du Du Bike 전기 오토바이들','다낭에서 Du Du Bike 전기 오토바이를 타는 여행객'],skip='본문으로 이동',menu='언어',fan=('페이스북에서 만나요', '페이지에서 오토바이와 팀, 새로운 여행 소식을 보고 메시지도 보내 보세요.', '페이스북 페이지 열기', '메신저로 문의'),loc='ko-KR'),
'zh-Hans':dict(url='/zh/',ol='中文',iso=1,
 title='岘港电动摩托车租赁 | Du Du Bike 每天7万越南盾起',
 desc='在岘港租VinFast电动摩托车，包月低至每天70,000越南盾。无需押金，免费送车到酒店，免费换电池，市内三家门店。通过WhatsApp即可轻松预订。',
 nav=[('bike','车型'),('price','价格'),('how','租车流程'),('shops','门店与地图'),('faq','常见问题')],
 book='立即预订',h1='岘港电动摩托车租赁',
 lead='VinFast Evo Grand Lite，骑行安静，三家门店均可免费换电池。取了车，直接去海边吧。',
 top=['无需驾照', '无需押金', '免费送车', '免费换电池，不限次数'],frm='每天',lo='70,000',per='越南盾起',pn='按包月计算',see='查看价格',
 facts=[('90–100 公里','升级版2.4 kWh电池，每次满电续航'),('不限次数','三家门店均可免费换电池'),('50 公里/小时','最高时速'),('3 家门店','均在岘港')],
 bh='VinFast Evo Grand Lite',bp='车身轻便，几乎没有噪音，第一次骑电动摩托车也容易上手。拧动把手就走，到了停好就行。',
 bl=[('不用加油','电量低于15%？到三家门店中的任意一家，免费换上满电电池。'),('护照自己保管','我们不扣押证件原件，只拍照留存。'),('无需摩托车驾照','外国游客也一样。最高时速50公里，骑行者须年满16岁。'),('真人客服','每天08:00至20:00，通过WhatsApp或Zalo联系我们，团队会为您解答。')],
 ph='价格清楚，按天计算',pp='租得越久，每天越便宜。无需押金，免费送车，电池免费更换且不限次数。',
 pr=[('1–2 天','150,000'),('3–6 天','140,000'),('7 天及以上','130,000')],unit='越南盾 / 天',mon='包月',monv='2,100,000 越南盾',monp='约合每天70,000越南盾',late='逾期还车：每小时20,000越南盾。',
 ch='估算租金',days='租车天数',bikes='租车数量',date='取车日期',shop='取车门店',tot='预计总价',send='通过WhatsApp发送预订',
 long='打算长租？欢迎咨询包月价2,100,000越南盾。',msg='您好，Du Du Bike！我想租{b}辆车，共{d}天。取车日期：{t}。取车门店：{s}。预计总价：{p}越南盾。\n(EN: {b} bike(s), {d} day(s), pick-up {u}, {s}, {p} VND)',soon='待定',
 hh='四步就能出发',hs=[('发消息','告诉我们租车日期和数量。'),('取车','到最近的门店，或由我们免费送到酒店。我们会教您怎么骑。'),('骑行和换电池','电量不多了？三家门店都可以免费更换。'),('还车','把车骑回门店就好，不用加满油。')],
 qh='按自己的节奏逛岘港',qp='美溪海滩、龙桥、五行山和海滨公路，骑车都很方便。去会安的话，出发时电量最好在80%以上，或者先到店换一块电池。',
 sh='岘港三家门店',sp='选择离酒店最近的门店，点击即可导航。',rev='Google评分5.0，{n}条评价',dir='导航前往',swap='租车及免费换电池',
 fh='出发前须知',faq=[('在岘港租电动摩托车需要驾照吗？','我们出租的VinFast Evo Grand Lite最高时速50公里，在越南无需摩托车驾照，外国游客也一样。骑行者须年满16岁，并全程佩戴头盔。请同时确认您的旅行保险是否涵盖骑行。'),('需要押护照吗？','不需要。护照原件始终由您自己保管，我们只拍一张照片。'),('一块电池能骑多远？','升级版2.4 kWh电池约可骑行90–100公里。上坡、载人或高速骑行会缩短续航。'),('换电池要多少钱？','免费，而且不限次数。三家门店均可更换：120 Nguyễn Văn Thoại、14 Thạch Lam和69A Hà Bổng。请在电量降到15%之前到店。'),('可以骑到会安吗？','可以。出发时请确保电量在80%以上，或先换一块满电电池。'),('还车晚了怎么办？','逾期每小时收取20,000越南盾。如果行程有变，请发消息告诉我们。'),('可以把车送到酒店吗？', '可以，而且免费。请通过WhatsApp告诉我们酒店名称、日期和时间，我们会确认送车时间。'),('需要付押金吗？','不需要。我们不收押金，也不扣押护照原件。'),('哪家门店离美溪海滩和安上区最近？', '安上（An Thượng）一带请去120 Nguyễn Văn Thoại；美溪海滩附近请去14 Thạch Lam或69A Hà Bổng。')],
 nh='博客',np='岘港旅行指南（英文）',eh='准备好出发了吗？',ep='把日期发给我们，我们会尽快回复。',call='电话',hours='客服时间：每天08:00–20:00',
 alt=['岘港出租的黄色VinFast Evo Grand Lite电动摩托车','岘港Du Du Bike的一排电动摩托车','游客在岘港骑Du Du Bike电动摩托车'],skip='跳到正文',menu='语言',fan=('关注我们的Facebook主页', '在主页上看车、认识团队、了解新行程，也可以直接给我们留言。', '打开Facebook主页', 'Messenger聊天'),loc='zh-CN'),
'ru':dict(url='/ru/',ol='Русский',iso=1,
 title='Аренда электроскутера и байка в Дананге от 70 000 донгов в день',
 desc='Электробайки VinFast в Дананге от 70 000 донгов в день при аренде на месяц. Без залога, бесплатная доставка в отель и замена батареи. Бронь в WhatsApp.',
 nav=[('bike','Байк'),('price','Цены'),('how','Как арендовать'),('shops','Адреса и карта'),('faq','Вопросы')],
 book='Забронировать',h1='Аренда электробайка в Дананге',
 lead='Тихий VinFast Evo Grand Lite и бесплатная замена батареи во всех трёх пунктах. Забирайте байк и поезжайте к морю.',
 top=['Права не нужны', 'Без залога', 'Бесплатная доставка', 'Замена батареи бесплатно и без ограничений'],frm='От',lo='70 000',per='донгов в день',pn='при аренде на месяц',see='Смотреть цены',
 facts=[('90–100 км','на одном заряде с усиленной батареей 2,4 кВт·ч'),('Без лимита','бесплатная замена батареи во всех трёх пунктах'),('50 км/ч','максимальная скорость'),('3 пункта','в Дананге')],
 bh='VinFast Evo Grand Lite',bp='Лёгкий, почти бесшумный и простой в управлении, даже если вы впервые садитесь на электробайк. Повернули ручку и поехали.',
 bl=[('Не нужно заправляться','Заряд ниже 15%? Бесплатно поменяйте батарею на полную в любом из трёх пунктов.'),('Паспорт остаётся у вас','Мы не берём оригиналы документов в залог, только делаем фото.'),('Мотоциклетные права не нужны','Иностранцам тоже. Максимальная скорость 50 км/ч, водителю должно быть не меньше 16 лет.'),('Отвечают живые люди','Пишите в WhatsApp или Zalo с 08:00 до 20:00, и мы поможем.')],
 ph='Понятные цены за день',pp='Чем дольше аренда, тем дешевле день. Без залога, с бесплатной доставкой и заменой батареи без ограничений.',
 pr=[('1–2 дня','150 000'),('3–6 дней','140 000'),('От 7 дней','130 000')],unit='донгов / день',mon='Аренда на месяц',monv='2 100 000 донгов',monp='около 70 000 донгов в день',late='Возврат с опозданием: 20 000 донгов за каждый час.',
 ch='Рассчитать стоимость',days='Количество дней',bikes='Количество байков',date='Дата получения',shop='Пункт получения',tot='Примерная сумма',send='Отправить бронь в WhatsApp',
 long='Приехали надолго? Спросите про цену за месяц: 2 100 000 донгов.',msg='Здравствуйте, Du Du Bike! Хочу арендовать электробайк. Байков: {b}. Дней: {d}. Дата получения: {t}. Пункт: {s}. Примерная сумма: {p} донгов.\n(EN: {b} bike(s), {d} day(s), pick-up {u}, {s}, {p} VND)',soon='уточню позже',
 hh='Четыре шага, и вы в пути',hs=[('Напишите нам','Сообщите даты и сколько байков вам нужно.'),('Заберите байк','Приходите в ближайший пункт, или мы бесплатно привезём байк в отель. Покажем, как им управлять.'),('Катайтесь и меняйте батарею','Заряд заканчивается? Бесплатно поменяйте батарею в любом из трёх пунктов.'),('Верните байк','Просто привезите его к нам. Заправлять бак не нужно.')],
 qh='Дананг в вашем ритме',qp='Пляж Микхе, мост Дракона, Мраморные горы и дорога вдоль моря: до всего легко доехать. Собираетесь в Хойан? Выезжайте с зарядом не меньше 80% или сначала заезжайте к нам поменять батарею.',
 sh='Три пункта в Дананге',sp='Выберите ближайший к отелю и нажмите, чтобы построить маршрут.',rev='5,0 в Google, отзывов: {n}',dir='Построить маршрут',swap='Аренда байков и бесплатная замена батареи',
 fh='Перед поездкой',faq=[('Нужны ли права для аренды электробайка в Дананге?','Максимальная скорость нашего VinFast Evo Grand Lite 50 км/ч, и мотоциклетные права для него во Вьетнаме не нужны. Это касается и иностранцев. Водителю должно быть не меньше 16 лет. Всегда надевайте шлем и проверьте, что ваша туристическая страховка покрывает такие поездки.'),('Вы забираете паспорт в залог?','Нет. Оригинал паспорта всегда остаётся у вас, мы только делаем фото.'),('Сколько можно проехать на одной батарее?','Около 90–100 км с усиленной батареей 2,4 кВт·ч. На подъёмах, вдвоём и на высокой скорости запас хода меньше.'),('Сколько стоит замена батареи?','Нисколько. Меняем бесплатно и сколько угодно раз во всех трёх пунктах: 120 Nguyễn Văn Thoại, 14 Thạch Lam и 69A Hà Bổng. Заезжайте, пока заряд не опустился ниже 15%.'),('Можно ли доехать до Хойана?','Да. Выезжайте с зарядом не меньше 80% или перед поездкой поменяйте батарею на полную.'),('Что, если я верну байк позже?','Каждый час опоздания стоит 20 000 донгов. Если планы изменились, напишите нам.'),('Можно ли заказать байк с доставкой в отель?', 'Да, доставка бесплатная. Напишите нам в WhatsApp название отеля, дату и время, и мы подтвердим, когда приедем.'),('Нужно ли оставлять залог?','Нет. Мы не берём денежный залог и не забираем паспорт.'),('Какой пункт ближе к пляжу Микхе и району Ан Тхыонг?', 'К Ан Тхыонг ближе 120 Nguyễn Văn Thoại, к пляжу Микхе 14 Thạch Lam или 69A Hà Bổng.')],
 nh='Блог',np='Гиды по Данангу на английском',eh='Готовы ехать?',ep='Пришлите даты, и мы вам ответим.',call='Звонок',hours='На связи ежедневно 08:00–20:00',
 alt=['Жёлтый электробайк VinFast Evo Grand Lite для аренды в Дананге','Электробайки Du Du Bike для аренды в Дананге','Туристы едут на электробайках Du Du Bike в Дананге'],skip='К содержанию',menu='Язык',fan=('Мы в Facebook', 'На странице можно посмотреть байки, команду и новые поездки или написать нам.', 'Открыть страницу', 'Написать в Messenger'),loc='ru-RU')}
CSS=open('style.css').read()
SVC=[('scooter-rental-price','Scooter rental prices'),('vinfast-scooter-rental','VinFast electric scooter rental'),('hotel-delivery','Scooter delivery to your hotel'),('monthly-rental','Monthly scooter rental'),('scooter-rental-my-khe-beach','Scooter rental near My Khe Beach'),('scooter-rental-an-thuong','Scooter rental near An Thuong'),('da-nang-travel-guide','Da Nang travel guide by scooter')]
def body(l,img,links,preview=False):
    t=L[l];e=html.escape
    links=links or {x['url']:x['url'] for x in L.values()}
    def I(f,a,w,h,x='loading="lazy"'):return f'<img src="{img[f]}" alt="{e(a)}" width="{w}" height="{h}" decoding="async" {x}>'
    nav=''.join(f'<a href="#{a}">{e(b)}</a>' for a,b in t['nav'])
    langs=''.join(f'<a href="{links[x["url"]]}" hreflang="{k}" lang="{k}"{" aria-current=page" if k==l else ""}>{x["ol"]}</a>' for k,x in L.items())
    gl={'zh-Hans':'zh-CN'}.get(l,l)
    shops=''
    fbox='' if l in('zh-Hans','ru') or preview else f'<iframe src="https://www.facebook.com/plugins/page.php?href={quote(FB,safe="")}&amp;tabs=timeline&amp;width=500&amp;height=420&amp;small_header=true&amp;adapt_container_width=true" title="Facebook: Đu Đu Bike" loading="lazy"></iframe>'
    for i,s in enumerate(SHOPS):
        m=(f'<div class="nomap"><b>{s}</b><span>Google Maps chạy trên website thật</span></div>' if preview else
           f'<iframe src="{e(embed(i,gl))}" title="Google Maps: Đu Đu Bike, {s}, Đà Nẵng" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>')
        shops+=f'<article>{m}<h3>{s}</h3><p>Đà Nẵng. {e(t["swap"])}<br><a href="{place(i)}" target="_blank" rel="noopener">{e(t["rev"].format(n=MAP[i][1]))}</a><br><a href="tel:{tel(i)}">{TEL[i]}</a></p><a class="btn dark" href="{e(go(i))}" target="_blank" rel="noopener">{e(t["dir"])}</a></article>'
    ld=[{"@context":"https://schema.org","@graph":[
      {"@type":"Organization","@id":SITE+"/#org","name":"Đu Đu Bike","alternateName":["Du Du Bike","Đu Đu e-Bike Rental"],"url":SITE+"/","logo":SITE+"/wp-content/uploads/2026/04/Decal-Tron-1.png","email":"thuexedudubike@gmail.com","telephone":["+84843008008","+84966329777"],"sameAs":["https://www.facebook.com/dudubikedanang"]},
      *[{"@type":"AutoRental","@id":f"{SITE}/#shop{i+1}","name":f"Đu Đu Bike – {s}","url":SITE+t['url'],"image":SITE+"/wp-content/uploads/2026/04/thuexe1.jpg","telephone":tel(i),"priceRange":"70,000–150,000 VND/day","address":{"@type":"PostalAddress","streetAddress":s,"addressLocality":"Đà Nẵng","addressCountry":"VN"},"hasMap":place(i),"geo":{"@type":"GeoCoordinates","latitude":MAP[i][2],"longitude":MAP[i][3]},"parentOrganization":{"@id":SITE+"/#org"},**({"openingHours":"Mo-Su 08:00-20:00"} if i==0 else {})} for i,s in enumerate(SHOPS)],
      {"@type":"FAQPage","inLanguage":l,"mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in t['faq']]}]}]
    js={**{k:t[k] for k in('msg','soon','loc')},'iso':t.get('iso',0)}
    alt=[(k,SITE+x['url']) for k,x in L.items()]+[('x-default',SITE+'/')]
    head='' if preview else "<script>document.documentElement.lang="+json.dumps(l)+";for(const[l,u]of "+json.dumps(alt)+"){const a=document.createElement('link');a.rel='alternate';a.hreflang=l;a.href=u;document.head.append(a)}</script>"
    return f'''<div class="dd" lang="{l}"><style>{CSS}</style>
<a class="skip" href="#top">{e(t['skip'])}</a>
<header><div class="w"><a class="logo" href="{links[t['url']]}">{I(LOGO,'Đu Đu Bike',52,52,'')}<b>Đu Đu Bike</b></a><nav aria-label="Menu">{nav}</nav><details class="lang"><summary aria-label="{e(t['menu'])}: {t['ol']}">{t['ol']}</summary><div>{langs}</div></details><a class="btn red" href="#book">{e(t['book'])}</a></div></header>
<section class="hero" id="top"><div class="w"><div><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p><ul class="top">{''.join(f'<li><b>{e(a)}</b></li>' for a in t['top'])}</ul><div class="from"><span>{e(t['frm'])}</span><strong>{t['lo']}</strong><span>{e(t['per'])}</span><small>{e(t['pn'])}</small></div><div class="acts"><a class="btn red" href="#book">{e(t['book'])}</a><a class="btn line" href="#price">{e(t['see'])}</a></div></div>{I(BIKE,t['alt'][0],677,900,'fetchpriority="high"')}</div></section>
<section class="facts"><dl class="w">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in t['facts'])}</dl></section>
<section class="bike" id="bike"><div class="pic">{I(FLEET,t['alt'][1],1600,1200)}</div><div class="txt"><h2>{e(t['bh'])}</h2><p>{e(t['bp'])}</p><ul>{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in t['bl'])}</ul></div></section>
<section class="price" id="price"><div class="w"><div><h2>{e(t['ph'])}</h2><p>{e(t['pp'])}</p><ul>{''.join(f'<li><span>{e(a)}</span><span><strong>{b}</strong> {e(t["unit"])}</span></li>' for a,b in t['pr'])}<li class="mon"><span>{e(t['mon'])}</span><span><strong>{t['monv']}</strong><br>{e(t['monp'])}</span></li></ul><p class="small">{e(t['late'])}</p></div>
<form id="book"><h2>{e(t['ch'])}</h2><div class="two"><label for="dd-days">{e(t['days'])}<input id="dd-days" type="number" inputmode="numeric" min="1" max="90" value="3"></label><label for="dd-bikes">{e(t['bikes'])}<input id="dd-bikes" type="number" inputmode="numeric" min="1" max="30" value="1"></label></div><label for="dd-date">{e(t['date'])}<input id="dd-date" type="date"></label><label for="dd-shop">{e(t['shop'])}<select id="dd-shop">{''.join(f'<option>{s}</option>' for s in SHOPS)}</select></label><p class="total" aria-live="polite"><span>{e(t['tot'])}</span><strong><span id="dd-total">{(3*140000*1).__format__(',').replace(',',t['pr'][0][1][3])}</span> VND</strong></p><p class="small" id="dd-long" hidden>{e(t['long'])}</p><a class="btn red" id="dd-send" href="{WA}" target="_blank" rel="noopener">{e(t['send'])}</a><p class="small">Zalo: <a href="https://zalo.me/0843008008">0843 008 008</a>. {e(t['call'])}: <a href="tel:+84966329777">0966 329 777</a></p></form></div></section>
<section class="how" id="how"><div class="w"><h2>{e(t['hh'])}</h2><ol>{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in t['hs'])}</ol></div></section>
<section class="ride">{I(RIDE,t['alt'][2],1600,1200)}<div><h2>{e(t['qh'])}</h2><p>{e(t['qp'])}</p></div></section>
<section class="shops" id="shops"><div class="w"><h2>{e(t['sh'])}</h2><p>{e(t['sp'])}</p><div class="three">{shops}</div></div></section>
<section class="faq" id="faq"><div class="w"><h2>{e(t['fh'])}</h2><div>{''.join(f'<details{" open" if i==0 else ""}><summary>{e(a)}</summary><p>{e(b)}</p></details>' for i,(a,b) in enumerate(t['faq']))}</div></div></section>
<section class="fan" id="fanpage"><div class="w"><div><h2>{e(t['fan'][0])}</h2><p>{e(t['fan'][1])}</p><div class="acts"><a class="btn dark" href="{FB}" target="_blank" rel="noopener">{e(t['fan'][2])}</a><a class="btn line" href="{MS}" target="_blank" rel="noopener">{e(t['fan'][3])}</a></div></div>{fbox}</div></section>
<section class="news"><div class="w"><div><h2>{e(t['nh'])}</h2><p>{e(t['np'])}</p></div><ul>{''.join(f'<li><a href="{x}" lang="{z}">{e(y)}</a></li>' for x,y,z in posts.links(l)+([(SITE+'/'+a+'/',b,'en') for a,b in SVC] if l=='en' else []))}</ul></div></section>
<footer><div class="w"><div><h2>{e(t['eh'])}</h2><p>{e(t['ep'])}</p><div class="acts"><a class="btn red" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn yel" href="https://zalo.me/0843008008" target="_blank" rel="noopener">Zalo</a></div></div><address><b>Đu Đu Bike</b><a href="tel:+84843008008">0843 008 008</a><a href="tel:+84966329777">0966 329 777</a><a href="mailto:thuexedudubike@gmail.com">thuexedudubike@gmail.com</a><a href="https://www.facebook.com/dudubikedanang">Facebook</a><span>{e(t['hours'])}</span></address><address><b>Đà Nẵng</b>{''.join(f'<a href="{e(go(i))}">{s}</a>' for i,s in enumerate(SHOPS))}</address></div></footer>
<div class="bar"><a href="tel:+84843008008">{e(t['call'])}</a><a href="https://zalo.me/0843008008">Zalo</a><a href="{WA}">WhatsApp</a></div>
<script type="application/ld+json">{json.dumps(ld[0],ensure_ascii=False)}</script>
{head}<script>{{const T={json.dumps(js,ensure_ascii=False)},$=i=>document.getElementById('dd-'+i),n=(i,m)=>Math.min(m,Math.max(1,parseInt($(i).value)||1));
const now=new Date();$('date').min=[now.getFullYear(),String(now.getMonth()+1).padStart(2,'0'),String(now.getDate()).padStart(2,'0')].join('-');
const calc=()=>{{const d=n('days',90),b=n('bikes',30),r=d>6?130000:d>2?140000:150000,p=(d*b*r).toLocaleString(T.loc);$('total').textContent=p;$('long').hidden=d<17;
const iso=$('date').value,day=(T.iso?iso:iso.split('-').reverse().join('/'))||T.soon;
const v={{b,d,t:day,u:iso||'date to confirm',s:$('shop').value,p}};$('send').href='{WA}?text='+encodeURIComponent(T.msg.replace(/{{(\\w)}}/g,(_,k)=>v[k]))}};
for(const i of['days','bikes','date','shop'])$(i).addEventListener('input',calc);calc()}}</script></div>'''
def page(l,img,links=None,preview=False):
    t=L[l];e=html.escape
    return f'''<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><title>{e("Website mới Đu Đu Bike" if preview and l=="vi" else t['title'])}</title><meta name="claude:search" content="Bản xem trước trang chủ mới của Đu Đu Bike, cho thuê xe máy điện tại Đà Nẵng, có bảng giá, tính tiền thuê, cơ sở và hỏi đáp. Màu vàng, đỏ, đen."><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(t['desc'])}"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800&display=swap"><style>body{{margin:0}}</style></head><body>{body(l,img,links,preview)}</body></html>'''
if __name__=='__main__':
    img={f:'img/'+f for f in(BIKE,LOGO,FLEET,RIDE)}
    F={'vi':'index.html','en':'en.html','ko':'ko.html','zh-Hans':'zh.html','ru':'ru.html'}
    for l,f in F.items():open(f,'w').write(page(l,img,{L[k]['url']:f for k,f in F.items()},True))
    for l in L:
        print(l,len(L[l]['title']),len(L[l]['desc']))
