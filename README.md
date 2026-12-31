# Phát hiện Thư điện tử rác (Email Spam Detection) bằng Support Vector Machine (SVM)

Bài tập lớn môn Machine Learning sử dụng quy trình:
`Enron-Spam → EDA → Data Cleaning → TF-IDF → LinearSVC → Cross-validation → Test Evaluation → Model Interpretation`.

## Cấu trúc dự án

```text
├── data/
│   ├── raw/                  # Đặt enron_spam_data.csv tại đây (không commit lên Git)
│   └── processed/            # Chứa experiment_summary.json, test_evaluation_summary.json
│                             # (enron_spam_clean.csv sinh lại từ notebook 01, không commit)
├── notebooks/
│   ├── 01_data_exploration.ipynb   # EDA, phân tích Date/thiếu/trùng lặp & làm sạch
│   ├── 02_model_experiments.ipynb  # Chia 80/20, 5-fold CV (N-gram x C, Subject, Group CV)
│   └── 03_model_analysis.ipynb     # Đánh giá Test, phân tích coef_ & phân tích lỗi
├── src/
│   ├── preprocessing.py      # Chuẩn hóa khoảng trắng & quy trình khử trùng lặp chuẩn
│   ├── train.py              # Chia tập, Pipeline TF-IDF + LinearSVC & CV
│   └── evaluate.py           # Tổng hợp CV, đánh giá Test & trích xuất coef_
├── models/
│   └── spam_svm.pkl          # Pipeline cuối cùng đã huấn luyện trên toàn bộ Train
├── app.py                    # Ứng dụng demo Gradio (tùy chọn)
├── requirements.txt
└── AGENTS.md                 # Đặc tả kỹ thuật chính thức của dự án
```

## Môi trường & Cài đặt

- **Phiên bản Python đã kiểm thử:** `Python 3.13.7`

```bash
pip install -r requirements.txt
```

Nếu muốn chạy lại toàn bộ các notebook, cài thêm Jupyter (`notebook` hoặc `jupyterlab`):

```bash
pip install notebook
```

## Hướng dẫn tái lập kết quả (Reproducibility)

1. **Tải dữ liệu gốc:**
   - Truy cập repository nguồn: https://github.com/MWiechmann/enron_spam_data
   - Tải tệp `enron_spam_data.zip`, giải nén lấy tệp `enron_spam_data.csv` và đặt vào đường dẫn:
     `data/raw/enron_spam_data.csv`
   - *(Lưu ý: Các tệp `.zip` và `.csv` trong `data/raw/` và `data/processed/` được loại trừ trong `.gitignore` vì `enron_spam_clean.csv` có dung lượng ~127 MiB vượt giới hạn 100 MB của GitHub và đều có thể tái tạo trực tiếp từ mã nguồn).*

2. **Chạy lần lượt 3 notebook theo đúng thứ tự:**
   - `notebooks/01_data_exploration.ipynb`: Kiểm tra schema 5 cột (`Message ID`, `Subject`, `Message`, `Spam/Ham`, `Date`), dữ liệu thiếu, phân bố năm theo nhãn, các loại trùng lặp, sau đó làm sạch văn bản (chỉ chuẩn hóa khoảng trắng trong `clean_text()` và giữ nguyên các token gốc như `http`, `www`, `!`, `$` — không chuyển URL/email thành token đại diện) và xuất `data/processed/enron_spam_clean.csv`.
   - `notebooks/02_model_experiments.ipynb`: Chia Train/Test 80/20 có phân tầng (`random_state=42`), chạy 5-fold `StratifiedKFold` cho lưới `N-gram × C` (10 cấu hình), Thực nghiệm 3 (`Message only` vs `Subject + Message`) kèm kiểm chứng bổ sung `StratifiedGroupKFold`, huấn luyện mô hình cuối trên toàn bộ Train và lưu `models/spam_svm.pkl`.
   - `notebooks/03_model_analysis.ipynb`: Nạp `models/spam_svm.pkl`, đánh giá một lần trên Test set, trích xuất Top 20 trọng số `coef_` và phân tích 20 mẫu phân loại sai.

3. **Chạy ứng dụng demo (tùy chọn):**
   *(Có thể chạy trực tiếp nhờ `models/spam_svm.pkl` đã có sẵn trong repository mà không cần tải lại CSV).*

```bash
python app.py
```

## Kết quả chính đã ghi nhận

- **Dữ liệu chuẩn:** `30.138` email sau làm sạch từ `33.716` dòng gốc (`15.590` Ham, `14.548` Spam).
- **Cấu hình chọn qua 5-fold CV (`24.110` mẫu Train):** `Subject + Message`, `TfidfVectorizer(ngram_range=(1, 1), min_df=2, max_df=0.95, max_features=50000, sublinear_tf=True, token_pattern=r"(?u)\b\w\w+\b|[!$]")` + `LinearSVC(C=1.0, loss="squared_hinge", max_iter=5000)` (`F1 = 0.9904 ± 0.0019`; ưu tiên `(1, 1)` đơn giản hơn `(1, 2)` vì chênh lệch chỉ `+0.0008`, nhỏ hơn độ lệch chuẩn CV).
- **Đánh giá trên Test (`6.028` mẫu):** `Accuracy = 0.9910`, `Precision = 0.9864`, `Recall = 0.9952`, `F1 = 0.9908`, `ROC-AUC = 0.9991` (`TN=3078, FP=40, FN=14, TP=2896`).
- **Giới hạn phạm vi:** Kết quả cao trên Enron-Spam phản ánh một phần đặc trưng riêng của nguồn dữ liệu lịch sử 1999–2005 (Ham chủ yếu ở giai đoạn 1999–2001 từ nội bộ Enron, Spam tập trung ở 2004–2005; trọng số `coef_` cho thấy mô hình phụ thuộc đáng kể vào từ khóa nội bộ như `enron`, tên nhân viên và token năm). Do đó, khả năng tổng quát hóa sang email hiện đại chưa được chứng minh chỉ từ tập dữ liệu này.

## Nguồn dữ liệu

- **Enron-Spam (đóng gói CSV):** https://github.com/MWiechmann/enron_spam_data (repository đóng gói dùng giấy phép GPL-3.0; dữ liệu email gốc xuất phát từ bộ Enron-Spam của V. Metsis, I. Androutsopoulos, G. Paliouras và kho email Enron công khai). Chỉ sử dụng cho mục đích học tập/nghiên cứu.
