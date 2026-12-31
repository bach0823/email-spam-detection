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
TEST_SIZE = 0.2
CV_FOLDS = 5

INPUT_MESSAGE_ONLY = "Message only"
INPUT_SUBJECT_MESSAGE = "Subject + Message"

# Token pattern giữ lại dấu '!' và '$' làm token riêng bên cạnh từ thông thường
TOKEN_PATTERN = r"(?u)\b\w\w+\b|[!$]"


def split_train_test_indices(df, label_col="label", test_size=TEST_SIZE, random_state=RANDOM_STATE):
    """Chia chỉ số train/test theo tỷ lệ 80/20 có phân tầng để dùng chung cho mọi thực nghiệm."""
    train_idx, test_idx = train_test_split(
        df.index,
        test_size=test_size,
        stratify=df[label_col],
        random_state=random_state,
    )
    return train_idx, test_idx


def create_svm_pipeline(ngram_range=(1, 2), C=1.0, max_features=50000, max_iter=5000):
    """Tạo Pipeline gồm TfidfVectorizer và LinearSVC để chống rò rỉ dữ liệu."""
    vectorizer = TfidfVectorizer(
        ngram_range=ngram_range,
        min_df=2,
        max_df=0.95,
        max_features=max_features,
        sublinear_tf=True,
        token_pattern=TOKEN_PATTERN,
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


def get_cv_splitter(n_splits=CV_FOLDS, random_state=RANDOM_STATE):
    """Trả về bộ chia StratifiedKFold cố định để so sánh công bằng giữa các cấu hình."""
    return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)


def run_ngram_c_grid_search(X_train, y_train, cv=None, max_iter=5000):
    """
    Chạy lưới 10 cấu hình (2 N-gram x 5 giá trị C) bằng GridSearchCV trên tập train.
    Dùng chung kết quả CV để rút trích Thực nghiệm 1 (N-gram), Thực nghiệm 2 (C) và lưới kết hợp.
    """
    if cv is None:
        cv = get_cv_splitter()

    base_pipeline = create_svm_pipeline(max_iter=max_iter)
    param_grid = {
        "tfidf__ngram_range": [(1, 1), (1, 2)],
        "svm__C": [0.01, 0.1, 1.0, 10.0, 100.0],
    }
    scoring = {
        "f1": "f1",
        "precision": "precision",
        "recall": "recall",
        "accuracy": "accuracy",
    }

    grid_search = GridSearchCV(
        estimator=base_pipeline,
        param_grid=param_grid,
        scoring=scoring,
        refit="f1",
        cv=cv,
        n_jobs=-1,
        return_train_score=False,
    )
    grid_search.fit(X_train, y_train)
    return grid_search


def run_input_comparison_cv(
    X_msg, X_subj_msg, y_train, ngram_range, C, cv=None, groups=None, max_iter=5000
):
    """
    Thực nghiệm 3: So sánh Message-only và Subject + Message trên cùng cấu hình và cùng fold CV.
    Nếu truyền groups, sử dụng cùng group splits (StratifiedGroupKFold).
    """
    if cv is None:
        cv = get_cv_splitter()

    scoring = ["f1", "precision", "recall", "accuracy"]
    results = {}

    for input_name, X_data in [
        (INPUT_MESSAGE_ONLY, X_msg),
        (INPUT_SUBJECT_MESSAGE, X_subj_msg),
    ]:
        pipe = create_svm_pipeline(ngram_range=ngram_range, C=C, max_iter=max_iter)
        cv_out = cross_validate(
            pipe, X_data, y_train, cv=cv, groups=groups, scoring=scoring, n_jobs=-1
        )
        results[input_name] = cv_out

    return results


def get_group_cv_splitter(n_splits=CV_FOLDS, random_state=RANDOM_STATE):
    """Trả về bộ chia StratifiedGroupKFold dùng cho kiểm chứng trùng lặp Message."""
    return StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
