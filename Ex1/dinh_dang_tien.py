import sys


def format_money(amount):
    """Định dạng số nguyên theo từng nhóm ba chữ số bằng đệ quy."""
    if amount < 0:
        # Tách dấu âm trước khi đệ quy để dấu không bị đặt giữa các nhóm.
        return "-" + format_money(-amount)

    if amount < 1000:
        # Trường hợp cơ sở: số có tối đa ba chữ số không cần thêm dấu chấm.
        return str(amount)

    # Phần ghép: định dạng phần đầu rồi nối nhóm ba chữ số cuối.
    leading_part = format_money(amount // 1000)
    last_group = amount % 1000

    # Tự thêm các số 0 cần thiết cho nhóm cuối, không dùng format().
    if last_group < 10:
        last_group_text = "00" + str(last_group)
    elif last_group < 100:
        last_group_text = "0" + str(last_group)
    else:
        last_group_text = str(last_group)

    return leading_part + "." + last_group_text


def receipt_line(name, amount):
    """Tạo một dòng biên lai với tên đã chuẩn hóa khoảng trắng."""
    cleaned_name = " ".join(str(name).split())
    if cleaned_name == "":
        cleaned_name = "Không rõ người nhận"

    return "Chuyển tiền cho " + cleaned_name + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    # Bảo đảm các ký tự tiếng Việt in đúng trên console Windows.
    sys.stdout.reconfigure(encoding="utf-8")
    print(format_money(0))
    print(format_money(950))
    print(format_money(1000))
    print(format_money(1005))
    print(format_money(45000))
    print(format_money(1234567))
    print(format_money(1000005))
    print(format_money(2500000000))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An  ", 1005000))
    print(receipt_line("   ", 20000))
