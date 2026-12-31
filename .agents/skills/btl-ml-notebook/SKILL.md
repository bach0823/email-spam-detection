---
name: btl-ml-notebook
description: >-
  Use this skill when creating, analyzing, refactoring, or simplifying Jupyter notebooks (.ipynb)
  to a minimal, intuitive, beginner-friendly level for university Machine Learning, Data Mining,
  or Deep Learning term projects (Bài tập lớn) in scikit-learn or PyTorch, written in Vietnamese.
---

# Hướng dẫn xây dựng & tinh gọn Notebook BTL (ML / Data Mining / DL)

Quy trình chuẩn hóa notebook Bài tập lớn cho **sinh viên mức trung bình**: code **tối giản, tuyến tính, trực quan, tự giải thích được khi vấn đáp**, đồng thời giữ trọn **phương pháp thực nghiệm và tính trung thực khoa học**.

## 0. Thứ tự ưu tiên áp dụng

Khi có xung đột giữa các nguồn hướng dẫn, tuân thủ thứ tự ưu tiên từ cao xuống thấp:
1. **Yêu cầu cụ thể trong prompt hiện tại** của người dùng.
2. **Quy tắc riêng và phương pháp nghiên cứu đã thống nhất của project** (bộ đặc trưng, cách chia tập, thuật toán/CV, metric chọn mô hình, thành phần được phép hoặc loại trừ). Không để quy tắc chung của skill tự ý thêm bớt hoặc làm lệch logic thực nghiệm của project.
3. **Quy tắc chung trong skill này** và tệp tham chiếu chuyên biệt tương ứng.
4. **Thông lệ lập trình và ML/DL thông thường** (không áp dụng nếu làm tăng độ phức tạp hoặc trái với 3 mức trên).

## 1. Quy tắc ranh giới hành động (Phân tích vs Chỉnh sửa)

1. **Khi người dùng yêu cầu *"chỉ phân tích"*, *"chưa làm vội"*, *"trước khi quyết định"*, *"đề xuất sửa..."*, hoặc *"tự quyết phương án"* (chưa ra lệnh thực thi)**:
   - Tuyệt đối không sửa hoặc tạo file `.ipynb` trong lượt đề xuất/chốt phương án; chỉ tiến hành sửa sau khi người dùng xác nhận rõ phương án cuối cùng.
   - Đọc toàn bộ notebook hiện tại, tách rõ: (a) **xương sống phương pháp & thực nghiệm cần giữ**, (b) **phần kỹ thuật dư thừa/nặng tải có thể thu gọn vừa mức**, và (c) **đánh đổi cụ thể** (thời gian chạy, RAM/VRAM, khả năng tự giải thích khi bảo vệ, tác động tới báo cáo).
2. **Chống cắt quá tay & giữ đối xứng khi tinh gọn**:
   - Mục tiêu là **sinh viên đọc hiểu và tự giải thích được**, không phải ép giảm số cell cực đoan hay xóa sạch các nhánh thực nghiệm đối chứng (augmentation, ablation).
   - Giữ đối xứng giao thức giữa baseline và mô hình chính (nếu bật tuning trên validation cho mô hình chính thì baseline cũng tuning trên validation, hoặc cùng dùng tham số cố định nếu bỏ tuning).
   - Giữ nguyên **xương sống phương pháp và thực nghiệm đã thống nhất của project** cùng giải thích Markdown phục vụ vấn đáp; giữ nguyên các mốc `[ĐIỀN SAU KHI CHẠY: ...]`, tuyệt đối không tự bịa số liệu.

## 2. Điều hướng tài liệu chuyên biệt (Đọc đúng ngữ cảnh)

Ngoài các quy tắc phổ quát dưới đây, chỉ đọc thêm tệp tham chiếu phù hợp với bài toán đang xử lý (nếu notebook kết hợp cả hai, đọc cả hai):
- **Khi notebook xử lý dữ liệu bảng với `scikit-learn`** (`GridSearchCV`, `StratifiedKFold`, cây quyết định, hồi quy/phân lớp bảng): đọc [tabular-sklearn.md](./references/tabular-sklearn.md).
- **Khi notebook dùng `PyTorch` / Deep Learning / Audio hoặc Image** (`Dataset`, vòng lặp epoch, augmentation, cache `.pt`, ablation, learning curve): đọc [pytorch-dl.md](./references/pytorch-dl.md).
- **Khi người dùng yêu cầu tạo script phụ trợ ngoài notebook hoặc demo UI** (tải/chuẩn bị dataset `.py`, suy luận độc lập `predict.py`, hoặc demo `Gradio`): đọc [scripts-demo.md](./references/scripts-demo.md).

## 3. Quy ước chung cho mọi Notebook BTL

