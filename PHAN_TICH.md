# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không nhập | Sơ đồ ghế (A..E, dòng MÀN HÌNH) rồi `Còn trống <a>/<n> ghế` | không |
| 2 | 1 chuỗi: tên ghế (chữ thường được, bỏ khoảng trắng hai đầu) | `Đã đặt ghế <GHẾ>.` | `5B`, `CC5`, `C-1`, rỗng: `Lỗi: Ghế không hợp lệ`; `F1`, `A11`, `A0`: `Lỗi: Ghế ngoài phòng chiếu`; ghế đã đặt: `Lỗi: Ghế <GHẾ> đã có người đặt`; sơ đồ giữ nguyên |
| 3 | 1 chuỗi: tên ghế | `Đã hủy ghế <GHẾ>.` | Cùng hai lỗi về tên ghế như trên; ghế đang trống: `Lỗi: Ghế <GHẾ> chưa được đặt` |
| 4 | 1 chuỗi: số người k | `Gợi ý: <ghế đầu> đến <ghế cuối>` (khối ghế trống liền nhau đầu tiên, hàng A trước, trái sang phải) | Không có khối: `Không còn đủ ghế liền nhau`; k không phải số nguyên từ 1 đến 10: `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| 5 / Menu | 1 chuỗi: lựa chọn | `Chúc quý khách xem phim vui vẻ!` | `abc`, `x`, `7`, Enter trống: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

Các trường hợp biên của chức năng 4: khối đúng bằng cả hàng (10 người, hàng B: `B1 đến B10`), khối nằm cuối hàng (4 người sau khi đặt A6: `A7 đến A10`), không đủ ghế (11 người, hoặc phòng toàn ghế lẻ).

## 2. Luồng chương trình

```
hall = phòng mẫu 5 x 10 (mỗi hàng là một list riêng)
lặp mãi:
    in menu, đọc lựa chọn (bỏ khoảng trắng hai đầu)
    "1": in render(hall) rồi "Còn trống a/n ghế"
    "2": đọc tên ghế; book; ValueError thì in "Lỗi: ..."; không thì in "Đã đặt ghế ..."
    "3": đọc tên ghế; cancel; ValueError thì in "Lỗi: ..."; không thì in "Đã hủy ghế ..."
    "4": đọc số người; không phải số nguyên 1..10 thì in lỗi
         ngược lại find_block: có thì in "Gợi ý: X đến Y", None thì in "Không còn đủ ghế liền nhau"
    "5": in lời chào, thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ..." rồi lặp lại

find_block (mỗi hàng duyệt một lượt):
    với mỗi hàng: run = 0
        với mỗi ghế: nếu trống thì run += 1; nếu run == k thì trả (ghế c-k+1, ghế c)
                     nếu đã đặt thì run = 0
    hết các hàng mà chưa thấy: trả None
```

## 3. Sơ đồ tham chiếu; kiểm chứng bằng `is`

**Cách tạo lỗi `[["."] * 3] * 2`**: list ngoài có 2 ô, nhưng cả hai ô cùng trỏ tới **một** list con `[".", ".", "."]`.

```
hall ──> [ ●, ● ]
          │  │
          └──┴──> [".", ".", "."]      (chỉ có MỘT list hàng)
```

Vì vậy `hall[0][2] = "X"` đổi luôn `hall[1][2]` (đặt A3 thì B3, C3, D3, E3 cùng đổi). Kiểm chứng: `hall[0] is hall[1]` là `True`.

**Cách tạo đúng `[["."] * cols for _ in range(rows)]`**: mỗi lần lặp của list comprehension tạo ra một list hàng mới.

```
hall ──> [ ●, ● ]
          │  │
          │  └──> [".", ".", "."]     (list hàng thứ hai)
          └─────> [".", ".", "."]     (list hàng thứ nhất)
```

Kiểm chứng: `hall[0] is hall[1]` là `False`, và đặt `hall[0][2] = "X"` không làm đổi hàng khác. Phép nhân `["."] * cols` ở bên trong thì an toàn vì phần tử `"."` là chuỗi bất biến, không ai sửa được nó tại chỗ.

## 4. Công thức chỉ số và Big-O

Với tên ghế gồm một chữ cái và một số, ví dụ `C5`:

```
chỉ số hàng = ord("C") - ord("A") = 2
chỉ số ghế  = 5 - 1 = 4
-> hall[2][4]
```

Tên ngược lại: hàng `chr(65 + r)`, ghế `c + 1`.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (`book`), hủy ghế (`cancel`) | O(1) | Đổi tên ghế thành chỉ số bằng vài phép tính, rồi truy cập `hall[r][c]` và gán, không phụ thuộc kích thước phòng |
| Đếm ghế trống (`free_count`) | O(R·C) | Phải xét từng ô của mọi hàng đúng một lần |
| Tìm khối ghế (`find_block`) | O(R·C) | Xấu nhất không có khối nào nên duyệt mọi ô; mỗi hàng chỉ một lượt nên không cần xét lại ô nào (không phải O(R·C·k)) |
| Tạo phòng (`make_hall`) | O(R·C) | Tạo R hàng, mỗi hàng C ô |