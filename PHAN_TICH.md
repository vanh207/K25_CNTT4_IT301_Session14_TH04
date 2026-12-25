# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Quét vé | Mã vé dạng chuỗi | `Mời vào, ghế <ghế>.` | Vé trùng; vé lạ hoặc đã hoàn |
| Hoàn vé | Mã vé dạng chuỗi | `Đã hoàn vé, ghế <ghế> được mở bán lại.` | Vé đã quét; vé không thuộc suất |
| Thống kê - đã vào | Chọn `1` | `Đã vào k/n khách` | Lựa chọn phụ sai |
| Thống kê - chưa vào | Chọn `2` | Danh sách `Mã (ghế)` theo thứ tự bán hoặc `không có` | Lựa chọn phụ sai |
| Thoát | Chọn `4` | `Đã vào k/n khách. Đóng cửa phòng chiếu!` | Lựa chọn chính sai được nhắc lại |

## 2. Luồng chương trình

1. Tạo `tickets` theo thứ tự bán và `scanned` rỗng.
2. Quét: chuẩn hóa mã, tra trực tiếp trong dict, sau đó kiểm tra set trước khi thêm vào set.
3. Hoàn: tra vé có trong dict; nếu đã quét thì từ chối, còn lại xóa khỏi dict.
4. Thống kê: dùng len(set), len(dict) và duyệt dict theo thứ tự bán để lấy vé chưa quét.
5. Lỗi đều bắt `ValueError`; menu tiếp tục chạy.

## 3. Sau từng thao tác

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---|---|
| Khởi tạo | `{}` | 8 | 8 vé LT1001-LT1008 |
| Quét LT1001 | `{LT1001}` | 8 | F07 |
| Quét LT1001 lần hai | `{LT1001}` | 8 | Báo đã quét |
| Quét LT2001 | `{LT1001}` | 8 | Báo vé không thuộc suất |
| Quét LT1003 | `{LT1001,LT1003}` | 8 | G01 |
| Hoàn LT1005 | `{LT1001,LT1003}` | 7 | H10 được mở lại |
| Hoàn LT1003 đã quét | `{LT1001,LT1003}` | 7 | Từ chối |

## 4. Dict, set và Big-O

Dict ánh xạ mã vé tới ghế và giữ thứ tự bán; tra vé và xóa vé là O(1) trung bình.

Set lưu các vé đã quét nên kiểm tra trùng và số lượng là O(1) trung bình. List không phù hợp cho hai thao tác quét và hoàn vì kiểm tra thành viên phải duyệt.

`scan`: O(1); `refund`: O(1); `not_arrived`: O(n) vì phải duyệt dict theo thứ tự bán để liệt kê vé còn lại.
