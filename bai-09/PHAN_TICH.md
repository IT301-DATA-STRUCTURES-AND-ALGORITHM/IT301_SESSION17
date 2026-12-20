PHÂN TÍCH – BẢNG XẾP HẠNG SHOP LAZADA
1. Phân tích Input/Output
1.1. add(code, rating)
- Input:
  - code: chuỗi (str), mã shop có thể chứa khoảng trắng đầu/cuối hoặc chữ thường.
  - rating: số nguyên hoặc số thực (int/float), nằm trong đoạn từ 0 đến 5.
- Xử lý theo đúng thứ tự:
  1. Chuẩn hóa mã bằng normalize.
  2. Kiểm tra mã bằng is_valid_code.
  3. Kiểm tra điểm hợp lệ.
  4. Kiểm tra mã đã tồn tại trong Dictionary chưa.
  5. Tìm vị trí và chèn shop vào bảng.
- Output:
  - Thành công: Đã thêm SL101: 4.6 sao.
  - Mã sai: Mã không hợp lệ: SL1A4.
  - Điểm sai: Điểm không hợp lệ: 5.3.
  - Trùng mã: Shop đã có: SL101.
- Bẫy: " sl103 " được chuẩn hóa thành SL103; mã SL10, SL1A4, SL1001 không hợp lệ; điểm ngoài [0, 5] không làm thay đổi bảng.
1.2. update(code, rating)
- Input: code là chuỗi; rating là số nguyên hoặc số thực.
- Kiểm tra điểm trước, sau đó mới chuẩn hóa và tra cứu mã shop.
- Output:
  - Thành công: Đã cập nhật SL105: 3.8 -> 4.95 sao.
  - Điểm sai: Điểm không hợp lệ: 7.
  - Không tồn tại: Không có shop SL999.
- Khi cập nhật thành công, shop được lấy khỏi vị trí cũ rồi chèn lại vào vị trí đúng. Tổng số shop không đổi và không có bản ghi trùng.
1.3. top(k)
- Input: k là số nguyên, số lượng shop muốn lấy.
- Output: một list[str] gồm tối đa k dòng đầu bảng.
- k <= 0 trả về []; k lớn hơn số shop trả về toàn bộ bảng.
- Ví dụ: ["1. SL102 4.9 sao", "2. SL101 4.6 sao"].
1.4. rank_of(code)
- Input: code là chuỗi; được chuẩn hóa trước khi tra cứu.
- Output:
  - Có shop: SL103 đứng thứ 2/4.
  - Không có shop: Không có shop SL777.
2. Thiết kế cấu trúc dữ liệu
Sử dụng hai cấu trúc:
1. _ranking: List chứa các tuple (code, rating). List luôn được giữ đúng thứ tự xếp hạng.
2. _positions: Dictionary ánh xạ code -> index trong _ranking.
Ví dụ:
_ranking = [
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL105", 4.6),
    ("SL103", 3.8)
]

_positions = {
    "SL102": 0,
    "SL101": 1,
    "SL105": 2,
    "SL103": 3
}
Dictionary giúp kiểm tra trùng và tìm vị trí shop trong thời gian O(1) trung bình. Khi dịch chuyển các phần tử trong List, phải cập nhật lại chỉ số tương ứng trong Dictionary.
2.1. Quy tắc so sánh
Shop A đứng trước shop B nếu:
- Điểm A lớn hơn điểm B; hoặc
- Hai điểm bằng nhau và mã A nhỏ hơn mã B theo thứ tự chuỗi.
Mã giả:
HAM comes_before(A, B):
    NEU A.rating != B.rating:
        TRA VE A.rating > B.rating
    TRA VE A.code < B.code
