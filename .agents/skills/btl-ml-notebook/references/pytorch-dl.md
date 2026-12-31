# Hướng dẫn cho Notebook `PyTorch` / Deep Learning (Audio, Image)

Áp dụng khi notebook huấn luyện mạng nơ-ron bằng `PyTorch` (như CNN trên Log-Mel spectrogram hoặc ảnh), có `Dataset`/`DataLoader`, cache đặc trưng, augmentation hoặc ablation study.

## 1. Cấu trúc báo cáo & Cấu hình đầu notebook
- Với notebook dạng báo cáo hoàn chỉnh, đặt Mục lục đánh số `1..N` khớp 1-1 với tiêu đề `## 1.`..`## N.`, và giữ nguyên phần giải thích lý do thiết kế phục vụ vấn đáp cùng các mốc `[ĐIỀN SAU KHI CHẠY: ...]`.
- Giải thích ngắn gọn ngay trong Markdown các quyết định dễ bị hỏi khi vấn đáp: lý do ép kiểu `float16` → `float32` (tiết kiệm đĩa khi lưu, khớp trọng số FP32 khi nạp), vai trò `__len__`/`__getitem__` của `Dataset` với `DataLoader`, lý do tách `train_one_epoch` / `evaluate_model`, và lý do chọn checkpoint/early stopping bằng `val_loss` liên tục thay cho `val_accuracy` rời rạc.
- Khởi tạo `DEVICE` ngay ở cell Cấu hình đầu notebook.
- Đưa cả các tham số biến đổi dữ liệu/augmentation ảnh hưởng tới file cache (như `STRETCH_RATE_RANGE`, `PITCH_STEPS_RANGE`, `TIME_SHIFT_MAX_RATIO`) lên cell Cấu hình đầu notebook thay vì đặt làm giá trị mặc định rời rạc trong hàm; ghi chú rõ đổi tham số nào thì phải xóa thư mục cache.

## 2. Tổ chức cell & Đóng gói hàm/lớp
- **Tách cell định nghĩa khỏi cell gọi chạy và tránh cell định nghĩa quá dài**: không gộp định nghĩa hàm/lớp (`Dataset`, `ConvBlock`, `CNN`, `extract_mfcc_features`) với lời gọi chạy thử/đếm tham số/vẽ biểu đồ trong cùng một cell; tách các hàm vòng lặp từng epoch (`train_one_epoch`, `evaluate_model`) thành một cell riêng và hàm điều phối huấn luyện (`fit_model`, `train_new_model`) thành một cell riêng. Tách riêng bước huấn luyện chính vs đánh giá test, vòng lặp ablation vs bảng kết quả vs learning curve, `classification_report` vs `confusion_matrix` vs bảng tổng hợp, thống kê lỗi vs vẽ mẫu sai.
- **Đóng gói đúng chỗ**: đóng gói logic lặp lại nhiều pha (`Dataset`, `train_one_epoch`, `evaluate_model`, `fit_model`, `train_new_model` gồm `set_seed + Model().to(DEVICE) + fit_model`, `build_feature_cache`). Dùng tiện ích chuẩn của thư viện (`librosa.util.fix_length`) thay vì tự viết lại hàm 3–4 dòng; dùng chung một helper nếu cùng phép biến đổi xuất hiện ở cả minh họa lẫn `Dataset` (như `spec_augment`).
- **Truyền tham số đúng mức**: chỉ truyền đối tượng dữ liệu và huấn luyện (`metadata`, `train_loader`, `val_loader`, `model`, `criterion`, `lr`, `weight_decay`, `checkpoint_name`, `verbose`) qua tham số hàm; **các hằng số cấu hình tĩnh viết HOA ở đầu notebook** (`SAMPLE_RATE`, `TARGET_SAMPLES`, `N_MELS`, `N_FFT`, `HOP_LENGTH`, `DATA_DIR`, `CACHE_DIR`, `CHECKPOINT_DIR`, `DEVICE`, `SEED`, `DROPOUT_*`, `STRETCH_RATE_RANGE`, v.v.) **đọc trực tiếp trong thân hàm**, không lặp lại hàng loạt hằng số vào chữ ký tham số mặc định của hàm. **Không gán biến sinh ra ở cell giữa bài** (như `CLASS_NAMES`, `metadata`, `criterion`) làm giá trị mặc định trong `def` — truyền bắt buộc khi gọi hoặc dùng `=None` để tránh lỗi `NameError` nếu chạy lẻ cell. Khởi tạo `criterion` rõ ràng ngay trước khối huấn luyện; giữ `checkpoint_name` và `verbose`.
- Trong Ablation study, chỉ tạo lại `train_loader` theo cờ augmentation, tái sử dụng `val_loader` và `test_loader` đã khởi tạo.

