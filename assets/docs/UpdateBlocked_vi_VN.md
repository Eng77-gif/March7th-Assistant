# Cách xử lý khi bản cũ không tự cập nhật được

Nếu bạn đang dùng **v2026.12.5, v2026.12.6 hoặc v2026.12.7**, khi tự cập nhật lên v2026.12.8 trở đi có thể gặp thông báo "更新被阻塞" (cập nhật bị chặn). Bấm thử lại hoặc khởi động lại máy rồi cập nhật cũng không giải quyết được.

Đây là vấn đề tương thích của trình cập nhật bản cũ, có thể dùng các cách dưới đây để nâng cấp mà vẫn giữ nguyên cài đặt và dữ liệu cũ.

- **v2026.12.4 trở về trước:** không bị ảnh hưởng, có thể tự cập nhật bình thường.
- **v2026.12.5 ～ v2026.12.7:** vui lòng nâng cấp thủ công theo cách dưới đây.

## Cách 1: Khởi động trực tiếp trình cập nhật (khuyên dùng)

Áp dụng khi đường dẫn cài đặt không quá 260 ký tự, không ảnh hưởng tới cài đặt và dữ liệu hiện có. Nếu trước đó trợ lý đã tải gói cập nhật, trình cập nhật sẽ tự dùng lại tệp có sẵn, không cần tải lại.

1. Bấm "Hủy" ở thông báo cập nhật bị chặn.
2. Mở thư mục cài đặt của Trợ lý March 7th.
3. Tìm và nhấp đúp `March7th Updater.exe`.
4. Chờ trình cập nhật nâng cấp xong.

## Cách 2: Cài đè thủ công

Nếu không dùng được cách 1, cũng có thể cài đè thủ công:

1. Tải gói nén đầy đủ bản mới nhất từ [trang tải về](https://m7a.top/#download).
2. Giải nén gói vào thư mục cài đặt cũ của Trợ lý March 7th.
3. Chọn ghi đè tệp có sẵn, chờ giải nén xong.

**Đừng xóa thư mục `userdata` trong thư mục cài đặt cũ!** Bên trong lưu cấu hình và dữ liệu của bạn, giữ lại thì có thể tiếp tục dùng cài đặt cũ.

## Cài đặt sau khi nâng cấp

Nếu trong thời gian dùng v2026.12.5 ～ v2026.12.7 bạn đã dùng tính năng "Tự khởi động khi bật máy" hoặc "Chạy không cần UAC", bản cũ có thể để lại đường dẫn khởi động không còn hiệu lực.

Sau khi nâng cấp xong, vào cài đặt tương ứng tắt công tắc rồi bật lại.
