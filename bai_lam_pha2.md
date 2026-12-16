# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 07
- **Họ tên: Vu Huu Tai**
- **Lớp: CNTT6**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Chat GPT **
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://chatgpt.com/share/6b21fec0-d040-83ec-963c-e4b8832530cb**

## 4.6. Cặp đôi rời hàng chờ

> Chấm trực tiếp trên file snapstudio/hang_doi.py (phương thức roi_hang).

- [ X ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file snapstudio/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.XXs

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DC-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True

TH2. Hàng chỉ có DC-111, cặp đôi đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True

TH3. Hàng DC-111, DC-222, DC-333; cặp đôi cuối rời hàng, sau đó thêm DC-444
   roi_hang trả True; to_list() = ['DC-111', 'DC-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DC-444: to_list() = ['DC-111', 'DC-222', 'DC-444']; size() = 3; head is None: False; tail is None: False

TH4. Hàng DC-111, DC-222; gọi roi_hang("DC-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DC-111', 'DC-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 cặp đôi, cặp đôi đó rời hàng | Đúng | Không có |
| TH3. Cặp đôi cuối rời hàng, sau đó thêm 1 cặp đôi mới | Đúng | Không có |
| TH4. Mã đơn chụp không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trường hợp xấu nhất phải duyệt toàn bộ n node để tìm giá trị hoặc xác định không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật liên kết next và head, tail nếu cần. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể vẫn là O(n) vì vẫn phải duyệt danh sách để tìm node có giá trị value. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn nhờ có con trỏ prev.