## 3. Vòng lặp huấn luyện, Cache `.pt` & Xử lý lỗi fail-fast
- Tách `train_one_epoch` và `evaluate_model` thành 2 hàm riêng biệt thay vì gộp chung bằng `optimizer=None` và `set_grad_enabled`.
- **Mixed precision (AMP)**: nếu mô hình nhẹ đủ VRAM ở FP32 và **chưa chốt kết quả chạy chính thức**, ưu tiên **FP32** thuần (bỏ `autocast`/`GradScaler`) cho dễ đọc; nếu **đã có kết quả chính thức**, giữ nguyên AMP để tránh sai khác số học.
- **Không thêm tối ưu hóa phần cứng nhỏ lẻ** (`non_blocking=True`, `set_to_none=True`, `del` + `torch.cuda.empty_cache()`, cấu hình `num_workers` theo OS) khi mô hình nhẹ và chưa gặp lỗi thiếu VRAM/nghẽn I/O.
- **Cache đặc trưng & Fail-fast**:
  - Chỉ cache đặc trưng tốn CPU ra đĩa (`.pt` dạng `float16`), không tự tạo thêm cache trung gian ngoài thiết kế (như lưu `.npz` cho baseline chạy nhanh) và không nạp toàn bộ feature tensor nặng vào RAM bằng `torch.cat` nếu đọc từng `.pt` nhẹ RAM hơn.
  - Không bọc `try...except` để gom log và bỏ qua file lỗi trong tiền xử lý/cache/trích xuất đặc trưng — áp dụng **fail-fast** để dừng ngay khi đường dẫn sai hoặc file hỏng, tránh huấn luyện trên dữ liệu thiếu ngầm (chỉ dùng `try...except` nếu dữ liệu thật có file lỗi và người dùng yêu cầu bỏ qua).
  - Không lọc `if os.path.exists(cache_file):` trong `Dataset.__init__` (tránh hụt mẫu âm thầm) — để `torch.load` báo lỗi ngay nếu thiếu tệp cache.

## 4. Đồ thị, Baseline đối chiếu & Kiểm tra
- Tránh vẽ biểu đồ trùng lặp thông tin đã rõ ở bảng 3–4 dòng (ví dụ không cần thêm biểu đồ cột cho bảng ablation 4 dòng nếu đề bài không yêu cầu); ưu tiên `1` `confusion_matrix` chuẩn hóa theo hàng và lưới learning curve `1 x 2` (chỉ tách `2 x 2` khi người dùng yêu cầu tách riêng đồ thị Loss và Accuracy).
- Augmentation chỉ áp dụng trên tập Train; Validation và Test luôn giữ dữ liệu gốc. Tránh phép biến đổi tạo gián đoạn biên giả tạo (như `np.roll` nối đầu-cuối trên tín hiệu không tuần hoàn) hoặc trùng lặp với bất biến sẵn có của kiến trúc (như dịch thời gian nhỏ khi mô hình dùng `AdaptiveAvgPool2d`).
- **Tuning gọn, đúng nguyên tắc**: khi bị giới hạn VRAM/thời gian, ưu tiên quét 1 biến chính với lưới đối xứng (ví dụ 3 mức `lr` cùng `weight_decay` mặc định cố định) và giữ đủ số epoch cần thiết thay vì dùng lưới lệch (kiểu 3+1) hay cắt quá ít epoch khiến `lr` nhỏ chưa kịp hội tụ.
- Khi bài toán có đối chiếu các mô hình khác điều kiện dữ liệu hoặc tiêu chí tuning (ví dụ `SVC`/`RandomForest` chọn tham số trên validation theo `accuracy` còn mạng nơ-ron chọn theo `val_loss` của `CrossEntropyLoss`), ghi chú rõ sự khác biệt và lý do theo hàm mục tiêu/API tại phần giới thiệu baseline, bảng tổng hợp và mục **Hạn chế** (nếu có).
- Khi kiểm tra trước bàn giao (từ script ngoài): kiểm tra thêm Mục lục `1..N` khớp 1-1 với `## 1.`..`## N.` (nếu notebook có Mục lục) và xác nhận không có cell gộp định nghĩa hàm/lớp với chạy thử/vẽ biểu đồ.
