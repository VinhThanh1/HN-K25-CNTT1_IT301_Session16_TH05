1. Input / Output
Chức năng	Dữ liệu nhập (kiểu)	Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
make_products()	Không có	Trả về danh sách 5 sản phẩm mẫu, mỗi phần tử có dạng [mã, tên, giá].	Không có
add_product(products, code, name, price_text)	Danh sách sản phẩm; mã, tên và giá dạng chuỗi	Thêm [mã đã viết hoa, tên đã bỏ khoảng trắng, giá kiểu int] vào cuối danh sách; trả mã chuẩn hóa.	Mã phải có dạng DMX và 3 chữ số; Mã đã có: <mã>; Tên sản phẩm không được để trống; Giá phải là số nguyên từ 10 đến 100000. Khi lỗi, danh sách không đổi.
sort_products(products, algorithm)	"Danh sách sản phẩm; thuật toán ""selection"", ""bubble"" hoặc ""insertion"""	Trả về (danh sách mới đã xếp, số phép so sánh). Xếp giá tăng dần, cùng giá thì mã tăng dần.	Thuật toán phải là selection, bubble hoặc insertion. Danh sách gốc không đổi.
bench(sizes)	Danh sách số lượng sản phẩm, ví dụ [500, 1000, 2000]	Trả về các dòng (n, ms_selection, ms_bubble, ms_insertion). Mỗi thuật toán chạy một lần trên cùng dữ liệu của n đó.	Không có dữ liệu nhập từ người dùng; kích thước được truyền từ chương trình.
Menu 1 – Xem sản phẩm	"Lựa chọn thuật toán ""1"", ""2"" hoặc ""3"""	In danh sách đã xếp và Số phép so sánh: <k>.	Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.
Menu 2 – Thêm sản phẩm	Mã, tên, giá (đều đọc từ bàn phím dưới dạng chuỗi)	In Đã thêm <mã>.	In Lỗi: <thông báo> theo các lỗi của add_product.
Menu 3 – Đo thời gian	Không nhập thêm; dùng n = 500, 1000, 2000	In tiêu đề và thời gian của ba thuật toán theo mili giây.	Không có
Menu 4 – Thoát	"Lựa chọn ""4"""	In Tạm biệt! và kết thúc vòng lặp.	Lựa chọn ngoài 1–4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.
Quy tắc kiểm tra dữ liệu:
- Mã được bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa. Mã hợp lệ phải có đúng 6 ký tự: DMX theo sau bởi đúng 3 chữ số. Ví dụ dmx115 được chuẩn hóa thành DMX115.
- Kiểm tra mã trùng không phân biệt hoa thường.
- Tên sản phẩm sau khi bỏ khoảng trắng không được rỗng.
- Giá phải chuyển được thành số nguyên và nằm trong khoảng 10 đến 100000. Giá thập phân như 1.5, chữ, số âm và số ngoài khoảng đều không hợp lệ.
- Chỉ thêm sản phẩm sau khi tất cả dữ liệu hợp lệ, vì vậy dữ liệu sai không làm thay đổi danh sách.
- Mỗi thuật toán làm việc trên bản sao từng sản phẩm, không sửa danh sách gốc.
- Một phép so sánh được tính mỗi lần thuật toán đối chiếu hai sản phẩm theo khóa (giá, mã). Với Insertion Sort, lần so sánh cuối cùng làm điều kiện vòng lặp dừng vẫn được tính; lần kiểm tra j >= 0 không phải phép so sánh hai sản phẩm nên không tính.
2. Luồng chương trình (cả menu phụ)
Khởi tạo và menu chính
1. Gọi make_products() để tạo danh sách sản phẩm mẫu theo thứ tự nhập.
2. Hiển thị menu chính trong vòng lặp.
3. Đọc lựa chọn:
   - 1: mở menu phụ chọn thuật toán.
   - 2: nhập mã, tên, giá; gọi add_product; in mã vừa thêm hoặc in Lỗi: ....
   - 3: gọi bench([500, 1000, 2000]), sau đó in bảng thời gian.
   - 4: in Tạm biệt! và kết thúc.
   - Khác: in thông báo lựa chọn menu chính không hợp lệ và lặp lại.
