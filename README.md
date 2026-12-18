# QUẢN LÝ CHI TIÊU CÁ NHÂN

## 1. Giới thiệu

**Quản lý chi tiêu cá nhân** là chương trình được viết bằng Python, sử
dụng thư viện Tkinter để tạo giao diện đồ họa đơn giản. Chương trình
giúp người dùng ghi lại các khoản thu, khoản chi và theo dõi số dư.

Dữ liệu giao dịch được lưu trong tệp CSV để có thể sử dụng lại khi mở
chương trình ở những lần tiếp theo.

## 2. Chức năng chính

-   **Thêm giao dịch:** Nhập loại giao dịch, danh mục, số tiền và ghi
    chú.
-   **Phân loại giao dịch:** Chọn một trong hai loại `Thu` hoặc `Chi`.
-   **Hiển thị danh sách:** Xem các giao dịch đã nhập trên giao diện.
-   **Xóa giao dịch:** Chọn một giao dịch trong danh sách và xóa giao
    dịch đó.
-   **Thống kê thu chi:** Tự động tính tổng thu, tổng chi và số dư.
-   **Lưu dữ liệu:** Tự động lưu các giao dịch vào tệp `chi_tieu.csv`.

## 3. Công nghệ sử dụng

-   **Python:** Ngôn ngữ lập trình chính.
-   **Tkinter:** Tạo cửa sổ, nút bấm, ô nhập liệu và danh sách giao
    dịch.
-   **CSV:** Lưu trữ dữ liệu giao dịch.
-   **OS:** Kiểm tra sự tồn tại của tệp dữ liệu.

Các thư viện trên đều có sẵn trong bản cài đặt Python tiêu chuẩn; thông
thường không cần cài thêm thư viện bên ngoài.

## 4. Cách chạy chương trình

### Bước 1: Chuẩn bị

Cài đặt Python trên máy tính và tải hoặc sao chép tệp
`quan_ly_chi_tieu.py` về máy.

### Bước 2: Mở chương trình

Mở Terminal hoặc Command Prompt tại thư mục chứa tệp, sau đó chạy lệnh:

``` bash
python quan_ly_chi_tieu.py
```

Nếu máy sử dụng lệnh `python3`, có thể chạy:

``` bash
python3 quan_ly_chi_tieu.py
```

### Bước 3: Sử dụng

1.  Chọn loại giao dịch là **Thu** hoặc **Chi**.
2.  Nhập danh mục giao dịch, ví dụ: Lương, Ăn uống, Đi lại.
3.  Nhập số tiền bằng số nguyên dương.
4.  Nhập ghi chú nếu cần.
5.  Nhấn **Thêm giao dịch** để lưu giao dịch.
6.  Chọn một giao dịch trong danh sách và nhấn **Xóa giao dịch đã chọn**
    nếu muốn xóa.
7.  Theo dõi tổng thu, tổng chi và số dư ở phía dưới giao diện.

## 5. Cấu trúc dữ liệu

Mỗi giao dịch được lưu gồm 4 thông tin:

  Trường dữ liệu   Ý nghĩa
  ---------------- -------------------------
  Loại giao dịch   Thu hoặc Chi
  Danh mục         Tên nhóm thu hoặc chi
  Số tiền          Số tiền giao dịch (VND)
  Ghi chú          Nội dung bổ sung

Dữ liệu được lưu trong tệp `chi_tieu.csv`. Mỗi dòng tương ứng với một
giao dịch.

## 6. Cách tính thống kê

Chương trình tính toán các khoản tiền như sau:

-   **Tổng thu:** Tổng số tiền của tất cả giao dịch có loại là `Thu`.
-   **Tổng chi:** Tổng số tiền của tất cả giao dịch có loại là `Chi`.
-   **Số dư:** Tổng thu trừ tổng chi.

Công thức:

``` text
Số dư = Tổng thu - Tổng chi
```

## 7. Kiểm tra dữ liệu nhập

Chương trình có một số kiểm tra cơ bản:

-   Không cho thêm giao dịch nếu chưa nhập danh mục hoặc số tiền.
-   Số tiền phải là số nguyên dương.
-   Hiển thị thông báo nếu người dùng nhấn xóa khi chưa chọn giao dịch.

## 8. Cấu trúc thư mục

Sau khi chạy chương trình, thư mục có thể có dạng:

``` text
QuanLyChiTieu/
│
├── quan_ly_chi_tieu.py
├── chi_tieu.csv
└── README.md
```

Tệp `chi_tieu.csv` được chương trình tự tạo khi lưu giao dịch đầu tiên.
Nếu chưa có tệp dữ liệu, chương trình bắt đầu với danh sách giao dịch
trống.

## 9. Hướng phát triển

Có thể mở rộng chương trình trong tương lai bằng cách bổ sung:

-   Chỉnh sửa thông tin giao dịch.
-   Tìm kiếm và lọc giao dịch theo danh mục.
-   Thống kê thu chi theo ngày hoặc tháng.
-   Xuất báo cáo chi tiêu.
-   Cải thiện giao diện và cách trình bày dữ liệu.

## 10. Tác giả

**Dự án:** Quản lý chi tiêu cá nhân\
**Ngôn ngữ:** Python\
**Giao diện:** Tkinter\
**Lưu trữ:** CSV
