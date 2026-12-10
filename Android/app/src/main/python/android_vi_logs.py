"""Tiếng Việt cho các dòng nhật ký Android viết thẳng bằng tiếng Trung (không qua bản dịch .po).

android_task._TaskLog chỉ dùng hàm translate() cho dòng hiện trên trang «Nhật ký» khi app chạy
tiếng Việt; lý do lỗi lưu lại và chẩn đoán vẫn giữ nguyên tiếng Trung.
Mỗi mục: mẫu tiếng Trung -> mẫu tiếng Việt, {tên} là phần thay đổi (số, lỗi...), khớp theo tên.
"""
import re

_TABLE = {
    # android_task.py
    "已保存出错时的游戏画面 {n} 张，UID 已遮挡。需要反馈时，点「反馈」一键上报":
        "Đã lưu {n} ảnh màn hình game lúc lỗi, UID đã được che. Nếu cần báo lỗi, bấm «Phản hồi» để báo cáo một chạm",
    "为保护账号隐私，已跳过保存 {n} 张登录或验证页面截图":
        "Để bảo vệ quyền riêng tư tài khoản, đã bỏ qua {n} ảnh chụp trang đăng nhập hoặc xác minh",
    "OCR 运行时就绪，用时 {s} 秒": "Môi trường OCR đã sẵn sàng, mất {s} giây",
    "已创建 1280×720 虚拟屏，display {d}": "Đã tạo màn hình ảo 1280×720, display {d}",
    "游戏画面就绪，用时 {s} 秒": "Hình ảnh game đã sẵn sàng, mất {s} giây",
    "出错时的游戏画面未能保存：{e}": "Không lưu được ảnh màn hình game lúc lỗi: {e}",
    "其中 {n} 张没能用文字识别复查，只遮了固定位置，发出去之前请点开看一眼":
        "Trong đó {n} ảnh không kiểm tra lại được bằng nhận dạng chữ, chỉ che ở vị trí cố định, hãy mở ra xem trước khi gửi",
    "本轮未取得可用的整屏游戏画面，无法保存出错截图":
        "Lượt này không lấy được ảnh toàn màn hình game dùng được, không thể lưu ảnh lỗi",
    "设备服务断连诊断未能取得：{e}": "Không lấy được chẩn đoán mất kết nối dịch vụ thiết bị: {e}",
    "设备端服务不支持保持系统唤醒": "Dịch vụ trên thiết bị không hỗ trợ giữ hệ thống thức",
    "任务已停止": "Nhiệm vụ đã dừng",
    "未能把任务进度交回 App：{e}": "Không gửi được tiến độ nhiệm vụ về app: {e}",
    "已静音游戏，任务结束后恢复": "Đã tắt tiếng game, sẽ bật lại khi nhiệm vụ kết thúc",
    "未能设置游戏静音：{e}": "Không tắt tiếng game được: {e}",
    "设备端连接结束：{e}": "Kết nối với dịch vụ trên thiết bị đã kết thúc: {e}",
    "未能保持系统唤醒：{e}": "Không giữ được hệ thống thức: {e}",
    "系统设置里游戏的声音已被关闭，小助手不会改动它":
        "Âm thanh của game đã bị tắt trong cài đặt hệ thống, trợ lý sẽ không thay đổi nó",
    "这台设备暂不支持关闭屏幕，将保持亮屏继续任务：{e}":
        "Thiết bị này chưa hỗ trợ tắt màn hình, sẽ giữ màn hình sáng và tiếp tục nhiệm vụ: {e}",
    "已关闭实体面板，保持系统唤醒": "Đã tắt màn hình, hệ thống vẫn được giữ thức",
    "设备未关闭屏幕，将保持亮屏继续任务": "Thiết bị không tắt màn hình, sẽ giữ màn hình sáng và tiếp tục nhiệm vụ",
    "游戏音频恢复仍待确认：{e}": "Chưa xác nhận được việc bật lại âm thanh game: {e}",
    # module/game/adb_cloud*.py
    "ADB 云 App 退出后没有回到大厅，改为直接关闭云 App":
        "App cloud không quay về sảnh sau khi thoát, chuyển sang đóng thẳng app cloud",
    "ADB 云 App 暂时无法发送返回键，改为直接关闭云 App":
        "Tạm thời không gửi được phím quay lại cho app cloud, chuyển sang đóng thẳng app cloud",
    "ADB 云 App 没有出现退出确认，改为直接关闭云 App":
        "App cloud không hiện xác nhận thoát, chuyển sang đóng thẳng app cloud",
    "收到停止指令，直接关闭云 App": "Nhận được lệnh dừng, đóng thẳng app cloud",
    "ADB 云 App 没能正常退出云游戏，改为直接关闭云 App：{e}":
        "App cloud không thoát cloud game bình thường được, chuyển sang đóng thẳng app cloud: {e}",
    "ADB 云 App 已点按{t}": "App cloud: đã bấm {t}",
    "ADB 云 App 从排队界面回退到大厅（{d}）": "App cloud quay từ màn hình xếp hàng về sảnh ({d})",
    "ADB 云 App 已退出云游戏": "App cloud đã thoát cloud game",
    "ADB 云 App 排队进度：{p}": "Tiến độ xếp hàng cloud: {p}",
    "ADB 云 App 仍在排队：{p}": "Vẫn đang xếp hàng cloud: {p}",
    "ADB 云 App 仍在排队，等待进度更新": "Vẫn đang xếp hàng cloud, chờ cập nhật tiến độ",
    # module/game/adb_frame_health.py, adb_ready.py
    "后台虚拟屏已有新帧，继续确认游戏画面": "Màn hình ảo ở nền đã có khung hình mới, tiếp tục xác nhận hình ảnh game",
    "检测到小助手进程停顿约 {s} 秒（{d}），疑似在后台被系统省电策略冻结":
        "Phát hiện tiến trình trợ lý bị đứng khoảng {s} giây ({d}), có thể bị chính sách tiết kiệm pin của hệ thống đóng băng ở nền",
    "ADB 启动超时归因为后台进程冻结：{d}": "Quá thời gian khởi động do tiến trình bị đóng băng ở nền: {d}",
    "已连续点按标题进入界面 {n} 次（约 {s} 秒）仍未进入游戏，可能是系统拦截了模拟点按或游戏弹出提示":
        "Đã bấm liên tục vào màn hình tiêu đề {n} lần (khoảng {s} giây) mà vẫn chưa vào game, có thể hệ thống đã chặn thao tác bấm giả lập hoặc game hiện thông báo",
    "已识别到标题文字「{t}」，但 1:1 模板持续失配（{d}），画面可能被系统或游戏助手缩放/降分辨率":
        "Đã nhận dạng được chữ tiêu đề «{t}», nhưng mẫu 1:1 liên tục không khớp ({d}), hình ảnh có thể bị hệ thống hoặc trợ lý game co giãn/giảm độ phân giải",
    "检测到游戏正在下载或校验更新资源{p}，继续等待更新完成":
        "Phát hiện game đang tải hoặc kiểm tra tài nguyên cập nhật{p}, tiếp tục chờ cập nhật xong",
    "检测到小助手在后台停顿累计约 {a} 秒，实际有效等待仅 {b} 秒，已追加一次 {c} 秒解冻恢复窗口":
        "Phát hiện trợ lý bị đứng ở nền tổng cộng khoảng {a} giây, thời gian chờ thực tế chỉ {b} giây, đã cộng thêm một lần {c} giây để chờ phục hồi",
    "检测到应用从后台停顿恢复，当前游戏已就绪（{d}），继续执行任务":
        "Phát hiện app đã phục hồi sau khi bị đứng ở nền, game đã sẵn sàng ({d}), tiếp tục nhiệm vụ",
    # module/game/adb_transport.py
    "ADB 设备端服务 {p} 未在限时内退出": "Dịch vụ trên thiết bị {p} không thoát trong thời hạn",
    "ADB 服务端由 {p} 启动": "Dịch vụ ADB được khởi động bởi {p}",
    "ADB 设备端 JAR 不支持运行保活，请更新或重新构建 JAR":
        "JAR của dịch vụ trên thiết bị không hỗ trợ giữ thức, hãy cập nhật hoặc build lại JAR",
    "已请求 Android 在 ADB 会话期间保持唤醒": "Đã yêu cầu Android giữ thức trong phiên ADB",
    "未能请求 Android 保持唤醒：{e}": "Không yêu cầu được Android giữ thức: {e}",
    "正在请求唤醒 Android 设备": "Đang yêu cầu đánh thức thiết bị Android",
    "ADB 设备端版本不匹配，重新推送 JAR": "Phiên bản dịch vụ trên thiết bị không khớp, đẩy lại JAR",
    "Android 设备已唤醒": "Thiết bị Android đã được đánh thức",
    "无法读取 Android 唤醒状态，已发送唤醒指令，继续按游戏画面确认":
        "Không đọc được trạng thái thức của Android, đã gửi lệnh đánh thức, tiếp tục xác nhận theo hình ảnh game",
}

