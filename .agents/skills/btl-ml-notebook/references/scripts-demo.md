# Hướng dẫn Script phụ trợ & Demo UI (Chỉ tạo khi được yêu cầu)

Chỉ áp dụng khi người dùng yêu cầu tách script tải/chuẩn bị dữ liệu, script chạy dự đoán độc lập ngoài notebook, hoặc demo giao diện (`Gradio`). Không tự tạo thêm khi không được yêu cầu.

## 1. Script tải / chuẩn bị dataset (`download_dataset.py` / `prepare_data.py`)
- **Tối giản theo mức sinh viên tự viết, tuyến tính từ trên xuống**: không dùng `argparse`, không `hashlib` kiểm tra MD5, không tự cài đặt HTTP `Range`/`.part` resume, không tách nhiều hàm `def` lồng nhau hay tạo nhiều lớp fallback biến môi trường (`LOCALAPPDATA`) nếu không bắt buộc.
- Dùng trực tiếp thư viện chuẩn hoặc nguồn sẵn có (`urllib.request.urlretrieve`, `tarfile.extractall(".")`, `shutil.move`, hoặc thư viện dataset như `folktables`/`soundata`), sắp xếp đường dẫn đầu ra (như `./data/...`) khớp **chính xác 1-1** với cấu hình đường dẫn mà notebook đọc.
- Nêu ngắn gọn đánh đổi cho người dùng nếu có (ví dụ: file nén lớn nằm tạm ở thư mục hiện tại trước khi xóa, hoặc cần xóa thư mục đích nếu lần chạy trước bị ngắt giữa chừng).

## 2. Script dự đoán độc lập (`predict.py`)
- Viết tách biệt hoàn toàn khỏi biến trong RAM của notebook: nạp trực tiếp trọng số/mô hình đã lưu từ notebook (`checkpoints/*.pt` hoặc `.joblib` kèm file ánh xạ nhãn/tên lớp nếu có — khi người dùng yêu cầu `predict.py`, giữ phần lưu trọng số ở notebook).
- Tái sử dụng **đúng** cấu hình và bước tiền xử lý như lúc huấn luyện (cùng thứ tự cột với dữ liệu bảng; cùng `sample_rate`, độ dài, Log-Mel và Z-score với âm thanh; chạy `model.eval()` và `torch.no_grad()` với PyTorch).
- Kiểm tra file mô hình/đầu vào tồn tại rõ ràng (`FileNotFoundError`), nhận đầu vào đơn giản (nhập tay hoặc đường dẫn file) và in nhãn dự đoán (kèm top xác suất nếu là phân lớp nhiều lớp) bằng tiếng Việt.

## 3. Demo `Gradio` (tùy chọn)
- Chỉ thêm cell hoặc script `Gradio` khi được yêu cầu; giữ cell cấu hình/tạo giao diện tách gọn, không tự chạy `pip install` trong code trừ khi người dùng yêu cầu môi trường Colab.
- Hàm suy luận bọc quanh logic tiền xử lý + `softmax` trả về `dict` `{tên_lớp: float(xác_suất)}` cho `gr.Interface(..., outputs=gr.Label(num_top_classes=3))`; để `# demo.launch(...)` comment sẵn hoặc bật theo yêu cầu.
