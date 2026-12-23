
# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem sản phẩm | Lựa chọn thuật toán 1-3 | Danh sách theo giá tăng dần, số phép so sánh | Menu phụ sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3. |
| Thêm sản phẩm | Mã, tên, giá | Thêm sản phẩm và in mã | Mã sai, mã trùng, tên trống, giá không hợp lệ |
| Đo thời gian | n = 500, 1000, 2000 | Bảng thời gian của ba thuật toán | Không có dữ liệu nhập từ người dùng |
| Thoát | Lựa chọn 4 | In Tạm biệt! | Không có |

### Kiểm tra dữ liệu

- Mã phải có dạng DMX và 3 chữ số.
- Mã được chuyển thành chữ hoa, không phân biệt hoa thường.
- Mã không được trùng với sản phẩm đã có.
- Tên sản phẩm không được để trống.
- Giá phải là số nguyên từ 10 đến 100000.
- Giá thập phân, chữ và giá ngoài khoảng đều không hợp lệ.
- Khi dữ liệu sai, danh sách sản phẩm không thay đổi.

## 2. Luồng chương trình

### Khởi tạo

- Gọi make_products() để tạo danh sách sản phẩm mẫu.
- Hiển thị menu chính.

### Xử lý menu

**Lựa chọn 1: Xem sản phẩm**

- Hiển thị menu phụ gồm Selection, Bubble và Insertion.
- Kiểm tra lựa chọn từ 1 đến 3.
- Gọi sort_products() với thuật toán tương ứng.
- In danh sách sản phẩm sau khi xếp.
- In số phép so sánh.

**Lựa chọn 2: Thêm sản phẩm**

- Nhập mã sản phẩm.
- Nhập tên sản phẩm.
- Nhập giá.
- Kiểm tra dữ liệu.
- Nếu hợp lệ thì thêm vào danh sách.
- Nếu không hợp lệ thì in lỗi.

**Lựa chọn 3: Đo thời gian**

- Tạo dữ liệu ngẫu nhiên với random.Random(5).
- Sử dụng các kích thước 500, 1000 và 2000.
- Đo riêng từng thuật toán bằng timeit.
- In bảng kết quả.

**Lựa chọn 4: Thoát**

- In Tạm biệt!
- Kết thúc vòng lặp.

Lựa chọn không hợp lệ sẽ in thông báo lỗi và quay lại menu chính.

### Mã giả

    Khởi tạo danh sách sản phẩm

    Lặp:
        Hiển thị menu

        Nếu chọn 1:
            Hiển thị menu thuật toán
            Nhập thuật toán
            Kiểm tra lựa chọn
            Xếp bản sao danh sách
            In sản phẩm và số phép so sánh

        Nếu chọn 2:
            Nhập mã, tên, giá
            Kiểm tra dữ liệu
            Nếu hợp lệ:
                Thêm sản phẩm
            Ngược lại:
                In lỗi

        Nếu chọn 3:
            Tạo dữ liệu ngẫu nhiên
            Với mỗi kích thước:
                Đo Selection sort
                Đo Bubble sort
                Đo Insertion sort
            In bảng thời gian

        Nếu chọn 4:
            In lời chào
            Kết thúc

        Ngược lại:
            In lỗi

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

### Dữ liệu ban đầu

    [DMX104, DMX101, DMX107, DMX102, DMX110]

Giá tương ứng:

    [1290, 690, 890, 690, 2190]

Thứ tự đúng:

    [DMX101, DMX102, DMX107, DMX104, DMX110]

### 3.1. Selection sort

Selection sort tìm sản phẩm nhỏ nhất trong phần chưa được xếp rồi đổi chỗ.

- Lượt 1: 4 phép so sánh, đưa DMX101 lên đầu.
- Lượt 2: 3 phép so sánh, đưa DMX102 lên vị trí thứ hai.
- Lượt 3: 2 phép so sánh, đưa DMX107 lên vị trí thứ ba.
- Lượt 4: 1 phép so sánh, giữ DMX104.

Tổng:

    4 + 3 + 2 + 1 = 10 phép so sánh.

