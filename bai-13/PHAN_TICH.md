PHÂN TÍCH – GIÁ THAM CHIẾU LAZADA
1. Phân tích Input/Output
1.1. kth_cheapest_v1(prices, k)
- prices: list[int] hoặc list[float], chứa giá các sản phẩm.
- k: int, điều kiện hợp lệ 1 <= k <= len(prices).
- Trả về một giá trị số là giá thấp thứ k, tính cả các giá trùng nhau.
- Không sửa list gốc vì thuật toán làm việc trên bản sao.
- Ví dụ: prices = [259, 99, 149, 389, 129, 99, 459, 75, 199], k = 3 trả về 99.
1.2. kth_cheapest_v2(prices, k)
- Input và output giống kth_cheapest_v1.
- Cách làm khác: chỉ chọn lần lượt k giá nhỏ nhất, không sắp xếp phần còn lại.
- Không sửa list gốc vì cũng tạo bản sao.
- Giá trùng được tính thành nhiều phần tử. Với ví dụ trên, k = 2 và k = 3 đều trả về 99.
1.3. reference_line(prices, k)
- prices: list giá sản phẩm.
- k: số nguyên chỉ thứ hạng giá cần lấy.
- Kiểm tra theo thứ tự:
  1. Nếu danh sách rỗng, trả về Không có sản phẩm.
  2. Nếu k không phải số nguyên hợp lệ, nhỏ hơn 1 hoặc lớn hơn số sản phẩm, trả về k phải từ 1 đến <số món>.
  3. Nếu hợp lệ, trả về Giá thấp thứ k: <giá> nghìn.
- Bẫy danh sách rỗng được kiểm tra trước k, do đó reference_line([], 1) trả về Không có sản phẩm.
- Hai hàm tìm giá không thay đổi prices; reference_line cũng không thay đổi danh sách.
2. Đề xuất hai giải pháp
Giải pháp 1 – Insertion sort toàn bộ bản sao (kth_cheapest_v1)
Tạo bản sao của danh sách, sau đó dùng Insertion sort để sắp xếp tăng dần toàn bộ giá. Giá thấp thứ k nằm ở chỉ số k - 1. Cách này dễ hiểu và dễ kiểm tra, nhưng vẫn sắp xếp cả những phần tử không cần thiết khi k nhỏ.

Các bước:
- B1: Sao chép prices thành working.
- B2: Duyệt index từ 1 đến n - 1.
- B3: Lưu giá hiện tại, so sánh với các giá đứng trước.
- B4: Dịch các giá lớn hơn sang phải.
- B5: Đặt giá hiện tại vào vị trí trống.
- B6: Sau khi sắp xếp xong, trả về working[k - 1].
Minh họa với k = 3:

List ban đầu:
[259, 99, 149, 389, 129, 99, 459, 75, 199]
List làm việc sau từng lượt chèn:
Lượt	Giá đang chèn	List sau lượt
1	99	[99, 259, 149, 389, 129, 99, 459, 75, 199]
2	149	[99, 149, 259, 389, 129, 99, 459, 75, 199]
3	389	[99, 149, 259, 389, 129, 99, 459, 75, 199]
4	129	[99, 129, 149, 259, 389, 99, 459, 75, 199]
5	99	[99, 99, 129, 149, 259, 389, 459, 75, 199]
6	459	[99, 99, 129, 149, 259, 389, 459, 75, 199]
7	75	[75, 99, 99, 129, 149, 259, 389, 459, 199]
8	199	[75, 99, 99, 129, 149, 199, 259, 389, 459]
Số phép so sánh giá ở từng lượt lần lượt là 1, 2, 1, 4, 5, 1, 7, 4, tổng cộng 25 phép so sánh. Kết quả tại chỉ số k - 1 = 2 là 99.
Giải pháp 2 – Selection sort từng phần (kth_cheapest_v2)
Tạo bản sao của danh sách. Mỗi lượt tìm giá nhỏ nhất trong đoạn chưa xét rồi đổi nó về đầu đoạn; chỉ thực hiện k lượt, vì vậy không cần sắp xếp phần còn lại. Phần tử ở chỉ số k - 1 sau k lượt chính là giá thấp thứ k.

Các bước:
- B1: Sao chép prices thành working.
- B2: Lặp start từ 0 đến k - 1.
- B3: Đặt min_index = start.
- B4: Duyệt phần còn lại từ start + 1 đến cuối, tìm chỉ số có giá nhỏ nhất.
- B5: Đổi phần tử nhỏ nhất với phần tử tại start.
- B6: Sau k lượt, trả về working[k - 1].
Minh họa với k = 3:
Lượt	Giá nhỏ nhất tìm được	List sau khi đổi	So sánh
1	75	[75, 99, 149, 389, 129, 99, 459, 259, 199]	8
2	99	[75, 99, 149, 389, 129, 99, 459, 259, 199]	7
3	99	[75, 99, 99, 389, 129, 149, 459, 259, 199]	6
Tổng số phép so sánh là 21. Giá ở chỉ số 2 là 99. Các phần tử phía sau chỉ số 2 chưa cần được sắp xếp.
3. Đếm phép so sánh và đo thực nghiệm
3.1. Công thức
Gọi n là số phần tử, k là thứ hạng cần tìm.

