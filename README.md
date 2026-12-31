# Phát hiện Thư điện tử rác (Email Spam Detection) bằng Support Vector Machine (SVM)

Bài tập lớn môn Machine Learning sử dụng quy trình:
`Enron-Spam → EDA → Data Cleaning → TF-IDF → LinearSVC → Cross-validation → Test Evaluation → Model Interpretation`.

## Cấu trúc dự án

```text
├── data/
│   ├── raw/                  # enron_spam_data.zip & enron_spam_data.csv
│   └── processed/            # enron_spam_clean.csv & các file tóm tắt JSON
├── notebooks/
│   ├── 01_data_exploration.ipynb   # EDA, kiểm tra thiếu/trùng lặp & làm sạch
│   ├── 02_model_experiments.ipynb  # Chia 80/20, 5-fold CV (N-gram x C, Subject)
│   └── 03_model_analysis.ipynb     # Đánh giá Test, phân tích coef_ & phân tích lỗi
├── src/
│   ├── preprocessing.py      # Làm sạch văn bản & quy trình khử trùng lặp chuẩn
│   ├── train.py              # Chia tập, Pipeline TF-IDF + LinearSVC & CV
│   └── evaluate.py           # Tổng hợp CV, đánh giá Test & trích xuất coef_
├── models/
│   └── spam_svm.pkl          # Pipeline cuối cùng đã huấn luyện trên toàn bộ Train
├── app.py                    # Ứng dụng demo Gradio (tùy chọn)
├── requirements.txt
└── AGENTS.md                 # Đặc tả kỹ thuật chính thức của dự án
```

## Cài đặt & Chạy

```bash
pip install -r requirements.txt
```

Chạy ứng dụng demo (tùy chọn):

```bash
python app.py
```

## Kết quả chính đã ghi nhận

- **Dữ liệu chuẩn:** `30.138` email sau làm sạch từ `33.716` dòng gốc (`15.590` Ham, `14.548` Spam).
- **Cấu hình chọn qua 5-fold CV (`24.110` mẫu Train):** `Subject + Message`, `TfidfVectorizer(ngram_range=(1, 1), min_df=2, max_df=0.95, max_features=50000, sublinear_tf=True)` + `LinearSVC(C=1.0, loss="squared_hinge", max_iter=5000)` (`F1 = 0.9904 ± 0.0019` — ưu tiên mô hình đơn giản hơn `(1, 2)` vì chênh lệch chỉ `+0.0008`, nhỏ hơn độ lệch chuẩn CV).
- **Đánh giá trên Test (`6.028` mẫu):** `Accuracy = 0.9910`, `Precision = 0.9864`, `Recall = 0.9952`, `F1 = 0.9908`, `ROC-AUC = 0.9991` (`TN=3078, FP=40, FN=14, TP=2896`).

## Nguồn dữ liệu

- **Enron-Spam (đóng gói CSV):** https://github.com/MWiechmann/enron_spam_data (repository mã nguồn đóng gói dùng giấy phép GPL-3.0; dữ liệu email gốc xuất phát từ bộ Enron-Spam của V. Metsis, I. Androutsopoulos, G. Paliouras và kho email Enron công khai). Chỉ sử dụng cho mục đích học tập/nghiên cứu.
