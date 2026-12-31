"""Các hàm xây dựng Pipeline, chia dữ liệu và chạy thực nghiệm CV cho Linear SVM."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import (
    GridSearchCV,
    StratifiedGroupKFold,
    StratifiedKFold,
    cross_validate,
    train_test_split,
)
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

RANDOM_STATE = 42


def split_train_test_indices(df, label_col="label"):
    """
    Chia chỉ số dòng theo tỷ lệ 80/20 có phân tầng.
    Trả về (train_idx, test_idx) để dùng chung một bộ chia cho cả Message và Subject + Message.
    """
    return train_test_split(
        df.index,
        test_size=0.2,
        stratify=df[label_col],
        random_state=RANDOM_STATE,
    )


def create_svm_pipeline(ngram_range=(1, 2), C=1.0, max_iter=5000):
    """Tạo Pipeline gồm TfidfVectorizer và LinearSVC để chống rò rỉ dữ liệu."""
    vectorizer = TfidfVectorizer(
        ngram_range=ngram_range,
        min_df=2,              # Bỏ từ xuất hiện dưới 2 email để giảm nhiễu
        max_df=0.95,           # Bỏ từ xuất hiện ở >95% email (ít giá trị phân biệt)
        max_features=50000,    # Giới hạn 50.000 đặc trưng để kiểm soát bộ nhớ
        sublinear_tf=True,     # Dùng 1 + log(tf) để giảm ảnh hưởng từ lặp nhiều lần
        # Giữ từ >=2 ký tự (?u: chuẩn Unicode) cùng hai ký tự tín hiệu Spam là '!' và '$'
        token_pattern=r"(?u)\b\w\w+\b|[!$]",
    )
    classifier = LinearSVC(
        C=C,
        loss="squared_hinge",  # Hàm mất mát mặc định của LinearSVC (bình phương hinge loss)
        max_iter=max_iter,     # Tăng lên 5000 để tránh cảnh báo chưa hội tụ khi C=10 hoặc 100
        random_state=RANDOM_STATE,
    )
    return Pipeline([
        ("tfidf", vectorizer),
        ("svm", classifier),
    ])


def run_ngram_c_grid_search(X_train, y_train):
    """
    Chạy lưới 10 cấu hình (2 N-gram x 5 giá trị C) bằng 5-fold StratifiedKFold trên tập train.
    Dùng chung kết quả CV cho Thực nghiệm 1 (N-gram), Thực nghiệm 2 (C) và lưới kết hợp.
    """
    cv_splitter = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    # Cú pháp <tên_bước>__<tham_số> để trỏ tới tham số của 'tfidf' và 'svm' trong Pipeline
    param_grid = {
        "tfidf__ngram_range": [(1, 1), (1, 2)],
        "svm__C": [0.01, 0.1, 1.0, 10.0, 100.0],
    }
    grid_search = GridSearchCV(
        estimator=create_svm_pipeline(),
        param_grid=param_grid,
        scoring=["f1", "precision", "recall", "accuracy"],
        refit="f1",  # Chọn mô hình tốt nhất theo F1 lớp Spam khi chấm nhiều chỉ số cùng lúc
        cv=cv_splitter,
        n_jobs=-1,
    )
    grid_search.fit(X_train, y_train)
    return grid_search


def run_cv(X, y, ngram_range, C, groups=None):
    """
    Chạy 5-fold CV cho một cấu hình đầu vào.
    Nếu truyền groups, dùng StratifiedGroupKFold để giữ các mẫu cùng nhóm trong cùng một fold.
    Trả về dict kết quả của cross_validate gồm test_f1, test_precision, test_recall, test_accuracy.
    """
    if groups is not None:
        cv_splitter = StratifiedGroupKFold(
            n_splits=5, shuffle=True, random_state=RANDOM_STATE
        )
    else:
        cv_splitter = StratifiedKFold(
            n_splits=5, shuffle=True, random_state=RANDOM_STATE
        )

    pipeline = create_svm_pipeline(ngram_range=ngram_range, C=C)
    return cross_validate(
        pipeline,
        X,
        y,
        cv=cv_splitter,
        groups=groups,
        scoring=["f1", "precision", "recall", "accuracy"],
        n_jobs=-1,
    )
