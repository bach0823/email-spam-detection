# Hướng dẫn cho Notebook Dữ liệu bảng & `scikit-learn`

Áp dụng khi notebook làm việc với dữ liệu bảng (`pandas`, `numpy`) và mô hình `scikit-learn` (`DecisionTree`, `RandomForest`, `SVC`, `GridSearchCV`, `StratifiedKFold`, v.v.).

## 1. Luồng code phẳng, không tạo hàm phụ thừa
- **Ưu tiên viết tuyến tính hoàn toàn từ trên xuống** ở cấp notebook, không đóng gói thành `def` hay `class` cho các bước chỉ chạy một lần (nạp dữ liệu, lọc mẫu, tạo thuộc tính, chia tập, lập bảng/vẽ biểu đồ) hay vòng lặp `GridSearchCV` qua các biến thể và mô hình.
- Chỉ đặt Mục lục đánh số `1..N` khớp 1-1 với `## 1.`..`## N.` nếu notebook dạng báo cáo dài hoặc người dùng yêu cầu; với notebook gọn đi thẳng theo từng mục như `1..9`, không cần thêm Mục lục.
- Khởi tạo rõ các biến dùng chung ngay trước vòng lặp huấn luyện/đánh giá (`y_train`, `y_test`, `target_names`, `summaries`, `evaluations`, `best_models`).

## 2. Tránh biến trung gian và tệp đầu ra dư thừa
- **Không bọc biến giữa các cell vào `dict` trung gian**: nếu các biến như `detailed`, `grouped`, `labels`, `train_rows`, `test_rows` đã nằm sẵn trong bộ nhớ, các cell sau dùng trực tiếp chúng thay vì gói vào `prepared = {...}` rồi bóc ra lại.
- **Không xuất file trung gian/kết quả dư thừa**: khi các cell huấn luyện và đánh giá phía sau dùng trực tiếp biến trong RAM, **không** xuất hàng loạt tệp CSV trung gian (`X_train.csv`, `mapping_*.csv`, `metadata.json`), CSV report từng mô hình hay tệp `.joblib` ra đĩa nếu không có script ngoài đọc lại hoặc người dùng không yêu cầu.

## 3. Phân biệt tiền xử lý bắt buộc vs kiểm tra chẩn đoán dữ liệu
- **Luôn giữ (Tiền xử lý & Logic thực nghiệm)**:
  - Mọi thao tác lọc, làm sạch và biến đổi làm thay đổi tập dữ liệu, nhãn hoặc đầu vào mô hình (lọc đối tượng nghiên cứu, xử lý giá trị thiếu như `fillna(0)`, tạo đặc trưng mới, gộp nhóm ánh xạ, loại bỏ biến mục tiêu khỏi `X`, tính ngưỡng từ tập train rồi áp cho train/test).
  - Tuyệt đối không cắt bỏ hoặc làm sai lệch các bước này khi tinh gọn.
- **Giữ có điều kiện (Kiểm tra/chẩn đoán dữ liệu)**:
  - Thống kê số dòng bị loại, đối chiếu mã ngoài danh mục từ điển, kiểm tra nhất quán logic (`consistency_checks`), `df.info()`/`describe()`, `raise ValueError` kiểm tra lại sau biến đổi chỉ giữ khi đề tài/báo cáo yêu cầu phần thẩm định dữ liệu.
  - Nếu quy tắc project hoặc người dùng yêu cầu loại bỏ các bước kiểm tra, cắt phần chẩn đoán này nhưng vẫn giữ nguyên nguyên vẹn thao tác tiền xử lý ở trên.

## 4. Phương pháp & Trực quan hóa
- Giữ đúng cấu hình chia tập, CV (`StratifiedKFold`), tìm kiếm siêu tham số (`GridSearchCV`), metric lựa chọn mô hình (`Macro-F1`, v.v.) và các biến thể đặc trưng/mô hình đã thống nhất của project — không tự ý thêm baseline loại trừ (như Majority Classifier) hay biểu đồ/bảng ngoài phạm vi nếu project không dùng.
- Dùng vòng lặp qua danh sách mô hình/biến thể và `axes.flat` khi vẽ nhiều ma trận nhầm lẫn hoặc biểu đồ tầm quan trọng đặc trưng; giữ tiêu đề/nhãn rõ nghĩa.
