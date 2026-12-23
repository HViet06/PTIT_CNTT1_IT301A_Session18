
# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem suất chiếu | Lựa chọn 1 hoặc 2 | Danh sách được xếp theo giờ hoặc ghế trống; in số lượt xếp | Lựa chọn khác 1 hoặc 2: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. |
| Thêm suất | Mã suất, tên phim, giờ chiếu, số ghế | Thêm suất mới và in mã suất | Mã trống/trùng, tên phim trống, giờ sai hoặc số ghế không hợp lệ |
| Đặt vé | Mã suất, số vé | Trừ số ghế trống và thông báo số ghế còn lại | Mã không tồn tại, số vé ngoài 1-10 hoặc số vé lớn hơn số ghế còn |
| Thoát | Lựa chọn 4 | In Tạm biệt! và kết thúc chương trình | Không có |

### Các trường hợp kiểm tra dữ liệu

- Giờ hợp lệ: 08:00 đến 23:59, đúng định dạng HH:MM.
- Giờ không hợp lệ: 07:59, 24:00, 9:15, 09:60, 09-15, chữ.
- Mã suất được chuyển thành chữ hoa và loại bỏ khoảng trắng.
- Tên phim không được để trống.
- Số ghế phải là số nguyên từ 0 đến 200.
- Số vé phải là số nguyên từ 1 đến 10.
- Nếu đặt vé vượt số ghế còn lại, không thay đổi dữ liệu.
- Nếu mã suất không tồn tại, thông báo lỗi và tiếp tục chương trình.
- Khi xem suất chiếu, không thay đổi danh sách gốc.

## 2. Luồng chương trình

### Bước 1: Khởi tạo

- Gọi make_shows() để tạo danh sách 5 suất chiếu.
- Hiển thị menu chính.

### Bước 2: Xử lý lựa chọn

- Chọn 1: Hiển thị menu phụ.
  - Chọn 1: Xếp theo giờ tăng dần.
  - Chọn 2: Xếp theo ghế trống giảm dần.
  - Lựa chọn khác: In thông báo lỗi và quay lại menu chính.
- Chọn 2: Nhập mã suất, tên phim, giờ chiếu và số ghế. Kiểm tra dữ liệu rồi thêm suất.
- Chọn 3: Nhập mã suất và số vé. Kiểm tra điều kiện rồi cập nhật ghế trống.
- Chọn 4: In lời chào tạm biệt và kết thúc.
- Lựa chọn khác: In thông báo lỗi và quay lại menu chính.

### Bước 3: Tiếp tục

Sau mỗi thao tác, chương trình quay lại menu chính, trừ khi người dùng chọn thoát.

### Mã giả

    Khởi tạo danh sách suất chiếu

    Lặp vô hạn:
        Hiển thị menu chính
        Nhập lựa chọn

        Nếu lựa chọn = 1:
            Hiển thị menu phụ
            Nhập cách xếp

            Nếu cách xếp không hợp lệ:
                In thông báo lỗi
            Ngược lại:
                Tạo bản sao danh sách
                Bubble sort có cờ dừng sớm
                In danh sách và số lượt

        Nếu lựa chọn = 2:
            Nhập thông tin suất chiếu
            Kiểm tra dữ liệu
            Nếu hợp lệ:
                Thêm suất chiếu
            Nếu không:
                In lỗi

        Nếu lựa chọn = 3:
            Nhập mã suất và số vé
            Kiểm tra dữ liệu
            Nếu hợp lệ:
                Trừ số ghế còn lại
            Nếu không:
                In lỗi

        Nếu lựa chọn = 4:
            In lời chào
            Dừng chương trình

        Nếu lựa chọn khác:
            In thông báo lỗi

## 3. Hàm so sánh cho hai cách xếp

### Cách 1: Xếp theo giờ chiếu

Hàm so sánh hai suất a và b:

- Nếu giờ của a nhỏ hơn giờ của b thì a đứng trước.
- Nếu giờ bằng nhau thì so sánh mã suất.
- Mã suất nhỏ hơn theo thứ tự chữ cái đứng trước.

Điều kiện:

    a[2] < b[2]

Nếu giờ bằng nhau:

    a[0] < b[0]

### Cách 2: Xếp theo ghế trống

- Suất có nhiều ghế trống hơn đứng trước.
- Nếu số ghế bằng nhau thì so sánh mã suất.
- Mã suất nhỏ hơn theo thứ tự chữ cái đứng trước.

Điều kiện:

    a[3] > b[3]

Nếu số ghế bằng nhau:

    a[0] < b[0]

### Lưu ý

Hai cách xếp đều sử dụng Bubble sort.

Danh sách được sao chép trước khi xếp để không làm thay đổi thứ tự nhập ban đầu.

