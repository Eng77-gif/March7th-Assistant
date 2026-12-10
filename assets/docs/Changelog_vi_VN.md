# Nhật ký cập nhật

> Tài liệu này do AI dịch từ bản Tiếng Trung giản thể. Nội dung gồm các phiên bản từ v2026.12.2 đến v2026.12.10; các thay đổi cũ hơn và mới hơn vui lòng xem [bản Tiếng Trung giản thể](https://m7a.top/#/assets/docs/Changelog).

## v2026.12.10

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

Nhà Khai Phá ơi Nhà Khai Phá! Lần này bản cô nương lại mang tới một bản lĩnh mới siêu hữu ích! ✨

Còn nhớ trước đây gặp lỗi, mọi người chỉ có thể chụp màn hình, tìm nhật ký rồi tìm cách gửi cho bản cô nương không? Giờ bản máy tính cũng có thêm "Báo cáo sự cố" rồi! Dù ở Tổng quan, Lịch sử chạy hay trang Trợ giúp, đều có thể một chạm gửi nhật ký đã ẩn thông tin nhạy cảm cùng hình ảnh lúc lỗi! Như vậy bản cô nương sẽ tìm ra lũ Bug phá phách nhanh hơn, cuối cùng không phải đoán đố qua màn hình nữa!

Ngoài ra, trang Dư Âm Chiến Trận giờ có thể chọn phó bản trực tiếp, Phân thân màn hình cũng có thêm thao tác chuyển cửa sổ và hiện màn hình nền. Nhà Khai Phá dùng macOS cũng có tin vui, ADB giờ có thể tự tìm, còn tải và cài đặt được bằng một chạm!

Tất nhiên, các phiền toái nhỏ mọi người phản hồi gần đây cũng đang được dọn dẹp liên tục. Phù~ hộp đồ nghề của bản cô nương lại được nâng cấp rồi! Mau thử phiên bản mới nhé! 📸💕

- Bản máy tính thêm "Báo cáo sự cố", có thể gửi nhật ký đã ẩn thông tin nhạy cảm và hình ảnh lúc lỗi từ Lịch sử chạy, Tổng quan và trang Trợ giúp; dòng lệnh hỗ trợ báo cáo bằng `--report`
- Trang Dư Âm Chiến Trận thêm chọn phó bản, Tổng quan hiển thị đồng bộ phó bản đã chọn
- Phân thân màn hình thêm thao tác "Chuyển cửa sổ" và "Hiện màn hình nền"
- macOS hỗ trợ tự tìm ADB, và có thể tải về cài đặt bằng một chạm [#1571](https://github.com/moesnow/March7thAssistant/pull/1571) @ruizhengu
- Cải thiện xuất gói chẩn đoán, bổ sung lỗi Phân thân màn hình, bản ghi thất bại gần đây và hình ảnh lúc lỗi, đóng gói ở nền và tăng cường che thông tin riêng tư [#1551](https://github.com/moesnow/March7thAssistant/pull/1551) @Oc8369
- Sửa lỗi bản Android server quốc tế lần đầu khởi động không nhận diện được trang "Bắt đầu game"
- Cải thiện khôi phục khởi động ở bản Android và chế độ ADB của bản máy tính, tự xử lý một số thông báo lỗi mạng khi đăng nhập, sửa lỗi bố cục sảnh game đám mây bất thường và một số trường hợp kẹt khi khởi động ứng dụng nhân bản
- Cải thiện nhận diện và thông báo khi game Android thoát, bị đóng băng chạy nền và hình ảnh co giãn bất thường, giảm báo nhầm và chờ lâu
- Cải thiện xử lý khi Shizuku trên Android dừng giữa chừng và mất kết nối, bổ sung thông báo tương thích Android 17, giảm việc ngắt kết nối nhầm do phản hồi chậm
- Cải thiện tìm phó bản cảm ứng, cuộn danh sách và quy trình quay lại sau khi bổ sung Năng Lượng Khai Phá, giảm gián đoạn do nhận diện chậm hoặc lấy ảnh thất bại thoáng qua
- Sửa lỗi kẹt ở trang hiển thị Nón Ánh Sáng sau trận ở chế độ cảm ứng, và hướng dẫn "Anti-Demiurge" bị nhận nhầm là thua
- Cải thiện Huấn luyện hằng ngày và nhận thưởng định kỳ, giảm kẹt hoặc nhận nhầm là thất bại khi nhận thưởng
- Sửa lỗi bỏ sót hộp quà hỗ trợ do giao diện co giãn, và bảng nhận "Phần thưởng hỗ trợ" không xác nhận được bình thường [#1565](https://github.com/moesnow/March7thAssistant/pull/1565) @karegyudon
- Lịch sử chạy bổ sung lý do cụ thể khi thử lại một mục không được thực hiện [#1566](https://github.com/moesnow/March7thAssistant/pull/1566) @23swccp
- Sửa lỗi một số liên kết tài liệu trang chủ trong trang Trợ giúp không bấm được
- Sửa lỗi bố cục thanh tiến độ nhiệm vụ ở trang chủ bản Android bị lệch ra khỏi thẻ phía trên
- Sửa lỗi màu biểu tượng thông báo thường của giao diện "Evernight" ở bản máy tính và bản Android [#1573](https://github.com/moesnow/March7thAssistant/pull/1573) @Oc8369
- Sửa đường dẫn cài đặt trong thông báo nguồn cập nhật Mirror酱 [#1558](https://github.com/moesnow/March7thAssistant/pull/1558) @2436238575
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin mới và hướng dẫn](https://space.bilibili.com/3706960664857075)

## v2026.12.9

### Bản cũ không tự cập nhật được? Đừng lo, có thể nâng cấp mà không mất gì!

Các Nhà Khai Phá chú ý nhé! Nếu bạn đang dùng **v2026.12.5, v2026.12.6 hoặc v2026.12.7**, khi tự cập nhật lên v2026.12.8 trở đi có thể gặp thông báo "更新被阻塞" (cập nhật bị chặn). Bấm thử lại hoặc khởi động lại máy rồi cập nhật cũng không giải quyết được.

Đây là vấn đề tương thích của trình cập nhật bản cũ, làm phiền mọi người rồi! 🥺

**Tùy theo phiên bản hiện tại, chọn cách xử lý tương ứng:**

- **v2026.12.4 trở về trước:** không bị ảnh hưởng, có thể tự cập nhật bình thường.
- **v2026.12.5 ～ v2026.12.7:** vui lòng nâng cấp thủ công theo cách dưới đây.

**Cách 1: Khởi động trực tiếp trình cập nhật (khuyên dùng)**

Áp dụng khi đường dẫn cài đặt không quá 260 ký tự, không cần tải lại gói cập nhật và không ảnh hưởng tới cài đặt, dữ liệu hiện có.

1. Bấm "Hủy" ở thông báo cập nhật bị chặn.
2. Mở thư mục cài đặt của Trợ lý March 7th.
3. Tìm và nhấp đúp `March7th Updater.exe`.
4. Chờ trình cập nhật nâng cấp xong là được!

Nếu trước đó trợ lý đã tải gói cập nhật, trình cập nhật sẽ tự dùng lại tệp có sẵn, không cần tải lại đâu!

**Cách 2: Cài đè thủ công**

Nếu không dùng được cách 1, cũng có thể:

1. Tải gói nén đầy đủ bản mới nhất.
2. Giải nén gói vào thư mục cài đặt cũ của Trợ lý March 7th.
3. Chọn ghi đè tệp có sẵn, chờ giải nén xong là được.

**Lưu ý: đừng xóa thư mục `userdata` trong thư mục cài đặt cũ!** Bên trong lưu cấu hình và dữ liệu của bạn, giữ lại chúng thì có thể tiếp tục dùng cài đặt cũ.

**Lưu ý thêm**

Nếu trong thời gian dùng v2026.12.5 ～ v2026.12.7 bạn đã dùng tính năng "Tự khởi động khi bật máy" hoặc "Chạy không cần UAC", bản cũ có thể để lại đường dẫn khởi động không còn hiệu lực.

Sau khi nâng cấp xong, vào cài đặt tương ứng tắt bật lại công tắc một lần là được.

Xong rồi! Không cần gỡ cài đặt, không cần xóa cấu hình, càng không cần làm lại từ đầu! Cảm ơn mọi người đã thông cảm và kiên nhẫn, bản cô nương sẽ tiếp tục chăm sóc tốt quy trình cập nhật! 💕

- Sửa lỗi trình cập nhật nhận nhầm bản thân đang bị chiếm dụng khi ở đường dẫn mở rộng của Windows, và lỗi tải, kiểm tra thất bại ở thư mục sâu
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.8

Các Nhà Khai Phá! Dạo này có thấy bản cô nương cập nhật hơi chăm không? 🤣

Hì hì, dạo này cứ bận vá víu, hoàn thiện đủ thứ chi tiết, mỗi lần phát hiện lỗi mới đều muốn nhanh chóng sửa xong mang tới cho mọi người. Nếu phiên bản cập nhật hơi dày, mong mọi người bỏ qua nhé! Cũng cảm ơn các Nhà Khai Phá luôn sẵn lòng phản hồi lỗi, giúp thử nghiệm! 💕

Lần này còn có một tin vui! Bản Android cuối cùng đã hỗ trợ server quốc tế! Mã đổi quà và bản ghi đã dùng cũng được quản lý riêng theo server Trung Quốc, server quốc tế, không lo bản ghi hai bên lẫn vào nhau nữa!

Ngoài ra, nhập lịch sử Warp, gửi tin nhắn riêng KOOK, tự động hóa Chiến Tranh Tiền Tệ và Unknowable Domain cũng được cải thiện khá nhiều, ngay cả mấy chi tiết nhỏ dễ gây kẹt cũng bị bản cô nương lôi ra sửa rồi!

Xong rồi, các cải tiến mới lại được đóng gói xong! Cảm ơn mọi người luôn đồng hành cùng trợ lý trưởng thành, hẹn gặp lại ở bản cập nhật sau nhé! 📸✨

- Bản Android và chế độ ADB của bản máy tính thêm hỗ trợ server quốc tế, mã đổi quà và bản ghi đã dùng được quản lý riêng theo server Trung Quốc, server quốc tế [#1545](https://github.com/moesnow/March7thAssistant/pull/1545) @hayden20120102-collab
- Cải thiện tính tương thích khi nhập và gộp lịch sử Warp, giảm việc từ chối nhập do thiếu hoặc khác định dạng thông tin thời gian, ngôn ngữ, múi giờ
- Sửa lỗi cập nhật lịch sử Warp đọc nhầm bộ nhớ đệm đã hết hạn hoặc thông tin xác thực của trang khác, khiến lấy lịch sử thất bại
- Cải thiện xử lý đường dẫn Windows, sửa lỗi không khởi động được sau khi cập nhật ở một số thư mục cài đặt
- Sửa lỗi giao diện thông báo tin nhắn riêng KOOK và loại tin nhắn, khôi phục gửi tin nhắn riêng dạng chữ và ảnh [#1541](https://github.com/moesnow/March7thAssistant/pull/1541) @moranfanhua
- Cải thiện nhận diện nút bỏ qua cốt truyện và trả lời tin nhắn, giảm kẹt khi thao tác tự động
- Cải thiện điều chỉnh số lượng và thử lại khi đổi Tàn Tro, giảm việc đổi thiếu do bấm không có hiệu lực
- Cải thiện nhận diện sân boss của Chiết Xuất Trang Sức, giảm việc đã vào sân mà vẫn chờ quá thời gian
- Sửa lỗi "Ưu tiên Bách khoa" của Chiến Tranh Tiền Tệ lọc nhầm chiến lược đầu tư bình thường, và A820 không tiếp tục chọn thẻ được khi gặp thẻ đầu tư chưa được chấm điểm
- Cải thiện việc xác định khởi động thường và tiếp quản giữa chừng của "Unknowable Domain" và Chiến Tranh Tiền Tệ, tránh cửa sổ bật lên như thẻ tháng gây nhiễu, giảm báo nhầm và nhật ký trùng lặp trong lúc khôi phục
- Sửa lỗi "Unknowable Domain" sau khi vượt ải liên tục đóng mở menu do chờ chuyển trang không đủ
- Thống nhất màu nhấn của giao diện "Evernight" ở bản máy tính và bản Android, tối ưu màu tiến độ hằng tuần và lối vào cập nhật [#1547](https://github.com/moesnow/March7thAssistant/pull/1547) @Oc8369
- Sửa lỗi nền đổi màu, bóng gốc nhạt đi khi cửa sổ chính Windows mất tiêu điểm [#1548](https://github.com/moesnow/March7thAssistant/pull/1548) @Oc8369
- Sửa lỗi màu nhãn góc chạy lặp lại ở giao diện sáng của bản máy tính [#1550](https://github.com/moesnow/March7thAssistant/pull/1550) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.7

Nhà Khai Phá! Khoan đã, chẳng phải bản cô nương vừa mới phát hành bản mới sao?! Sao lại có rắc rối mới tìm tới cửa thế này! 😭

Hu hu... xem ra lần này lại phải quay về tăng ca rồi! Lỗi kẹt khi thay quyền trượng trong "Unknowable Domain" cuối cùng đã sửa xong, thông báo Windows cũng được điều chỉnh, không để việc gửi thông báo thất bại che mất lỗi game thật sự nữa!

Được rồi được rồi, lần này sửa xong thật rồi! Bản cô nương đảm bảo... ít nhất cũng để bản cô nương thở một chút đã chứ! 🥺💦

- Sửa lỗi "Unknowable Domain" quá thời gian khi thay quyền trượng do trùng tên hoặc ô bị khóa, và kẹt khi chơi lại do lỗi
- Khi gửi thông báo hệ thống Windows thất bại thì chuyển thành cảnh báo, giữ lại lý do cụ thể, tránh che mất lỗi game gốc
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.6

Nhà Khai Phá ơi Nhà Khai Phá! Dạo này bản cô nương lại đi phiêu lưu ở "Unknowable Domain"! Kết quả phát hiện bên trong còn khá nhiều rắc rối nhỏ cần dọn dẹp! 😭

Có lúc thanh thông tin che khuất tầm nhìn, có lúc đổi đội lại bật ra cửa sổ xác nhận Vận Mệnh, còn có lúc đội rõ ràng đã chuẩn bị xong mà vì lỗi nhận diện mãi không xuất phát được... Hừ, lần này bản cô nương đã dạy cho lũ phá phách này một bài học ra trò! Ngoài ra, gặp khu vực chưa mở khóa, cũng sẽ cho bạn biết điều kiện tiên quyết và cách xử lý thủ công!

Bên cạnh đó, kênh gửi thông báo lại có thêm một người bạn mới, giao diện cũng rõ ràng và đẹp hơn!

Phù~ chuyến phiêu lưu lần này cuối cùng cũng suôn sẻ hơn rồi! Nhà Khai Phá, lần sau phải mang bản cô nương đi xa hơn nữa nhé! 📸💕

- Khi "Unknowable Domain" chưa mở khóa "Someone's Mausoleum", thông báo rõ điều kiện tiên quyết và cách xử lý thủ công
- Trong khu vực "Unknowable Domain" sẽ tự thu gọn thanh thông tin góc trên bên trái đang mở, tránh che khuất nhận diện cảnh
- Thêm hỗ trợ gửi thông báo Server酱 Max, có thể dùng trực tiếp SendKey bắt đầu bằng `scx-` [#1538](https://github.com/moesnow/March7thAssistant/pull/1538) @easychen
- Thống nhất màu nhấn giao diện sáng của bản máy tính, bản Android và trang chủ, làm đậm chữ nhỏ, liên kết và biểu tượng, dễ nhận biết hơn
- Cải thiện chuyển giao diện, nhãn trạng thái nhiệm vụ và vị trí tranh nhân vật ở trang chủ, sửa lỗi đổi màu thoáng qua khi chuyển giao diện Windows và tranh nhân vật bị lệch ngang ở cả hai bản [#1534](https://github.com/moesnow/March7thAssistant/pull/1534) @Oc8369
- Sửa lỗi cửa sổ cao lên bất thường khi đóng mở thanh bên ở bản máy tính, danh sách phân loại cài đặt hỗ trợ cuộn
- Cải thiện định vị danh sách thẻ Huấn luyện hằng ngày, thỉnh thoảng thất bại thì tự thử lại, giảm gián đoạn nhiệm vụ [#1531](https://github.com/moesnow/March7thAssistant/pull/1531) @23swccp
- Cải thiện nhận diện đội trống và khôi phục chọn đội ở "Unknowable Domain" và Chiết Xuất Trang Sức bản máy tính, đội hình đặt sẵn thứ nhất đổi tên vẫn tự chọn được
- Sửa lỗi "Unknowable Domain" bị gián đoạn khi tải đội hình đặt sẵn do cửa sổ xác nhận đổi Vận Mệnh
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.5

Nhà Khai Phá~~~ hôm nay bản cô nương gần như toàn phiêu lưu trong điện thoại! 😭

Tính khí mỗi chiếc điện thoại thật khác nhau! Có cái khởi động chậm rì, có cái lén ngủ khi chạy nền, có cái cài đặt quyền giấu thật sâu... Để mọi người gặp lỗi đỡ đi đường vòng, lần này bản cô nương bổ sung rất nhiều thông báo khởi động, hướng dẫn kiểm tra quyền và thông tin chẩn đoán khi chạy! Ngay cả rắc rối nhỏ như bóng nổi game đám mây che nút cũng chủ động nhắc được rồi!

Ngoài ra, giữ chạy nền, đánh thức khi tắt màn hình, khôi phục màn hình ảo và thao tác cảm ứng cũng được cải thiện, mong sau này ít gặp những lần gián đoạn khó hiểu hơn!

Bản máy tính cũng không rảnh, đã sửa một số lỗi khi cập nhật ở thư mục sâu, còn điều chỉnh hiển thị tranh nhân vật và giao diện.

Phù... báo cáo phiêu lưu hôm nay cuối cùng cũng viết xong! Mong lần sau Nhà Khai Phá tới tìm bản cô nương là để chia sẻ tin vui, chứ không phải lại mang theo cả đống Bug tới nữa! 🥺💕

- Bản Android thêm thông báo game khởi động chậm và chạm khi khởi động không phản hồi, bổ sung hướng dẫn kiểm tra "Độ phân giải thông minh" của Honor và "Tắt giám sát quyền" của OPPO / OnePlus / realme
- Bản Android thêm phát hiện chạm nhầm bóng nổi game đám mây, nhắc di chuyển bóng nổi tới chỗ không che nút game
- Hoàn thiện thông báo khi game Android thoát, dịch vụ mất kết nối và bị giới hạn tiết kiệm pin khi chạy nền, trang cài đặt hiển thị trạng thái tối ưu pin hiện tại của hệ thống
- Khi bản Android báo lỗi sẽ ưu tiên lưu hình ảnh toàn màn hình mới, khi dùng hình ảnh đệm sẽ ghi chú thời điểm chụp và thời điểm lỗi, đồng thời bổ sung thông tin chẩn đoán khi chạy
- Cải thiện tự đánh thức khi tắt màn hình, giữ chạy nền và khôi phục màn hình ảo ở bản Android, giảm báo nhầm mất kết nối sau khi bị đóng băng và lỗi không khởi động được ở một số dòng máy
- Tăng tốc lấy mã đổi quà ở bản Android, cải thiện thử lại khi gửi đổi quà cảm ứng, nhận thưởng và đóng cửa sổ bật lên
- Cải thiện thử lại khi xếp hàng game đám mây, giảm việc bị gián đoạn sớm do dùng lại số lần thử cũ sau khi đã vào hàng chờ thành công
- Cải thiện điều hướng giao diện cảm ứng và quy trình quay lại sau khi Tiêu thể lực xong, giảm gián đoạn do chấm đỏ gây nhiễu hoặc chuyển cảnh chậm
- Sửa lỗi Chiết Xuất Trang Sức bị gián đoạn do đội trống hoặc tên đội tùy chỉnh
- Sửa lỗi nhận diện trạng thái tự động chiến đấu và tốc độ x2 bất thường ở chế độ cảm ứng
- Thời gian chờ tối đa khi chiến đấu phó bản kéo dài lên 60 phút, thời gian chờ tối đa khi thoát phó bản ở chế độ cảm ứng kéo dài lên 60 giây
- Sửa lỗi bỏ sót tệp khi ghi đè cập nhật, dọn dẹp thất bại và kẹt khi nhật ký giải nén quá nhiều ở thư mục sâu trên Windows [#1523](https://github.com/moesnow/March7thAssistant/pull/1523) @angel12538
- Sửa lỗi Chiến Tranh Tiền Tệ không tiếp tục được khi thông báo tiếp tục của "Kỳ ngộ ván này" bị che [#1526](https://github.com/moesnow/March7thAssistant/pull/1526) @23swccp
- Cải thiện chiều cao và căn đáy của tranh nhân vật ở trang chủ bản máy tính và bản Android, thống nhất màu thông báo thường của giao diện Evernight [#1522](https://github.com/moesnow/March7thAssistant/pull/1522) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.4

Nhà Khai Phá ơi Nhà Khai Phá! Bản Android lần này lại mở khóa bản đồ mới! ✨

Giờ không chỉ hỗ trợ game đám mây, mà còn dùng được client server Bilibili! Nhà Khai Phá ở các nền tảng khác nhau cuối cùng đều có thể cùng tận hưởng sự giúp đỡ của trợ lý!

Còn một tính năng mới đặc biệt quan trọng! **"Báo cáo sự cố"** cuối cùng đã ra mắt! Trước đây gặp lỗi, mọi người thường chỉ gửi một tấm ảnh chụp nhật ký, bản cô nương muốn giúp kiểm tra cũng không biết bắt đầu từ đâu. Giờ chỉ cần báo cáo một chạm là gửi được cả nhật ký lỗi của lượt chạy này, thông tin thiết bị và hệ thống… cùng các tài liệu kiểm tra khác, các ảnh chụp cần thiết cũng được xử lý UID trên máy trước rồi mới gửi cho chúng tôi, còn nhận được mã báo cáo riêng nữa!

Như vậy, Nhà Khai Phá phản hồi lỗi tiện hơn, bản cô nương cũng tìm ra lũ Bug phá phách nhanh hơn! Hì hì, lần này cuối cùng không phải đoán đố qua màn hình nữa! 📸💕

- Bản Android thêm hỗ trợ game đám mây và client server Bilibili
- Bản Android thêm "Báo cáo sự cố", có thể tải lên thông tin liên quan tới lỗi của lượt này bằng một chạm và nhận mã báo cáo
- Bản Android thêm easter egg Evernight [#1511](https://github.com/moesnow/March7thAssistant/pull/1511) @Oc8369
- Xem trước game ở bản Android chuyển sang dùng ảnh gốc, hình ảnh rõ nét hơn
- Cải thiện căn chỉnh trạng thái và nhãn chạy lặp lại trong danh sách "Chạy toàn bộ" ở bản máy tính [#1521](https://github.com/moesnow/March7thAssistant/pull/1521) @Oc8369
- Sửa lỗi "Unknowable Domain" không khôi phục được sau khi tạm rời, xác nhận kết toán thất bại
- Sửa lỗi nhận diện cửa sổ hướng dẫn "đông khách" của "Bustling Kitchen" bị quá thời gian [#1515](https://github.com/moesnow/March7thAssistant/pull/1515) @tt-P607
- Hoàn thiện kiểm tra game và độ phân giải trước khi khởi động "Bustling Kitchen"
- Cải thiện tính tương thích khi tắt tiếng game Android, sửa lỗi khôi phục âm thanh game bất thường khi kết thúc nhiệm vụ
- Cải thiện thông báo hệ thống Windows, khi gửi thất bại sẽ nêu lý do cụ thể như công tắc thông báo, quyền…
- Sửa lỗi khung console đen lóe lên khi khởi động trên Windows, và có thể bị sập khi thoát nhanh sau khi khởi động
- Sửa lỗi March 7th, Evernight trong một số tranh nhân vật hiển thị quá thấp [#1512](https://github.com/moesnow/March7thAssistant/pull/1512) @Oc8369
- Sửa lỗi trang Tổng quan bản máy tính tự cuộn xuống khi chuyển kết quả chạy
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.2

Nhà Khai Phá ơi Nhà Khai Phá! Lần này bản cô nương lại nhận được mấy Ủy thác mới! ✨

Trước tiên, **"Nhiệm vụ chuyên đề"** cuối cùng đã ra mắt! "Unknowable Domain" của Vũ Trụ Mô Phỏng có thêm hỗ trợ tự động hóa, Fractal Archive và Commonfolk Anthology đều có thể giúp bạn xử lý, còn tiếp quản giữa chừng được nữa! Ngoài ra, sự kiện "Bustling Kitchen" gần đây cũng có thể tự đẩy cốt truyện, nâng cấp cửa hàng và kinh doanh rồi!

Bên Chiến Tranh Tiền Tệ cũng có bất ngờ mới! Thêm chiến lược "Anaxa (A820)" dùng cho A8–20, còn có thể chọn đọc gợi ý chiến thuật trong game, xếp đội linh hoạt hơn!

Ngoài ra, sắp xếp nhiệm vụ của Chạy toàn bộ cũng tự do hơn, còn có khá nhiều cải tiến về trải nghiệm thao tác và nhận diện chiến đấu.

Hì hì, lần này có phải lại giúp Nhà Khai Phá tiết kiệm được kha khá thời gian không? Mau xem phiên bản mới nhé! 📸💕

- Thêm trang "Nhiệm vụ chuyên đề", hỗ trợ tự động hóa Fractal Archive và Commonfolk Anthology của "Unknowable Domain" trong Vũ Trụ Mô Phỏng, có thể tiếp quản giữa chừng
- Thêm tự động hóa sự kiện "Bustling Kitchen", hỗ trợ đẩy cốt truyện, nâng cấp cửa hàng và tự động kinh doanh [#1500](https://github.com/moesnow/March7thAssistant/pull/1500) @sj817
- "Chạy toàn bộ" ở bản máy tính hỗ trợ điều chỉnh thứ tự chạy theo nhóm, lưu theo phương án của tài khoản, khi cần sẽ nhận bù phần thưởng Huấn luyện hằng ngày và Huân Chương Vô Danh ở cuối
- Thêm chiến lược "Anaxa (A820)" cho Chiến Tranh Tiền Tệ, dùng cho ván tiêu chuẩn A8–20 [#1450](https://github.com/moesnow/March7thAssistant/pull/1450) @PengZirong
- Chiến Tranh Tiền Tệ có thể tự đọc gợi ý chiến thuật trong trận khi bắt đầu mỗi ván, hỗ trợ đội hình nhiều nòng cốt; mặc định tắt, đọc thất bại thì giữ chiến lược cũ [#1489](https://github.com/moesnow/March7thAssistant/pull/1489) @Hergty
- Thanh bên bản máy tính hỗ trợ bấm vào họa tiết hoa hoặc kéo mép trái cửa sổ để thu gọn, mở rộng [#1501](https://github.com/moesnow/March7thAssistant/pull/1501) @Oc8369
- Có thể chuyển qua lại giữa trang chủ và kết quả lần chạy trước, Chạy toàn bộ sẽ đánh dấu các nhiệm vụ đã hoàn thành nhưng vẫn sẽ chạy lại [#1499](https://github.com/moesnow/March7thAssistant/pull/1499), [#1498](https://github.com/moesnow/March7thAssistant/pull/1498) @Oc8369
- Cải thiện nhận diện và khôi phục gợi ý chiến thuật của Chiến Tranh Tiền Tệ, sửa lỗi triển khai nhân vật, thay thế khi nâng sao và phân phối trang bị bất thường [#1507](https://github.com/moesnow/March7thAssistant/pull/1507) @Hergty
- Sửa lỗi chiến lược mặc định của Chiến Tranh Tiền Tệ liên tục đổi nhân vật ra sân, và tự chọn bù khi chọn thẻ cộng vũ không có hiệu lực
- Cải thiện chọn cấp bậc và nhận diện độ khó của Chiến Tranh Tiền Tệ, giảm gián đoạn do nhận diện bất thường
- Sửa lỗi sai chữ hoa chữ thường khi tự nhập mật khẩu ở client cục bộ và game đám mây
- Khi khởi động gặp cửa sổ lỗi mạng đăng nhập đã biết sẽ thử khôi phục và vào lại game
- Cải thiện nhận diện số điện thoại khi đổi tài khoản trong game, giảm việc không tìm thấy bản ghi đăng nhập do đọc sót chữ số
- Cải thiện tự điều chỉnh độ phân giải cho cửa sổ game đã mở khi dùng nhiều màn hình, tránh kẹt khi kích thước cửa sổ thực tế không khớp [#1337](https://github.com/moesnow/March7thAssistant/pull/1337) @nyavana
- Sửa lỗi Ảo Ảnh Tận Thế ải thường vào thẳng trang xếp đội mà vẫn chờ "Tiếp theo" dẫn tới quá thời gian [#1481](https://github.com/moesnow/March7thAssistant/pull/1481) @23swccp
- Sửa định dạng thời gian lặp trong cấu hình mẫu, tránh báo lỗi sau khi chạy lặp bằng dòng lệnh xong một vòng [#1485](https://github.com/moesnow/March7thAssistant/pull/1485) @DeliciousBuding
- Sửa lỗi hình ảnh rung khi co giãn cửa sổ chính Windows từ mép trái hoặc mép trên [#1505](https://github.com/moesnow/March7thAssistant/pull/1505) @Oc8369
- Sửa lỗi màu giao diện Evernight, màn hình trắng thoáng qua khi chuyển giao diện, tên cài đặt tiếng Nhật và một số hiển thị hoạt ảnh [#1497](https://github.com/moesnow/March7thAssistant/pull/1497) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