Kết quả:

    [DMX101, DMX102, DMX107, DMX104, DMX110]

### 3.2. Bubble sort

Bubble sort so sánh hai sản phẩm liền kề và đổi chỗ nếu sai thứ tự.

**Lượt 1:**

    [DMX104, DMX101, DMX107, DMX102, DMX110]
    [DMX101, DMX104, DMX107, DMX102, DMX110]
    [DMX101, DMX107, DMX104, DMX102, DMX110]
    [DMX101, DMX107, DMX102, DMX104, DMX110]

Có 4 phép so sánh.

**Lượt 2:**

    [DMX101, DMX107, DMX102, DMX104, DMX110]
    [DMX101, DMX102, DMX107, DMX104, DMX110]
    [DMX101, DMX102, DMX104, DMX107, DMX110]

Có 3 phép so sánh.

**Lượt 3:**

    [DMX101, DMX102, DMX104, DMX107, DMX110]

Có 2 phép so sánh, không đổi chỗ.

Cờ swapped = False nên dừng.

Tổng:

    4 + 3 + 2 = 9 phép so sánh.

### 3.3. Insertion sort

Insertion sort lấy từng sản phẩm và chèn vào đúng vị trí trong phần danh sách đã xếp.

- DMX101 so sánh với DMX104: 1 lần.
- DMX107 so sánh với DMX104: 1 lần.
- DMX102 so sánh với DMX107, DMX104 và DMX101: 3 lần.
- DMX110 so sánh với DMX107: 1 lần.

Tổng theo cách đếm mỗi cặp sản phẩm một lần:

    1 + 1 + 3 + 1 = 6 phép so sánh.

Lưu ý: Đề yêu cầu kết quả 7 nhưng cách đếm trên cho kết quả 6. Cần thống nhất lại quy ước đếm trước khi đánh giá kết quả kiểm tra.

## 4. Bảng số đo trên máy

Chạy chức năng 3 để lấy số liệu thực tế.

| n | Selection (ms) | Bubble (ms) | Insertion (ms) |
|---|---:|---:|---:|
| 500 | Điền kết quả | Điền kết quả | Điền kết quả |
| 1000 | Điền kết quả | Điền kết quả | Điền kết quả |
| 2000 | Điền kết quả | Điền kết quả | Điền kết quả |

Phiên bản Python: Ghi kết quả từ python --version.

Máy đo: Ghi CPU và RAM của máy đang sử dụng.

### Cách tính mức tăng thời gian

Khi n tăng gấp đôi:

    Tỷ lệ tăng = Thời gian lần sau / Thời gian lần trước

Ví dụ:

    Tỷ lệ = T(1000) / T(500)

Với các thuật toán có độ phức tạp trung bình O(n²), khi n tăng gấp đôi, thời gian thường tăng gần 4 lần.

## 5. Nhận xét

### So sánh ba thuật toán

- Selection sort: luôn thực hiện n(n-1)/2 phép so sánh, không phụ thuộc thứ tự ban đầu.
- Bubble sort: có cờ dừng sớm nên hiệu quả khi dữ liệu gần hoặc đã được xếp.
- Insertion sort: hiệu quả với dữ liệu đã gần đúng thứ tự, số phép so sánh có thể ít hơn hai thuật toán còn lại.

### Vì sao số phép so sánh tốt hơn thời gian?

Số phép so sánh là thước đo độc lập với cấu hình máy tính, phiên bản Python và tải hệ thống.

Thời gian chạy phụ thuộc CPU, RAM, hệ điều hành và môi trường thực thi.

Vì vậy, số phép so sánh phù hợp để phân tích thuật toán về mặt lý thuyết, còn timeit giúp đánh giá hiệu năng thực tế.

### Kết luận

- Selection sort có số phép so sánh ổn định nhưng không có khả năng dừng sớm.
- Bubble sort phù hợp khi dữ liệu gần như đã được xếp.
- Insertion sort thường phù hợp với danh sách nhỏ hoặc gần đúng thứ tự.
- Cần kết hợp số phép so sánh và thời gian chạy để đánh giá hiệu quả.
