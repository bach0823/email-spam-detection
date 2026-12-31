---
name: gradio-ml-demo
description: >-
  Thiết kế, xây dựng và tinh chỉnh giao diện web ML/AI demo bằng Gradio (ưu tiên Python thuần,
  code tối giản tuyến tính phù hợp sinh viên năng lực trung bình dễ giải thích khi vấn đáp,
  bố cục 2 cột cân đối, trực quan hóa tách dưới và giao diện thân thiện với người dùng mới).
  Sử dụng khi người dùng yêu cầu tạo app.py, dựng demo web cho mô hình hoặc redesign UI Gradio.
---

# Quy chuẩn dựng giao diện ML Demo bằng Gradio

## 0. Phong cách code (đối tượng sinh viên mức trung bình)
1. **Ưu tiên Python thuần và component chuẩn của Gradio**: code tối giản, tuyến tính từ trên xuống, đặt tên biến/hàm rõ nghĩa bằng tiếng Việt hoặc tiếng Anh phổ thông, dễ tự giải thích từng bước khi vấn đáp.
2. **Hạn chế HTML/CSS/JS phức tạp (Canvas, PointerEvents, `EventData`)**: chỉ dùng `gr.HTML` tùy biến có JS khi component chuẩn của Gradio không đáp ứng được hoặc người dùng yêu cầu rõ ràng về mặt giao diện; nếu bắt buộc phải dùng, **tách phần template/JS sang module riêng** kèm chú thích tiếng Việt từng khối để `app.py` vẫn gọn và dễ theo dõi.
3. **Tránh lặp logic trong callback**: gộp định dạng kết quả thành hàm helper ngắn, dùng chung danh sách `outputs` khi nhiều sự kiện cập nhật cùng nhóm component.

## 1. Bố cục & Phân cấp thông tin
1. **Header gọn**: chỉ gồm tiêu đề ứng dụng và 1 dòng mô tả ngắn (có liệt kê rõ các đuôi file hỗ trợ nếu có upload).
2. **Hai cột `1:1` trên desktop (`max-width: 1160px`, xếp dọc khi `<= 900px`)**:
   - **Cột `01 · Đầu vào`**: chọn file / kéo-thả / thu âm (nếu có) -> **một** thẻ hiển thị đối tượng đầu vào thống nhất cho mọi kích thước/độ dài -> nút hành động chính & `Đặt lại` cân đối `1:1` -> khu vực mẫu thử nhanh dạng chip (nhãn dễ hiểu, có trạng thái hover và `.is-selected`).
   - **Cột `02 · Kết quả`**:
     - **Card 1 — Kết quả chính**: thể hiện rõ trạng thái (`idle`, `ready`, `loading`, `success`, `error`), nhãn dự đoán tiếng Việt, mã lớp và độ tin cậy (%).
     - **Card 2 — Xác suất các lớp**: dùng thanh ngang HTML/CSS hiển thị **đầy đủ các lớp** (sắp xếp giảm dần, tô màu nhấn cho lớp cao nhất, màu trung tính cho các lớp còn lại, biểu diễn chính xác cả `0,0%` và `< 0,1%`). Không lặp lại tiêu đề lớn tên lớp dự đoán.
3. **Mục `03 · Biểu đồ trực quan hóa`**: đặt thành `gr.Accordion(..., open=False)` toàn chiều rộng bên dưới 2 cột chính; dùng `show_label=False` trên `gr.Plot` để tránh đè nhãn lên tiêu đề `matplotlib`.
4. **Sạch trạng thái**: khi đổi file, chọn mẫu khác hoặc bấm `Đặt lại`, phải xóa ngay kết quả và biểu đồ cũ.

## 2. Lưu ý kỹ thuật Gradio
- **Truyền file mẫu / file cục bộ vào `gr.Audio`**:
  - Không gửi key `"path"` từ `gr.HTML` `trigger(...)` (Gradio `check_all_files_in_cache` sẽ chặn đường dẫn ngoài cache). Hãy gửi tên/ID, tra cứu trên server rồi bọc qua `processing_utils.save_file_to_cache(path, cache_dir=demo.GRADIO_CACHE)`.
  - Nếu dùng `tkinter.filedialog` để mở tại thư mục mặc định và nhớ thư mục cuối, lưu thư mục cha vào `gr.State` và trả về đường dẫn đã `save_file_to_cache` cho `gr.Audio`.
- **Tránh vòng lặp & trùng output**: dùng `.input` khi đồng bộ ngược `gr.Slider`; không đặt cùng một component 2 lần trong danh sách `outputs` (dùng `gr.update(value=..., visible=...)`).

## 3. Kiểm tra trước khi bàn giao
1. Chạy script Python kiểm tra đủ các trạng thái (`idle`, `ready`, `loading`, `success`, `error`, `reset`) và tính hợp lệ của xác suất.
2. Mở ứng dụng thực tế trên trình duyệt, kiểm tra cả desktop (`1280×900`) và mobile (`390×844`) để đảm bảo hai cột cân đối và không tràn ngang.
