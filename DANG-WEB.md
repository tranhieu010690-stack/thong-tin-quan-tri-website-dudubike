# Hướng dẫn đăng lên dudubike.com
1. Sao lưu trang 140 (tiếng Anh) và 141 (tiếng Việt). Không đụng các trang khác.
2. Đăng 7 bài trong `posts/posts.json` (giữ đúng `slug` và `date`, vì liên kết trong trang dùng /2026/12/31/slug/).
3. Từ `publish.json`: cập nhật trang 140, 141; tạo trang `ko`, `zh`, `ru` và 9 trang dịch vụ. Dùng cùng khuôn trang với 140/141. Điền title và meta_description vào plugin SEO.
4. Đổi slug bài 82 từ `abc` thành `dich-vu-thue-xe-da-nang`, rồi tạo chuyển hướng 301 theo `redirects.csv`. Bài 82 và bài 1 đang gợi ý khách chạy xe lên Sơn Trà: sửa lại, vì xe tay ga bị cấm trên các tuyến tham quan ở đó.
5. Ghi `lang` và `hreflang` (en, vi, ko, zh-Hans, ru, x-default) thẳng trong HTML do máy chủ trả về; bỏ `blocks/footer` khỏi sitemap; bật bộ nhớ đệm trang.
6. Kiểm từ ngoài: mọi đường dẫn trả 200, không tràn ngang ở 390px, bản đồ và khung Facebook hiện, nút WhatsApp/Zalo/Messenger chạy.

Dựng lại: `python3 posts.py && python3 build.py && python3 landing.py`
Đường dẫn trùng ý trong kế hoạch (daily, weekly, long-term, electric-scooter-rental-da-nang, en) được gộp bằng 301 để các trang không tranh hạng nhau.

Kiểm tra trước khi đăng: tốc độ tối đa 50 km/h; giá đầu trang từ 70.000 đồng một ngày (khi thuê tháng 2.100.000 đồng).

## Trạng thái ngày 31/12/2026
- Đã đăng: 14 trang, 7 bài; đã sửa bài 82 và bài 1; link `abc` tự chuyển hướng 301; `blocks/footer` đã bỏ khỏi sitemap.
- Ngày giờ bài đăng dùng 13:00 vì WordPress đang chạy giờ UTC.
- Chưa làm: `plugin/dudubike-seo` (hreflang từ máy chủ, 7 chuyển hướng còn lại) bị tường lửa hosting chặn khi tải lên; bộ nhớ đệm trang.
- Bản sao lưu trước khi đăng: `backup/2026-12-31/`.