2.2. Tìm vị trí chèn
Dùng tìm kiếm nhị phân trên List đã có thứ tự:
- left = 0, right = n.
- Tính middle = (left + right) // 2.
- Nếu phần tử tại middle đứng trước shop mới thì tìm bên phải.
- Ngược lại, tìm bên trái.
- Khi left == right, đó là vị trí chèn.
Thời gian tìm vị trí: O(log n). Việc dịch phần tử để tạo chỗ trống vẫn có thể mất O(n).
3. Giải thuật update
Các bước thực hiện:
- B1: Kiểm tra rating có phải số hợp lệ trong đoạn 0 đến 5 không.
- B2: Chuẩn hóa code.
- B3: Tra code trong _positions. Nếu không có, trả thông báo không tìm thấy.
- B4: Lấy vị trí cũ và điểm cũ của shop.
- B5: Xóa shop khỏi List bằng cách dịch các phần tử phía sau sang trái.
- B6: Cập nhật lại _positions cho những shop vừa dịch chuyển.
- B7: Tìm vị trí mới bằng tìm kiếm nhị phân.
- B8: Tạo chỗ trống bằng cách dịch các phần tử sang phải.
- B9: Đặt shop với điểm mới vào vị trí vừa tìm và cập nhật Dictionary.
- B10: Trả thông báo cập nhật.
Lưu đồ
```mermaid
flowchart TD
    A([Bắt đầu update]) --> B{Điểm hợp lệ?}
    B -- Không --> C[Trả về lỗi điểm]
    B -- Có --> D[Chuẩn hóa mã shop]
    D --> E{Shop tồn tại?}
    E -- Không --> F[Trả về không có shop]
    E -- Có --> G[Lấy vị trí và điểm cũ]
    G --> H[Xóa shop khỏi bảng]
    H --> I[Cập nhật các vị trí bị dịch]
    I --> J[Tìm vị trí mới bằng tìm kiếm nhị phân]
    J --> K[Dịch phần tử để tạo chỗ trống]
    K --> L[Chèn shop với điểm mới]
    L --> M[Cập nhật Dictionary]
    M --> N[Trả thông báo cập nhật]
    C --> O([Kết thúc])
    F --> O
    N --> O
```
Phải xóa shop trước khi chèn lại vì nếu không, bảng sẽ có hai bản ghi của cùng một shop. Khi đó số lượng shop tăng sai, thứ hạng sai và có thể làm shop khác mất vị trí.
4. Chạy tay bảy lệnh add
Lệnh	Kết quả	Bảng sau lệnh
"add(""SL101"", 4.6)"	Thành công	SL101: 4.6
"add(""SL102"", 4.9)"	Thành công	SL102: 4.9 → SL101: 4.6
"add("" sl103 "", 4.6)"	Thành công	SL102: 4.9 → SL101: 4.6 → SL103: 4.6
"add(""SL1A4"", 4.0)"	Mã không hợp lệ	Không đổi
"add(""SL104"", 5.3)"	Điểm không hợp lệ	Không đổi
"add(""SL101"", 3.0)"	Shop đã có	Không đổi
"add(""SL105"", 3.8)"	Thành công	SL102: 4.9 → SL101: 4.6 → SL103: 4.6 → SL105: 3.8
Sau đó cập nhật SL105 lên 4.95, bảng mới là:
1. SL105 4.95 sao
2. SL102 4.9 sao
3. SL101 4.6 sao
4. SL103 4.6 sao
5. Bộ dữ liệu kiểm thử
STT	Đầu vào	Kết quả mong đợi
1	"add("" sl103 "", 4.6)"	Thêm thành công với mã chuẩn hóa SL103
2	"add(""SL1A4"", 4.0)"	Mã không hợp lệ: SL1A4
3	"add(""SL1001"", 4.0)"	Mã không hợp lệ: SL1001
4	Thêm SL109, SL101, SL105 đều 4.6	Thứ tự: SL101, SL105, SL109
5	"add(""SL104"", 5.3) và update(""SL101"", -1)"	Cả hai báo điểm không hợp lệ; bảng không đổi
6	Cập nhật shop cuối bảng lên 5.0	Shop lên đúng hạng, không trùng, số shop không đổi
7	Cập nhật shop đầu bảng xuống 0.0	Shop xuống đúng hạng, không trùng, số shop không đổi
8	1.000 shop và 2.000 lần update	Hoàn tất dưới 3 giây và top(5) đúng thứ tự
Kết quả chạy thật: đối chiếu bằng pytest -q với sáu test được cung cấp. Các trường hợp trên cũng có thể chạy bổ sung bằng test riêng.
6. Phân tích độ phức tạp
Gọi n là số shop hiện có và k là số shop cần hiển thị.
Phương thức	Thời gian	Bộ nhớ phụ	Giải thích
add	O(n)	O(1) ngoài dữ liệu lưu	Kiểm tra Dictionary O(1), tìm vị trí O(log n), dịch List O(n)
update	O(n)	O(1) ngoài dữ liệu lưu	Tra vị trí O(1), xóa và chèn bằng dịch List O(n)
top(k)	O(min(k,n))	O(min(k,n))	Tạo List kết quả gồm tối đa k dòng
rank_of	O(1) trung bình	O(1)	Tra vị trí trong Dictionary
Tổng bộ nhớ lưu trữ của hai cấu trúc là O(n).
So sánh với cách sắp xếp lại toàn bộ bảng
Nếu sau mỗi lần cập nhật đều chạy Insertion sort trên toàn bộ bảng:
- Trường hợp tốt nhất: O(n) nếu dữ liệu gần như đã có thứ tự.
- Trường hợp trung bình và xấu nhất: O(n²).
- Cần thực hiện lại nhiều phép so sánh không cần thiết.
Giải pháp đang triển khai:
- Tìm vị trí bằng tìm kiếm nhị phân: O(log n).
- Chỉ dịch các phần tử cần thiết: O(n).
- Tổng thời gian add và update: O(n).
Như vậy, giải pháp giữ bảng luôn có thứ tự, tránh sắp xếp lại toàn bộ bằng thuật toán O(n²), đồng thời tra cứu shop nhanh nhờ Dictionary.