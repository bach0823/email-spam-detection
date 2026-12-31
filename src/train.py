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
    """Chia chỉ số train/test theo tỷ lệ 80/20 có phân tầng để dùng chung cho mọi thực nghiệm."""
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
        min_df=2,
        max_df=0.95,
        max_features=50000,
        sublinear_tf=True,
        # Giữ lại '!' và '$' làm token riêng bên cạnh từ thông thường
        token_pattern=r"(?u)\b\w\w+\b|[!$]",
    )
    classifier = LinearSVC(
        C=C,
        loss="squared_hinge",
        max_iter=max_iter,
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
    param_grid = {
        "tfidf__ngram_range": [(1, 1), (1, 2)],
        "svm__C": [0.01, 0.1, 1.0, 10.0, 100.0],
    }
    grid_search = GridSearchCV(
        estimator=create_svm_pipeline(),
        param_grid=param_grid,
        scoring=["f1", "precision", "recall", "accuracy"],
        refit="f1",
        cv=cv_splitter,
        n_jobs=-1,
    )
    grid_search.fit(X_train, y_train)
    return grid_search


def run_cv(X, y, ngram_range, C, groups=None):
    """
    Chạy 5-fold CV cho một cấu hình đầu vào; tự chọn StratifiedGroupKFold khi truyền groups.
    """
    if groups is not None:
        cv_splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    else:
        cv_splitter = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)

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
