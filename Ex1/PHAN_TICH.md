# Phân tích và thiết kế giải pháp

## 1. Phân tích Input/Output

### `format_money(amount)`

- **Input:** `amount` là số nguyên (`int`), có thể không âm hoặc âm.
- **Output:** chuỗi (`str`) biểu diễn số tiền, chèn dấu chấm giữa các nhóm ba chữ số tính từ phải sang.
- Với số dưới `1000`, kết quả giữ nguyên dạng chữ số: `0` → `"0"`, `950` → `"950"`.
- Với số dương từ `1000` trở lên, phần đầu được định dạng đệ quy, sau đó nối dấu chấm và nhóm cuối đủ ba chữ số: `1005` → `"1.005"`.
- Với số âm, dấu `-` đứng trước kết quả của trị tuyệt đối: `-1500000` → `"-1.500.000"`, `-999` → `"-999"`.
- Số rất lớn vẫn xử lý theo cùng quy tắc: `2500000000` → `"2.500.000.000"`.

### `receipt_line(name, amount)`

- **Input:** `name` là tên người nhận; `amount` là số nguyên.
- **Output:** chuỗi có dạng `Chuyển tiền cho <tên>: <số tiền>đ`.
- Khoảng trắng đầu, cuối và khoảng trắng liên tiếp trong tên được chuẩn hóa còn một dấu cách.
- Nếu tên rỗng hoặc chỉ có khoảng trắng, dùng `Không rõ người nhận`.
- Ví dụ: `receipt_line("  Nguyễn   Văn An  ", 1005000)` trả về `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"`.

## 2. Ba câu hỏi kiểm tra đệ quy

### `format_money`

1. **Trường hợp cơ sở:** `amount < 1000`; khi đó chỉ cần trả về `str(amount)`.
2. **Phần ghép:** với `amount >= 1000`, định dạng đệ quy `amount // 1000`, rồi nối `"."` và nhóm `amount % 1000` sau khi bổ sung đủ số 0 ở bên trái.
3. **Tiến về cơ sở:** mỗi lời gọi thay `amount` bằng `amount // 1000`, làm giảm số chữ số khoảng ba chữ số, nên cuối cùng đạt giá trị nhỏ hơn `1000`.

Số âm được xử lý trước khi đi vào phần đệ quy: trả về `"-" + format_money(-amount)`. Cách này giúp đệ quy chỉ làm việc với trị tuyệt đối không âm và bảo đảm dấu `-` không bị chen vào giữa các nhóm số.

## 3. Chạy tay `format_money(1005000)`

| Lời gọi | `amount` | Phần đầu `amount // 1000` | Ba chữ số cuối `amount % 1000` | Kết quả khi quay lên |
|---|---:|---:|---:|---|
| 1 | 1005000 | 1005 | 0 → `000` | `format_money(1005) + ".000"` |
| 2 | 1005 | 1 | 5 → `005` | `format_money(1) + ".005"` |
| 3 | 1 | — | — | `"1"` |

Khi quay lên, lời gọi 2 cho `"1.005"`; lời gọi 1 cho `"1.005.000"`.

Cách viết nhanh sai vì nối trực tiếp chuỗi của `amount % 1000`. Với `1005000`, phần đầu là `1005` và nhóm cuối là `0`, nên nếu không bổ sung số 0 sẽ tạo `"1.5.0"` thay vì `"1.005.000"`.

## 4. Số lời gọi đệ quy và giới hạn

Nếu số tiền có `d` chữ số, số lời gọi xấp xỉ `ceil((d - 3) / 3) + 1` khi `d > 3`, và là một lời gọi khi `d <= 3`. Mỗi lần gọi loại bỏ tối đa ba chữ số, nên số lời gọi tăng tuyến tính theo số chữ số. Với số nguyên thông thường trong bài, độ sâu rất nhỏ và không cần lo `RecursionError`; chỉ các số có số chữ số cực lớn mới cần cân nhắc giới hạn đệ quy.

## 5. So sánh cách xử lý bằng chuỗi

Cách `str(amount)` rồi duyệt/chèn dấu chấm từ phải sang **không cần đệ quy**. Ưu điểm là dễ mở rộng cho việc xử lý trực tiếp chuỗi và có thể tránh độ sâu đệ quy. Nhược điểm là phải xử lý riêng dấu âm và cần một vòng lặp hoặc thao tác chuỗi; cách này cũng không thể hiện rõ yêu cầu bài học về chia số nguyên theo nhóm `1000`.

## 6. Bộ dữ liệu thử

Các kết quả mong đợi được tính trước:

| Đầu vào | Bẫy phủ | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| `format_money(0)` | 1 | `"0"` | `"0"` |
| `format_money(950)` | 1 | `"950"` | `"950"` |
| `format_money(1005)` | 2 | `"1.005"` | `"1.005"` |
| `format_money(1000005)` | 2 | `"1.000.005"` | `"1.000.005"` |
| `format_money(-1500000)` | 3 | `"-1.500.000"` | `"-1.500.000"` |
| `format_money(2500000000)` | 4 | `"2.500.000.000"` | `"2.500.000.000"` |
| `receipt_line("   ", 20000)` | 5 | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` |

Ngoài ra, `receipt_line("  Nguyễn   Văn An  ", 1005000)` cho kết quả `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"`, kiểm tra việc chuẩn hóa khoảng trắng trong tên.

## 7. Độ phức tạp

Gọi `d` là số chữ số của `amount`. Mỗi lời gọi đệ quy giảm khoảng ba chữ số, nên thời gian là `O(d)`. Vì `d = O(log n)` với giá trị số tiền dương `n`, cách viết theo giá trị là `O(log n)`. Hai cách ghi đều đúng: một cách đo theo độ dài biểu diễn của đầu vào, cách kia đo theo độ lớn số học của đầu vào.