Menu phụ chức năng 1
1. In ba lựa chọn Selection Sort, Bubble Sort và Insertion Sort.
2. Đọc lựa chọn thuật toán.
3. Nếu không phải 1, 2 hoặc 3, in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3. rồi quay lại menu chính.
4. Nếu hợp lệ, ánh xạ lần lượt sang "selection", "bubble" hoặc "insertion".
5. Gọi sort_products(products, algorithm).
6. In từng sản phẩm theo định dạng mã | tên | giá nghìn.
7. In số phép so sánh.
Mã giả thêm sản phẩm
NHẬP code, name, price_text
CHUẨN HÓA code thành chữ hoa và bỏ khoảng trắng
NẾU code không đúng DMX + 3 chữ số: báo lỗi và dừng thao tác
NẾU code đã tồn tại: báo lỗi và dừng thao tác
CHUẨN HÓA name
NẾU name rỗng: báo lỗi và dừng thao tác
CHUYỂN price_text thành số nguyên
NẾU không chuyển được hoặc ngoài 10..100000: báo lỗi và dừng thao tác
THÊM [code, name, price] vào products
TRẢ VỀ code
Mã giả đo thời gian
DÙNG random.Random(5)
VỚI MỖI n trong [500, 1000, 2000]:
    TẠO n sản phẩm ngẫu nhiên trước khi đo
    VỚI MỖI thuật toán trong [selection, bubble, insertion]:
        DÙNG timeit đo một lần gọi sort_products trên cùng dữ liệu
    LƯU (n, thời gian selection, thời gian bubble, thời gian insertion)
TRẢ VỀ các dòng kết quả
3. Chạy tay ba thuật toán trên 5 sản phẩm
Dữ liệu ban đầu
Vị trí	Mã	Giá (nghìn)
1	DMX104	1290
2	DMX101	690
3	DMX107	890
4	DMX102	690
5	DMX110	2190
Thứ tự đúng theo (giá, mã) là:

DMX101 (690), DMX102 (690), DMX107 (890), DMX104 (1290), DMX110 (2190).
3.1. Selection Sort
Selection Sort tìm phần tử nhỏ nhất trong phần chưa xếp ở mỗi lượt. Mỗi lượt so sánh phần tử nhỏ nhất hiện tại với tất cả phần tử còn lại, nên tổng số phép so sánh là:
- Lượt 1: 4 phép so sánh, đưa DMX101 về đầu.
- Lượt 2: 3 phép so sánh, đưa DMX102 vào vị trí thứ hai.
- Lượt 3: 2 phép so sánh, giữ DMX107 ở vị trí thứ ba.
- Lượt 4: 1 phép so sánh, giữ DMX104 ở vị trí thứ tư.
Tổng: 4 + 3 + 2 + 1 = 10 phép so sánh.
3.2. Bubble Sort có cờ dừng sớm
So sánh hai sản phẩm liền kề; nếu sản phẩm bên trái đứng sau sản phẩm bên phải theo (giá, mã) thì đổi chỗ. Sau mỗi lượt, nếu không có đổi chỗ thì dừng.
Lượt	Các phép so sánh và đổi chỗ	Danh sách sau lượt	Cờ swapped	Số phép so sánh lượt
1	DMX104–DMX101 đổi; DMX104–DMX107 đổi; DMX104–DMX102 đổi; DMX104–DMX110 giữ	DMX101, DMX107, DMX102, DMX104, DMX110	True	4
2	DMX101–DMX107 giữ; DMX107–DMX102 đổi; DMX107–DMX104 giữ	DMX101, DMX102, DMX107, DMX104, DMX110	True	3
3	DMX101–DMX102 giữ; DMX102–DMX107 giữ	Không đổi	False	2
Tổng: 4 + 3 + 2 = 9 phép so sánh. Lượt 3 vẫn được tính vì thuật toán cần một lượt không đổi chỗ để xác nhận danh sách đã xếp xong.
3.3. Insertion Sort
Insertion Sort lấy từng sản phẩm từ vị trí thứ hai và chèn vào đúng vị trí trong phần bên trái đã xếp.
Bước chèn	Sản phẩm đang chèn	Các phép so sánh	Kết quả sau khi chèn	Số phép so sánh
1	DMX101 (690)	DMX104 (1290) > DMX101 (690), dịch DMX104	DMX101, DMX104, DMX107, DMX102, DMX110	1
2	DMX107 (890)	DMX104 (1290) > DMX107 (890), dịch DMX104; DMX101 (690) < DMX107 (890), dừng	DMX101, DMX107, DMX104, DMX102, DMX110	2
3	DMX102 (690)	DMX104 (1290) > DMX102 (690), dịch; DMX107 (890) > DMX102 (690), dịch; DMX101 (690) < DMX102 (690) theo mã, dừng	DMX101, DMX102, DMX107, DMX104, DMX110	3
4	DMX110 (2190)	DMX104 (1290) < DMX110 (2190), dừng	Không đổi	1
Tổng: 1 + 2 + 3 + 1 = 7 phép so sánh.
Tổng hợp số phép so sánh
Thuật toán	Số phép so sánh
Selection Sort	10
Bubble Sort có cờ	9
Insertion Sort	7
Cả ba thuật toán đều cho cùng kết quả. Với dữ liệu mẫu này, Insertion Sort có số phép so sánh ít nhất.
4. Bảng số đo trên máy của bạn
Đo bằng timeit, mỗi thuật toán chạy một lần trên bản sao dữ liệu. Dữ liệu sản phẩm được tạo trước khi bắt đầu bấm giờ; ba thuật toán dùng cùng một danh sách đầu vào cho mỗi n. Bộ sinh ngẫu nhiên là random.Random(5).

