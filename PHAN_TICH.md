# Thiết kế chương trình tính cước taxi theo bậc

## 1. Dữ liệu vào và kết quả

- Xem bảng cước: chỉ cần loại xe đang chọn, in các ngưỡng và đơn giá tương ứng. Mặc định là xe 4 chỗ.
- Chọn xe: nhập 4 hoặc 7; ví dụ nhập 7 thì in "Đang tính cho xe 7 chỗ". Nếu nhập 5 thì báo "Lỗi: Loại xe phải là 4 hoặc 7" và không đổi xe.
- Tính một chuyến: nhận chuỗi km, ví dụ 12.5, rồi in "12.5 km | bậc 3 | 188.200đ" với xe 4 chỗ.
- Tính nhiều chuyến: nhận chuỗi phân cách bằng dấu chấm phẩy. Bỏ những mục rỗng. Khi mọi chuyến đều hợp lệ, in các dòng cước và tổng số chuyến, tổng tiền. Ví dụ 12.5; 0.8; 31 với xe 4 chỗ có tổng 635.000đ.
- Thoát: chọn 5, in "Tạm biệt!" và kết thúc.
- Chọn menu sai: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." rồi quay lại menu.

### Các trường hợp cần kiểm tra

| Trường hợp | Kết quả mong đợi |
|---|---|
| 1, 10, 30 km | Lần lượt thuộc bậc 1, 2, 3 |
| 10.1 km | Bậc 3, xe 4 chỗ trả 155.560đ |
| 0, 1000, 12.55, 1,5, 5., chữ | Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân |
| 12.5 km | Chỉ tính 2.5 km ở giá bậc 3, không tính cả chuyến bằng giá bậc 3 |
| 3; 0; 5 | Báo Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân; không in dòng cước hay tổng |
| ; | Lỗi: Chưa nhập chuyến nào |
| 100.000 chuyến | Xử lý trong giới hạn 2 giây của bộ kiểm thử |

## 2. Luồng xử lý

1. Đặt xe hiện tại là "4".
2. In menu, đọc lựa chọn.
3. Dùng match-case gọi chức năng tương ứng. Các hàm nhập và in nằm ở main.py, còn cuoc_taxi.py chỉ nhận dữ liệu và trả kết quả.
4. Khi chọn xe, chỉ thay xe hiện tại sau khi kiểm tra thành công.
5. Khi tính nhiều chuyến, nhận danh sách kết quả hoàn chỉnh từ many_trips trước khi in; nếu có lỗi thì chỉ báo lỗi.
6. Bắt ValueError để chương trình tiếp tục, quay lại bước 2. Nếu chọn 5 hoặc hết dữ liệu nhập thì kết thúc.

## 3. Chọn phương pháp tìm bậc

LIMITS = [10, 100, 300] là các ngưỡng tính theo 0,1 km.

| Quãng đường (km) | Đơn vị 0,1 km | bisect_left (chỉ số / bậc) | bisect_right (chỉ số / bậc) |
|---:|---:|---:|---:|
| 1 | 10 | 0 / 1 | 1 / 2 |
| 1.1 | 11 | 1 / 2 | 1 / 2 |
| 10 | 100 | 1 / 2 | 2 / 3 |
| 10.1 | 101 | 2 / 3 | 2 / 3 |
| 30 | 300 | 2 / 3 | 3 / 4 |
| 30.1 | 301 | 3 / 4 | 3 / 4 |

bisect_left tìm vị trí chèn trước phần tử bằng nó, nên đúng ngưỡng vẫn ở bậc dưới. bisect_right chèn sau phần tử bằng nó nên sẽ sang bậc kế tiếp. Chọn bisect_left và cộng 1 khi in số bậc.

## 4. Tính tiền bằng quãng đường còn lại

Ban đầu remaining bằng toàn bộ quãng đường, total bằng 0, previous bằng 0.
Với mỗi ngưỡng, độ rộng của bậc là limit - previous. Lấy phần nhỏ hơn giữa remaining và độ rộng đó, tính tiền bằng distance * rate // 10 rồi trừ distance khỏi remaining. Cập nhật previous thành limit. Nếu đã hết quãng đường thì trả tổng. Sau khi đi qua mọi ngưỡng, tính phần còn lại bằng giá bậc cuối.

### Chạy tay 12.5 km, xe 4 chỗ

| Bậc | Quãng đường tính tiền (đơn vị 0,1 km) | Còn lại | Tiền |
|---|---:|---:|---:|
| 1 | 10 | 115 | 12.000đ |
| 2 | 90 | 25 | 142.200đ |
| 3 | 25 | 0 | 34.000đ |

Tổng = 12.000 + 142.200 + 34.000 = 188.200đ.
Đúng 10 km thì tổng là 154.200đ; thêm 0.1 km mất 1.360đ.

Khi đọc 12.5, tách bằng partition(".") rồi ghép 12 và 5 thành 125. Nếu không có dấu chấm, ghép thêm 0. Kiểm tra chữ số trước khi chuyển sang int. Lưu số nguyên giúp tránh sai số biểu diễn của float khi so sánh ngưỡng. Các đơn giá trong bảng đều chia hết cho 10, vì vậy phép chia nguyên trong công thức cho kết quả chính xác.

## 5. Thêm bậc và độ phức tạp

Với m ngưỡng, bisect_left tìm bậc mất O(log m) thời gian và O(1) bộ nhớ phụ. Hàm fare duyệt tối đa m ngưỡng nên mất O(m) thời gian, O(1) bộ nhớ phụ. Với n chuyến có độ dài chuỗi nhập giới hạn, thời gian xử lý là O(nm) (m >= 1), bộ nhớ O(n) để chứa các chuyến và danh sách chuỗi khi tách. Khi bảng cước cố định, thời gian tăng tuyến tính theo n.

Nếu muốn thêm bậc, bổ sung ngưỡng vào LIMITS theo thứ tự tăng dần và cập nhật cả hai danh sách đơn giá trong RATES sao cho số giá bằng số ngưỡng cộng 1. Không cần thêm điều kiện if-elif hay sửa công thức tính tiền. Nếu đơn giá mới không chia hết cho 10, cần xác định quy tắc làm tròn tiền.

## 6. Kiểm thử

Chạy python kiem_tra.py với bộ kiểm tra giữ nguyên. Bốn mục kiểm tra gồm dữ liệu và ngưỡng, cước lũy tiến, nhiều chuyến (100.000 chuyến trong 2 giây), và kịch bản chạy menu.
