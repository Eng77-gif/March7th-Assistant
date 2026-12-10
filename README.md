# March7thdev — Dữ liệu Việt hoá March7thAssistant

Dữ liệu bản địa hoá lấy từ [moesnow/March7thAssistant](https://github.com/moesnow/March7thAssistant)
(commit `10680a2`, 2026-12-09, giấy phép GPL-3.0, xem `LICENSE`). Upstream **chưa có tiếng Việt**,
nên repo này gom mọi thứ cần để dịch, giữ nguyên đường dẫn như upstream.

| Đường dẫn | Nội dung |
|---|---|
| `assets/locales/vi_VN/LC_MESSAGES/march7th.po` | **File cần dịch**: 3426 chuỗi, `msgstr` để trống |
| `assets/locales/march7th.pot` | Template gốc (msgid là tiếng Trung giản thể) |
| `assets/locales/{en_US,ja_JP,ko_KR,zh_CN,zh_TW}/…` | Bản dịch có sẵn để tham khảo (nên dịch theo `en_US`) |
| `assets/docs/*.md`, `*_en_US.md` | 6 tài liệu UI cần dịch thành `{Tên}_vi_VN.md` |
| `assets/config/*_names.json`, `special_programs.jsonc` | Tên nhân vật/phó bản được đưa qua `tr()` |
| `module/localization/`, `tools/i18n/`, `app/common/translator.py` | Code runtime + công cụ (đã thêm `vi_VN`) |
| `I18N.md` | Hướng dẫn i18n gốc (tiếng Trung) |

Quy tắc chính (theo `I18N.md`): giữ nguyên placeholder như `{count}`, `{name}`; chuỗi chưa dịch để trống
(không chép tiếng Anh vào); tiếng Việt dùng dấu câu nửa độ rộng `, . : ! ?`; số nhiều chỉ có `msgstr[0]`.

Để chạy thử: chép `assets/locales/vi_VN/`, `module/localization/languages.py` và `tools/i18n/__init__.py`
vào bản clone upstream, rồi chạy `python -m tools.i18n compile` và `python -m tools.i18n check`.
