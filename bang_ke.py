"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if (not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit())
            or int(t[3:]) > 59 or not "06:00" <= t <= "21:00"):
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào bưu cục; kiểm tra dữ liệu theo đúng thứ tự yêu cầu."""
    # Kiểm tra số bưu cục trước mọi dữ liệu khác.
    try:
        office_number = int(office_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))
    if not 1 <= office_number <= len(offices):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    # Chuẩn hóa và kiểm tra mã bưu phẩm.
    parcel_code = code.strip().upper()
    if len(parcel_code) != 6 or parcel_code[:2] != "VP" or not parcel_code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    # Mã phải duy nhất trên toàn bộ hệ thống.
    for _, parcels in offices:
        for _, old_code in parcels:
            if old_code.upper() == parcel_code:
                raise ValueError("Mã bưu phẩm đã có: %s" % parcel_code)

    # Kiểm tra định dạng và miền giờ.
    receive_time = check_time(time_text)

    # Bưu phẩm mới không được làm mất thứ tự đã xếp của bưu cục.
    office_name, parcels = offices[office_number - 1]
    if parcels and receive_time < parcels[-1][0]:
        raise ValueError("Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (%s)" % parcels[-1][0])

    parcels.append((receive_time, parcel_code))
    return parcel_code, office_name


def merge_two(left, right):
    """Trộn hai list đã xếp; cùng giờ lấy left trước; trả list mới và số phép so sánh."""
    merged = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Chép phần còn lại không phát sinh phép so sánh.
    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1
    return merged, comparisons


def merge_all(offices):
    """Trộn lần lượt từng bưu cục; không thay đổi dữ liệu đầu vào."""
    result = []
    total_comparisons = 0
    for _, parcels in offices:
        result, comparisons = merge_two(result, parcels)
        total_comparisons += comparisons
    return result, total_comparisons


def in_window(offices, start_text, end_text):
    """Lọc bảng kê chung theo khung giờ, tính cả hai đầu."""
    start_time = check_time(start_text)
    end_time = check_time(end_text)
    if start_time > end_time:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    rows, _ = merge_all(offices)
    return [(time, code) for time, code in rows if start_time <= time <= end_time]