Không sử dụng sort() hoặc sorted().

## 4. Bubble sort có cờ

### 4.1. Nguyên lý

Bubble sort so sánh hai phần tử đứng cạnh nhau.

Nếu phần tử đứng trước không thỏa mãn điều kiện xếp thì đổi chỗ hai phần tử.

Sử dụng biến swapped:

- Ban đầu đặt swapped = False.
- Khi có đổi chỗ, đặt swapped = True.
- Kết thúc một lượt, nếu swapped vẫn False thì danh sách đã được xếp đúng và dừng.
- Nếu có đổi chỗ thì tiếp tục lượt tiếp theo.

Biến passes dùng để đếm số lượt đã thực hiện.

### 4.2. Các bước thuật toán

1. Sao chép danh sách suất chiếu.
2. Khởi tạo số lượt bằng 0.
3. Nếu danh sách có ít hơn 2 phần tử thì trả về ngay.
4. Bắt đầu một lượt Bubble sort.
5. Đặt cờ swapped = False.
6. Tăng số lượt lên 1.
7. So sánh từng cặp phần tử liền kề.
8. Nếu sai thứ tự thì đổi chỗ và đặt swapped = True.
9. Kết thúc lượt:
   - Nếu swapped = False thì dừng.
   - Nếu swapped = True thì tiếp tục lượt tiếp theo.
10. Trả về danh sách mới và số lượt.

### 4.3. Lưu đồ

    Bắt đầu
        |
        v
    Sao chép danh sách
        |
        v
    Khởi tạo passes = 0
        |
        v
    Danh sách có ít hơn 2 phần tử?
        | Có
        v
    Trả về danh sách và 0 lượt

        Không
        |
        v
    Bắt đầu một lượt
        |
        v
    swapped = False
    passes = passes + 1
        |
        v
    So sánh hai phần tử kề nhau
        |
        v
    Sai thứ tự?
      /     \
    Có       Không
    |          |
    v          |
    Đổi chỗ    |
    swapped=True
      \       /
        v
    Còn cặp cần so sánh?
      /       \
    Có         Không
    |            |
    Quay lại     v
    so sánh   swapped = False?
                /      \
              Có        Không
              |           |
              v           v
           Kết thúc    Lượt tiếp theo

### 4.4. Chạy tay Bubble sort theo giờ

Danh sách ban đầu:

    [S1, S2, S3, S4, S5]

Giờ chiếu:

    S1 = 19:30
    S2 = 09:15
    S3 = 14:00
    S4 = 10:45
    S5 = 21:50

**Lượt 1**

- S1 và S2: đổi chỗ vì 19:30 > 09:15.
- S1 và S3: đổi chỗ vì 19:30 > 14:00.
- S1 và S4: đổi chỗ vì 19:30 > 10:45.
- S1 và S5: giữ nguyên vì 19:30 < 21:50.

Kết quả:

    [S2, S3, S4, S1, S5]

    swapped = True
    passes = 1

**Lượt 2**

- S2 và S3: giữ nguyên.
- S3 và S4: đổi chỗ vì 14:00 > 10:45.
- S3 và S1: giữ nguyên vì 14:00 < 19:30.

Kết quả:

    [S2, S4, S3, S1, S5]

    swapped = True
    passes = 2

**Lượt 3**

- S2 và S4: giữ nguyên.
- S4 và S3: giữ nguyên.
- S3 và S1: giữ nguyên.

Kết quả:

    [S2, S4, S3, S1, S5]

    swapped = False
    passes = 3

### 4.5. Vì sao lượt cuối vẫn phải chạy?

Sau lượt 2, danh sách đã có vẻ đúng thứ tự.

Tuy nhiên, thuật toán chưa thể khẳng định chắc chắn nếu chưa kiểm tra các cặp phần tử liền kề.

Lượt 3 không phát hiện cặp nào sai thứ tự nên swapped vẫn bằng False.

Đây là dấu hiệu xác nhận danh sách đã được xếp hoàn chỉnh.

Vì vậy, kết quả là 3 lượt.

### 4.6. Kiểm tra trường hợp đặc biệt

- Danh sách đã xếp: thực hiện 1 lượt, không đổi chỗ, dừng.
- Danh sách chỉ lệch một cặp kề nhau: thực hiện 2 lượt, lượt đầu đổi chỗ, lượt sau xác nhận.
- Danh sách rỗng hoặc chỉ có một phần tử: 0 lượt.
- Hai suất cùng số ghế: so sánh tiếp theo mã suất để bảo đảm S1 đứng trước S5.
- Xem theo giờ và theo ghế liên tiếp: danh sách gốc vẫn giữ nguyên thứ tự nhập.