_FIELD = re.compile(r"\{(\w+)\}")


def _compile(zh, vi):
    parts = _FIELD.split(zh)  # literal, name, literal, name, ...
    regex = "".join(re.escape(p) if i % 2 == 0 else f"(?P<{p}>.*?)" for i, p in enumerate(parts))
    return re.compile(regex + r"\Z", re.S), vi


_RULES = [_compile(zh, vi) for zh, vi in _TABLE.items()]


def translate(message):
    """Trả về bản tiếng Việt nếu dòng khớp một mẫu, không thì trả lại nguyên văn."""
    for pattern, vi in _RULES:
        match = pattern.match(message)
        if match:
            return _FIELD.sub(lambda m: match.group(m.group(1)), vi)
    return message


if __name__ == "__main__":  # tự kiểm tra: python android_vi_logs.py
    assert translate("任务已停止") == "Nhiệm vụ đã dừng"
    assert translate("OCR 运行时就绪，用时 1.23 秒") == "Môi trường OCR đã sẵn sàng, mất 1.23 giây"
    assert translate("ADB 云 App 从排队界面回退到大厅（attempts={'a': 1}，summary=x）") == \
        "App cloud quay từ màn hình xếp hàng về sảnh (attempts={'a': 1}，summary=x)"
    assert translate("không khớp") == "không khớp"
    for zh, vi in _TABLE.items():
        assert set(_FIELD.findall(zh)) == set(_FIELD.findall(vi)), zh
    print("ok", len(_RULES))
