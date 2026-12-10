# Hướng dẫn đóng góp (Contributing Guide)

> Bản dịch tiếng Việt của [CONTRIBUTING.md](../CONTRIBUTING.md) từ dự án gốc [moesnow/March7thAssistant](https://github.com/moesnow/March7thAssistant). Nếu có chỗ khác nhau, bản tiếng Trung là chuẩn. Góp ý về phần Việt hóa xin gửi Issue tại repo này; góp ý về chức năng xin gửi lên dự án gốc.

Cảm ơn bạn đã muốn đóng góp cho dự án! Để giữ chất lượng, dễ bảo trì và thuận tiện khi Review, vui lòng đọc kỹ và tuân thủ các quy định dưới đây trước khi gửi Issue hoặc Pull Request.

---

## I. Nguyên tắc cơ bản

### 1. Mỗi PR chỉ làm một việc (Single Responsibility)

* **Không gửi nhiều tính năng hoặc thay đổi không liên quan trong cùng một PR**. Mỗi PR nên xoay quanh một mục tiêu có thể nghiệm thu độc lập; các thay đổi cần thiết để thực hiện và kiểm chứng mục tiêu đó có thể nằm ở nhiều tệp.
* Tối ưu hiệu năng, thêm tính năng, chỉnh sửa tài nguyên hình ảnh, sửa Bug, tái cấu trúc, định dạng mã, cập nhật tài liệu… nếu mỗi loại có mục tiêu riêng thì nên tách thành **các PR độc lập**, để những cải tiến không gây tranh cãi được gộp trước.
* Nếu nhiều commit có liên hệ logic chặt chẽ với nhau, hãy giải thích rõ lý do trong mô tả PR.

✅ Ví dụ tốt:

* PR A: sửa một Bug gây treo/crash
* PR B: thêm mục cấu hình cho tính năng đó

❌ Ví dụ không tốt:

* Một PR chứa cùng lúc: tính năng mới + chỉnh giao diện + đổi ngôn ngữ log + định dạng lại mã

---

### 2. Không "tiện tay sửa luôn"

* **Không sửa mã không liên quan đến mục tiêu của PR**, bao gồm nhưng không giới hạn:

  * Đổi tên biến hàng loạt
  * Chỉnh phong cách viết mã
  * Sửa chú thích không liên quan
  * Diff lớn do IDE tự động định dạng

Những thay đổi này làm tăng đáng kể công sức Review và dễ gây ra lỗi ẩn.

---

### 3. Cấm đóng góp giá trị thấp do AI tạo hàng loạt

* Dự án không nhận các đóng góp kiểu "bảo trì" được tạo hàng loạt bằng công cụ AI rồi gửi tới nhiều dự án mã nguồn mở, bao gồm nhưng không giới hạn:

  * Ca kiểm thử biên vô nghĩa
  * Khai báo kiểu hoặc định dạng mã không liên quan đến dự án
  * Mô tả PR không khớp với thay đổi thực tế
  * Người đóng góp lần đầu gửi thay đổi phạm vi lớn mà không thảo luận trước

* Những PR như vậy **sẽ bị đóng ngay, không Review**.
* Căn cứ đánh giá: fork hàng loạt repo nhiều sao, gửi dồn dập các PR cùng loại trong thời gian ngắn, nội dung đóng góp thiếu chiều sâu kỹ thuật…
* Dự án hoan nghênh những người thực sự hiểu dự án và muốn giải quyết vấn đề; hãy mở Issue trình bày ý định thay đổi trước.

---

### 4. Không nhận PR liên quan đến cập nhật tự động và trình cập nhật

* Dự án **không còn nhận Pull Request liên quan đến chuỗi cập nhật tự động và trình cập nhật**, bao gồm nhưng không giới hạn:

  * Quy trình kiểm tra cập nhật, tải về, kiểm tra tính toàn vẹn, giải nén, ghi đè tệp, tự thay thế, dọn tệp tạm và khởi động lại (`updater.py`, `module/update/`, `tasks/version/app_update.py`, `app/tools/check_update.py`…)
  * Đường khởi chạy tiến trình gắn với trình cập nhật và logic tương thích khi nâng phiên bản

* Lý do: một khi chuỗi cập nhật tự động bị lỗi hồi quy, người dùng các bản cũ có thể không nâng cấp được và rất khó sửa từ xa; mức ảnh hưởng cao hơn nhiều so với các mô-đun thông thường, nên phần này do người bảo trì trực tiếp phụ trách.
* Nếu phát hiện vấn đề liên quan đến cập nhật hoặc có đề xuất cải tiến, **hãy gửi Issue** (kèm số phiên bản, log và môi trường tái hiện); PR liên quan đến cập nhật gửi thẳng **sẽ bị đóng ngay, không gộp**.

---

## II. Quy định về ngôn ngữ và bản địa hóa (rất quan trọng)

### 1. Không tự ý thay ngôn ngữ mặc định của dự án

* Dự án đã có **ngôn ngữ mặc định** cố định (như tiếng Trung hoặc tiếng Anh).
* **Cấm thay toàn bộ văn bản hiện có (giao diện, log, chú thích, tài liệu…) sang ngôn ngữ khác khi chưa trao đổi**.
* Những PR như vậy **sẽ bị từ chối gộp**.

### 2. Cách đóng góp đa ngôn ngữ đúng

Nếu bạn muốn thêm hỗ trợ ngôn ngữ mới cho dự án:

* Thêm **tệp ngôn ngữ / tài liệu riêng** (như `README_KR.md`, `assets/locales/ko_KR/LC_MESSAGES/march7th.po`)
* Không sửa hoặc ghi đè nội dung ngôn ngữ gốc
* Không viết cứng chuỗi ngôn ngữ khác vào mã
* Quy ước đọc/ghi văn bản, công cụ thư mục và các bước thêm ngôn ngữ mới **xem chi tiết tại [I18N.md](../I18N.md)**
* Trước khi sửa tài liệu trợ giúp trên máy tính, hãy xem [cách viết trợ giúp trên máy tính](../I18N.md#桌面帮助的写法) để nắm định dạng Markdown của nút đường dẫn cài đặt, hộp gợi ý, hỏi đáp và thẻ phiên bản.

---

## III. Quy định sửa mã

### 1. Tránh "thay đổi ngược (Reverse Changes)"

* Trước khi gửi, hãy kiểm tra kỹ diff để chắc chắn:

  * Không xóa nhầm tính năng đã có
  * Không làm quay lại các lỗi đã sửa trước đây
* Nếu khi giải quyết xung đột phát sinh thay đổi ngược trên diện rộng, hãy **dừng gửi và sắp xếp lại commit**.

---

### 2. Trước khi sửa hoặc xóa giới hạn sẵn có, hãy tìm hiểu lý do thiết kế

* **Đừng chỉ vì một điều kiện chặn tính năng hiện tại mà xóa, lách hoặc nới lỏng nó.** Các nhánh điều kiện, kiểm tra trạng thái, giới hạn số lần thử lại, thời gian chờ và xử lý ngoại lệ có thể là cơ chế bảo vệ đặt ra cho tình huống cụ thể hoặc lỗi trong quá khứ.
* Trước khi sửa, hãy đọc mã và chuỗi gọi liên quan, đối chiếu chú thích, kiểm thử, lịch sử Git, Issue/PR để xác minh mục đích; nếu không chắc, hãy mở Issue trao đổi với người bảo trì trước, đừng tự cho đó là "điều kiện thừa".
* Nếu thật sự cần điều chỉnh, hãy nêu trong mô tả PR: **giới hạn cũ bảo vệ điều gì, vì sao cần điều chỉnh, sau điều chỉnh xử lý các tình huống cũ và mới ra sao**; kiểm chứng từng nhánh theo phạm vi ảnh hưởng (ví dụ miễn phí/trả phí, các nền tảng khác nhau, luồng bình thường/bất thường) và giữ lại các cơ chế bảo vệ cần thiết.
* Luồng tự động hóa không chỉ cần vào được tình huống mới, mà còn phải xử lý được **các hộp thoại tiếp theo, chuyển trang, xác nhận kết quả nhận thưởng và khôi phục khi thất bại**. Chỉ xóa điều kiện, sửa kết quả mong đợi của kiểm thử cũ hoặc làm cho kiểm thử Mock vượt qua thì không thay được việc kiểm chứng thực tế; những gì chưa kiểm chứng phải ghi rõ.

---

### 3. Cẩn trọng khi tái cấu trúc

* Tái cấu trúc (Refactor) cần:

  * **Không thay đổi hành vi bên ngoài**, trừ khi đã báo trước
  * Gửi riêng thành một PR
* Không kẹp mã tái cấu trúc vào PR tính năng.

---

### 4. Thay đổi hiệu năng / kiến trúc cần thảo luận trước

* Khi liên quan đến các nội dung sau, hãy **mở Issue thảo luận trước**:

  * Chuyển đổi ngôn ngữ lập trình (như Python → C++ / C#)
  * Tái cấu trúc kiến trúc quy mô lớn
  * Thay công nghệ lõi (GUI, nhận diện hình ảnh, giải pháp tự động hóa…)

Lý do:

* Lựa chọn công nghệ thường gắn chặt với định hướng dự án, chi phí bảo trì và tình hình cộng đồng
* PR tái cấu trúc chưa thảo luận thường không thể gộp trực tiếp

---

## IV. Yêu cầu chất lượng khi gửi

PR chưa hoàn thành hãy gửi dưới dạng **bản nháp (Draft PR)**, làm xong rồi mới chuyển sang chờ duyệt.

### 1. Đảm bảo mã chạy được

* **Trước khi chuyển PR sang chờ duyệt, hãy tự kiểm thử tính năng liên quan trong môi trường sử dụng thực tế, xác nhận chạy bình thường**, bao gồm:

  * Dự án khởi động bình thường
  * Tính năng mới hoặc được sửa dùng được bình thường
  * Không gây suy giảm hiệu năng hay giật lag rõ rệt

* **Nên đính kèm log chạy thành công của tính năng liên quan trong mô tả PR**, kèm môi trường kiểm thử và phạm vi kiểm chứng; phần chưa kiểm chứng hoặc có can thiệp thủ công trong lúc kiểm thử cần ghi trung thực.

Chạy kiểm thử: `uv run pytest`. Kiểm thử giao diện mặc định không bật cửa sổ trên màn hình, nhưng vẫn dùng backend Qt gốc để bố cục, vẽ và xử lý sự kiện.

Khi cần xem giao diện bằng mắt hoặc gỡ lỗi tiêu điểm cửa sổ, dùng `uv run pytest --show-ui`; cũng có thể chỉ định tệp, ví dụ `uv run pytest tests/test_app/test_update_dialog.py --show-ui`.

Các kiểm thử tạo cửa sổ chính thật mang nhãn `full_window`, mỗi cái mất vài giây. Khi thay đổi không đụng đến cửa sổ chính, có thể chạy phần còn lại trước bằng `uv run pytest -m "not full_window"`.

CI đặt `PYTHONWARNDEFAULTENCODING=1`, nên khi đọc/ghi văn bản mà quên `encoding` sẽ báo lỗi ngay: Windows tiếng Trung mặc định đọc/ghi theo GBK, còn Windows tiếng Anh của CI mặc định theo cp1252, cùng một đoạn mã cho kết quả khác nhau. Muốn phát hiện sớm trên máy mình, trong PowerShell hãy chạy `$env:PYTHONWARNDEFAULTENCODING=1` trước rồi mới chạy kiểm thử.

---

### 2. Quy định thông điệp commit (Commit Message)

* Dùng thông điệp commit rõ ràng, dễ đọc
* Định dạng khuyến nghị:

```
<type>: <mô tả ngắn>

- Điểm thay đổi 1
- Điểm thay đổi 2
```

Các type thường dùng:

* `fix`: sửa Bug
* `feat`: tính năng mới
* `refactor`: tái cấu trúc (không đổi chức năng)
* `docs`: cập nhật tài liệu
* `chore`: liên quan đến build / công cụ

---

## V. Quy định sử dụng Issue

### 1. Issue ≠ danh sách yêu cầu cá nhân

* Issue nên:

  * Mô tả rõ vấn đề hoặc bối cảnh nhu cầu
  * Nêu tình huống sử dụng và khó khăn thực tế
* Vui lòng tránh:

  * Đề xuất chỉ phục vụ tình huống sử dụng cá nhân quá hiếm
  * Lời lẽ cảm tính, mỉa mai hoặc công kích

---

### 2. Issue dạng đề xuất

* Hoan nghênh thảo luận đề xuất về kiến trúc, hiệu năng, lựa chọn công nghệ
* Nhưng xin chấp nhận rằng:

  * Đề xuất không nhất định được tiếp nhận
  * Người bảo trì có quyền quyết định cuối cùng

---

## VI. Review và trao đổi

### 1. Tôn trọng ý kiến Review

* Mục tiêu của Review là:

  * Nâng cao chất lượng mã
  * Giảm chi phí bảo trì lâu dài
* Hãy thảo luận vấn đề kỹ thuật một cách lý trí, tránh phản hồi cảm tính.

---

### 2. Những lý do thường gặp khiến PR bị đóng

* Một PR chứa quá nhiều thay đổi không liên quan
* Thay ngôn ngữ / văn bản trên diện rộng
* Tái cấu trúc cấp kiến trúc chưa thảo luận
* Chất lượng mã rõ ràng chưa đạt và tác giả không chịu sửa
* Xóa hoặc lách giới hạn sẵn có khi chưa tìm hiểu mục đích bảo vệ của nó, và không kiểm chứng các tình huống bị ảnh hưởng (xem mục III.2)
* Đóng góp giá trị thấp do AI tạo hàng loạt (xem mục I.3)
* Thay đổi liên quan đến chuỗi cập nhật tự động và trình cập nhật (xem mục I.4)

---

## VII. Ghi chú của người bảo trì

* Đây là dự án mã nguồn mở do người bảo trì dẫn dắt
* Đóng góp được **hoan nghênh, nhưng không có nghĩa là bắt buộc gộp**
* Việc có gộp PR hay không sẽ được cân nhắc tổng hợp dựa trên:

  * Định hướng dự án
  * Chi phí bảo trì
  * Ảnh hưởng đến cộng đồng

Cảm ơn sự thấu hiểu và tôn trọng của bạn ❤️

---

Nếu có bất kỳ thắc mắc nào về quy trình đóng góp, hãy mở Issue trao đổi với người bảo trì trước.
