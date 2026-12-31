"""Các hàm tổng hợp kết quả CV, đánh giá trên tập test và giải thích trọng số LinearSVC."""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


from src.train import INPUT_MESSAGE_ONLY, INPUT_SUBJECT_MESSAGE


def summarize_grid_search_results(grid_search):
    """Chuyển kết quả GridSearchCV thành bảng tóm tắt kèm điểm từng fold."""
    cv_results_df = pd.DataFrame(grid_search.cv_results_)
    fold_f1_cols = sorted(
        col for col in cv_results_df.columns
        if col.startswith("split") and col.endswith("_test_f1")
    )
    rows = []
    for _, row in cv_results_df.iterrows():
        fold_f1 = [round(float(row[col]), 4) for col in fold_f1_cols]
        rows.append({
            "ngram_range": str(row["param_tfidf__ngram_range"]),
            "C": float(row["param_svm__C"]),
            "f1_mean": float(row["mean_test_f1"]),
            "f1_std": float(row["std_test_f1"]),
            "precision_mean": float(row["mean_test_precision"]),
            "recall_mean": float(row["mean_test_recall"]),
            "accuracy_mean": float(row["mean_test_accuracy"]),
            "fold_f1_scores": fold_f1,
        })
    summary_df = pd.DataFrame(rows).sort_values("f1_mean", ascending=False).reset_index(drop=True)
    return summary_df


def summarize_input_comparison(cv_results_dict):
    """Tổng hợp kết quả CV cho Thực nghiệm 3 và tính chênh lệch từng fold tương ứng."""
    rows = []
    for input_name, cv_out in cv_results_dict.items():
        rows.append({
            "Cấu hình đầu vào": input_name,
            "f1_mean": float(np.mean(cv_out["test_f1"])),
            "f1_std": float(np.std(cv_out["test_f1"])),
            "precision_mean": float(np.mean(cv_out["test_precision"])),
            "recall_mean": float(np.mean(cv_out["test_recall"])),
            "accuracy_mean": float(np.mean(cv_out["test_accuracy"])),
            "fold_f1_scores": [round(float(x), 4) for x in cv_out["test_f1"]],
        })
    summary_df = pd.DataFrame(rows)

    f1_message_only = cv_results_dict[INPUT_MESSAGE_ONLY]["test_f1"]
    f1_subject_message = cv_results_dict[INPUT_SUBJECT_MESSAGE]["test_f1"]
    fold_diffs = [
        round(float(score_sm - score_msg), 4)
        for score_sm, score_msg in zip(f1_subject_message, f1_message_only)
    ]
    return summary_df, fold_diffs


def evaluate_on_test(pipeline, X_test, y_test):
    """Đánh giá mô hình cuối cùng trên tập test (chỉ chạy đúng một lần)."""
    y_pred = pipeline.predict(X_test)
    decision_scores = pipeline.decision_function(X_test)

    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision_spam": float(precision_score(y_test, y_pred, pos_label=1)),
        "recall_spam": float(recall_score(y_test, y_pred, pos_label=1)),
        "f1_spam": float(f1_score(y_test, y_pred, pos_label=1)),
        "roc_auc": float(roc_auc_score(y_test, decision_scores)),
    }
    cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
    return metrics, cm, y_pred, decision_scores


def extract_top_coefficients(pipeline, top_n=20):
    """
    Trích xuất Top N đặc trưng có trọng số dương cao nhất và âm thấp nhất từ LinearSVC.
    Kiểm tra classes_ để xác nhận chiều dấu (ham=0, spam=1).
    """
    tfidf = pipeline.named_steps["tfidf"]
    svm = pipeline.named_steps["svm"]

    feature_names = tfidf.get_feature_names_out()
    coefs = svm.coef_[0]
    classes = list(svm.classes_)
    intercept = float(svm.intercept_[0])

    coef_df = pd.DataFrame({"feature": feature_names, "weight": coefs})
    top_positive = coef_df.sort_values("weight", ascending=False).head(top_n).reset_index(drop=True)
    top_negative = coef_df.sort_values("weight", ascending=True).head(top_n).reset_index(drop=True)

    return {
        "classes": classes,
        "intercept": intercept,
        "top_positive": top_positive,
        "top_negative": top_negative,
    }