1. **Tiếng Việt thống nhất**: Tiêu đề, Markdown, docstring, comment `#` và `print(...)` viết bằng tiếng Việt tự nhiên; giữ thuật ngữ kỹ thuật phổ biến (`Early stopping`, `Ablation study`, `Confusion matrix`, `Macro-F1`, tên lớp/hàm thư viện).
2. **Đầu notebook rõ ràng**: Nêu ngắn gọn mục tiêu bài toán, các mô hình/biến thể cần so sánh, và **điều kiện trước khi chạy** (thư viện dạng comment `# pip install ...`, đường dẫn dữ liệu). Không viết code tự cài gói hay nhánh Colab trừ khi được yêu cầu.
3. **Cấu hình phẳng ở đầu notebook**: Dùng hằng số viết HOA (`DATA_DIR`, `OUTPUT_DIR`, `RANDOM_STATE`/`SEED`, `TEST_SIZE`, `CV_FOLDS`, `BATCH_SIZE`, `LEARNING_RATE`), khởi tạo seed ngay đầu notebook; tránh lồng vào nested `CONFIG` dict khi hằng số phẳng dễ đọc hơn. Viết dict cấu hình tường minh, tránh `dict.fromkeys(...)` hoặc `{**NO_AUG, ...}`.
4. **Tổ chức cell tuyến tính & tránh biến trung gian dư thừa**:
   - Mỗi cell làm một bước rõ ràng từ trên xuống; tách riêng đọc/chuẩn bị bảng dữ liệu với vẽ biểu đồ EDA, huấn luyện với đánh giá/lập bảng tổng hợp và từng nhóm biểu đồ.
   - Đặt tên biến đầy đủ theo ngữ cảnh (`initial_rows`, `education_summary`, `waveform`, `train_loader`, `best_model`, `confused_pairs`); tránh viết tắt 1–3 ký tự (`dc`, `tl/vl/tel`, `m`, `p`, `h`, `b`, `d`, `kw`, `r/t/c`).
   - Không tạo biến hoặc `dict` trung gian dư thừa để gói biến sẵn có trong bộ nhớ hay gán thêm alias khi biến gốc đã ngắn gọn.
5. **Cú pháp phẳng & định dạng cân bằng**:
   - Không ghép nhiều câu lệnh xử lý bằng `;` (trừ cặp `ax.set(...)` ngắn gọn).
   - Xuống dòng từng mục với `dict`, `DataFrame` nhiều cột hoặc chuỗi `.groupby().agg()`; các lời gọi hàm có tham số ngắn gọn (như `melspectrogram`, `specshow`, `heatmap`, `train_new_model`) gộp 2–4 tham số trên một dòng để gọn theo chiều dọc, tránh tách mỗi tham số thành 1 dòng riêng.
   - Tránh list comprehension nhiều vòng `for` lồng `if` hoặc mẹo `zip(dict, tuple)` — ưu tiên vòng `for` tường minh.
   - Không copy-paste khối train/eval cho từng mô hình hay biến thể: dùng vòng lặp `for` và `axes.flat`.
   - Chỉ viết docstring cho hàm/lớp (nếu có) mang logic nhiều bước hoặc quy ước đầu vào/ra cần giải thích; đồng thời thêm **comment `#` ngắn giải thích *"vì sao"* ngay tại các dòng dễ gây thắc mắc khi vấn đáp** (ví dụ: lý do không shuffle `test_loader`, lý do đặt `p=1.0` khi minh họa, nhắc quy ước chọn checkpoint hay cách chạy thử nhanh trên mẫu nhỏ).
   - Khi lọc danh sách để hiển thị/vẽ biểu đồ (như các mẫu dự đoán sai), luôn có nhánh `print(...)` thông báo rõ nếu danh sách rỗng thay vì bỏ qua im lặng.
6. **Chống boilerplate kỹ thuật phần mềm**: Cắt bỏ hash MD5 chữ ký cache (`hashlib`/`json`), kiểm tra tồn tại lặp lại trước hàm thư viện đã tự báo lỗi (`pd.read_csv`, `librosa.load`, `torch.load`), và demo UI/Gradio khi không yêu cầu.

## 4. Nguyên tắc phương pháp luận

1. **Chống rò rỉ dữ liệu (Data Leakage)**: Chia tập (`train_test_split` hoặc chia theo fold/group sẵn có khi mẫu chung nguồn) **trước** khi tính mọi thống kê, ngưỡng phân lớp hay phép biến đổi (`q1, q2`, `StandardScaler`, v.v.).
2. **Tách bạch CV/Validation vs Test**: Tuning siêu tham số, chọn mô hình và checkpoint chỉ dựa trên **CV hoặc Validation**; **Test** chỉ dùng để báo cáo kết quả cuối cùng.
3. **Diễn giải trung thực**: Kết luận phải khớp đúng code (ví dụ: `best_val_acc` là accuracy tại checkpoint có `val_loss` thấp nhất; *feature importance* là độ giảm độ hỗn tạp chứ không phải nhân quả).

## 5. Kiểm tra trước khi bàn giao

1. Kiểm tra cú pháp AST cho toàn bộ code cell (`ast.parse`) bằng **script ngoài** — **không thêm các cell kiểm tra/`assert`/tự test vào trong file `.ipynb` bàn giao**.
2. Kiểm tra luồng phụ thuộc và biến thừa bằng script: mọi biến/hàm đều được định nghĩa trước khi dùng, **không để biến cấu hình hoặc biến unpack dư thừa không được đọc lại** (dùng `_` nếu bỏ qua giá trị trả về), không sót tên biến cũ, và mọi chỉnh sửa code đều đồng bộ lại Markdown liên quan.
3. Chạy thử toàn bộ hoặc pipeline cốt lõi (dùng dữ liệu mẫu nhỏ/giả lập nếu chưa có dữ liệu gốc) để xác nhận không lỗi chiều dữ liệu, tên biến hay kiểu dữ liệu, sau đó giữ notebook sạch không chứa cell test tạm.