Giải pháp 1 – Insertion sort:
- Số phép so sánh phụ thuộc thứ tự dữ liệu.
- Tốt nhất: n - 1 phép so sánh khi danh sách đã tăng dần.
- Xấu nhất: n(n - 1) / 2 phép so sánh khi danh sách giảm dần.
- Với dữ liệu ngẫu nhiên có các giá trị phân biệt, số phép so sánh trung bình xấp xỉ n(n - 1) / 4.
- Độ phức tạp thời gian trung bình/xấu nhất: O(n²).
Giải pháp 2 – Selection sort từng phần:

Mỗi lượt lần lượt so sánh với toàn bộ phần tử còn lại:
- Lượt 1: n - 1.
- Lượt 2: n - 2.
- ...
- Lượt k: n - k.
Tổng:
C2(n, k) = (n - 1) + (n - 2) + ... + (n - k)
         = k*n - k*(k + 1)/2
Với k = 3: C2(n, 3) = 3*n - 6, độ phức tạp O(n*k), và khi k nhỏ có thể xem là O(n).
3.2. Kết quả đo
Dữ liệu đo được tạo bằng random.Random(20261220) và randint(1, 10_000_000). Biến đếm chỉ tăng khi hai giá được so sánh. Thời gian đo bằng timeit, mỗi kích thước chạy một lần để so sánh tương đối.
n	k	V1: số so sánh	V2: số so sánh	V1: thời gian (giây)	V2: thời gian (giây)
1.000	3	249.300	2.994	0,026764	0,000135
2.000	3	984.447	5.994	0,111593	0,000279
4.000	3	3.974.474	11.994	0,416464	0,000705
Số so sánh V2 khớp công thức: lần lượt 3*1000-6 = 2994, 3*2000-6 = 5994, 3*4000-6 = 11994. V1 có số phép so sánh tăng gần theo bình phương n.

Thông tin môi trường đo:
- Python: 3.13.5.
- Nền tảng runtime: Linux 6.18.64, x86_64.
- Runtime báo 3 CPU khả dụng; thông tin model CPU vật lý không được cung cấp nên không ghi suy đoán.
- Thời gian có thể thay đổi theo máy và tải hệ thống.
Kiểm tra yêu cầu 5.000 sản phẩm, k = 3, gọi liên tiếp 100 lần: reference_line dùng V2 hoàn thành trong 0,046692 giây ở lần đo này, thấp hơn giới hạn 2 giây.
4. So sánh hai giải pháp
Tiêu chí	V1 – Insertion sort toàn bộ	V2 – Selection sort từng phần
Thời gian Big-O	O(n²) trung bình/xấu nhất	O(n*k), k nhỏ thì gần O(n)
Bộ nhớ phụ	O(n), do sao chép list	O(n), do sao chép list
Kết quả đo	4.000 phần tử: 0,416464 giây	4.000 phần tử: 0,000705 giây
Dễ đọc, bảo trì	Dễ hiểu, nhưng phải dịch nhiều phần tử	Dễ hiểu, mỗi lượt chỉ tìm min rồi đổi chỗ
Phù hợp k nhỏ, gọi nhiều lần	Không phù hợp vì sắp xếp toàn bộ	Phù hợp vì chỉ quét k lượt
Lựa chọn cho reference_line
Chọn V2 – Selection sort từng phần. Trang chỉ cần giá thấp thứ k, đặc biệt ví dụ k = 3, nên không cần sắp xếp toàn bộ danh sách. Kết quả đo cho thấy V2 nhanh hơn đáng kể và đáp ứng yêu cầu 100 lần gọi với 5.000 sản phẩm.

Lựa chọn này không còn tối ưu khi k gần n, vì V2 tiến gần O(n²). Nếu cần truy vấn nhiều giá trị k khác nhau trên cùng danh mục, nên cân nhắc sắp xếp một lần rồi trả lời các truy vấn bằng chỉ số, hoặc dùng một thuật toán chọn phần tử phù hợp hơn.
5. Kiểm tra các bẫy dữ liệu
Bẫy	Dữ liệu kiểm tra	Kết quả mong đợi
Giá trùng	[259, 99, 149, 389, 129, 99, 459, 75, 199], k = 2 và 3	Cả hai đều trả 99
k ngoài khoảng	k = 0, k = -1, k = 10 với 9 sản phẩm	k phải từ 1 đến 9
Danh mục rỗng	reference_line([], 1)	Không có sản phẩm
Không sửa dữ liệu	Gọi V1, V2, reference_line trên list ban đầu	List giữ nguyên thứ tự ban đầu
Danh mục lớn	5.000 giá, gọi reference_line(prices, 3) 100 lần	0,046692 giây trong lần đo
6. Kết luận
Hai giải pháp trả cùng giá trị và không sửa dữ liệu đầu vào, nhưng khác cách triển khai:
- V1 sắp xếp toàn bộ bản sao bằng Insertion sort.
- V2 chỉ tìm k giá nhỏ nhất bằng Selection sort từng phần.
Với bài toán k nhỏ và truy vấn lặp lại, chọn V2 cho reference_line vì giảm số phép so sánh từ mức gần O(n²) xuống O(n*k).