Môi trường đo trong phiên chạy này:
- Python: 3.13.5
- Nền tảng: Linux x86_64 (glibc 2.41)
- Bộ xử lý: môi trường không cung cấp tên CPU.
n	selection (ms)	bubble (ms)	insertion (ms)
500	14.6	18.4	7.4
1000	57.1	78.3	36.6
2000	225.0	328.2	165.6
Khi n gấp đôi, thời gian tăng bao nhiêu lần?
Thuật toán	1000 / 500	2000 / 1000
Selection Sort	3.91 lần	3.94 lần
Bubble Sort	4.25 lần	4.19 lần
Insertion Sort	4.93 lần	4.52 lần
Các thuật toán đều có độ phức tạp thời gian trung bình/xấu nhất O(n²), nên khi n tăng gấp đôi, thời gian thường tăng xấp xỉ 4 lần. Số đo thực tế có thể lệch do tải hệ thống, bộ nhớ đệm, trình thông dịch và sai số đo; Insertion Sort có thể biến động nhiều hơn do số lần dịch phần tử phụ thuộc thứ tự dữ liệu.

5. Nhận xét
- Selection Sort: luôn thực hiện đúng n(n-1)/2 phép so sánh, không phụ thuộc thứ tự ban đầu. Số lần đổi chỗ ít, nhưng vẫn phải quét toàn bộ phần chưa xếp.
- Bubble Sort có cờ: có thể dừng sớm khi dữ liệu đã xếp hoặc gần xếp. Với 100 sản phẩm đã xếp chỉ cần 99 phép so sánh; nhưng với dữ liệu đảo ngược cần 4950 phép so sánh.
- Insertion Sort: hiệu quả khi dữ liệu đã hoặc gần đúng thứ tự. Với dữ liệu ngẫu nhiên, số phép so sánh và dịch phần tử có thể tăng gần bậc hai.
- Cùng giá: cả ba thuật toán so sánh thêm mã sản phẩm để bảo đảm mã nhỏ hơn đứng trước.
- Không sửa dữ liệu gốc: sort_products tạo bản sao trước khi sắp xếp; vì vậy người dùng có thể xem bằng nhiều thuật toán mà danh sách nhập ban đầu vẫn giữ nguyên.
- Vì sao số phép so sánh tốt hơn thời gian để so thuật toán? Số phép so sánh là số đếm trực tiếp theo thao tác thuật toán, ít phụ thuộc CPU, hệ điều hành, tải máy và môi trường chạy. Thời gian timeit phản ánh hiệu năng thực tế trên một máy cụ thể nhưng dễ dao động. Vì vậy nên dùng số phép so sánh để phân tích thuật toán và dùng thời gian để tham khảo hiệu năng triển khai.
- Với trang ngành hàng có dữ liệu gần như đã xếp, Bubble Sort có cờ hoặc Insertion Sort có thể tận dụng tính gần đúng thứ tự. Nếu dữ liệu thường xuyên lớn và ngẫu nhiên, cả ba thuật toán O(n²) đều không phải lựa chọn mở rộng tốt; cần cân nhắc thuật toán O(n log n) trong hệ thống thực tế.