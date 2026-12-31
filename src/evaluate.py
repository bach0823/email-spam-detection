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


def summarize_grid_search_results(grid_search):
    """Chuyển kết quả GridSearchCV thành bảng tóm tắt kèm điểm từng fold."""
    cv_results = grid_search.cv_results_
    n_splits = grid_search.n_splits_
    rows = []

    for idx in range(len(cv_results["params"])):
        fold_f1 = []
        for fold_idx in range(n_splits):
            fold_score = float(cv_results[f"split{fold_idx}_test_f1"][idx])
            fold_f1.append(round(fold_score, 4))

        rows.append({
            "ngram_range": str(cv_results["param_tfidf__ngram_range"][idx]),
            "C": float(cv_results["param_svm__C"][idx]),
            "f1_mean": float(cv_results["mean_test_f1"][idx]),
            "f1_std": float(cv_results["std_test_f1"][idx]),
            "precision_mean": float(cv_results["mean_test_precision"][idx]),
            "recall_mean": float(cv_results["mean_test_recall"][idx]),
            "accuracy_mean": float(cv_results["mean_test_accuracy"][idx]),
            "fold_f1_scores": fold_f1,
        })

    summary_df = pd.DataFrame(rows)
    return summary_df.sort_values("f1_mean", ascending=False).reset_index(drop=True)


def summarize_input_comparison(cv_message_only, cv_subject_message):
    """Tổng hợp kết quả CV cho Thực nghiệm 3 và tính chênh lệch từng fold tương ứng."""
    rows = []
    for input_name, cv_out in [
        ("Message only", cv_message_only),
        ("Subject + Message", cv_subject_message),
    ]:
        fold_f1 = [round(float(score), 4) for score in cv_out["test_f1"]]
        rows.append({
            "Cấu hình đầu vào": input_name,
            "f1_mean": float(np.mean(cv_out["test_f1"])),
            "f1_std": float(np.std(cv_out["test_f1"])),
            "precision_mean": float(np.mean(cv_out["test_precision"])),
            "recall_mean": float(np.mean(cv_out["test_recall"])),
            "accuracy_mean": float(np.mean(cv_out["test_accuracy"])),
            "fold_f1_scores": fold_f1,
        })

    summary_df = pd.DataFrame(rows)
    fold_diffs = []
    for score_sm, score_msg in zip(cv_subject_message["test_f1"], cv_message_only["test_f1"]):
        fold_diffs.append(round(float(score_sm - score_msg), 4))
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

    coef_df = pd.DataFrame({
        "feature": tfidf.get_feature_names_out(),
        "weight": svm.coef_[0],
    })
    top_positive = coef_df.sort_values("weight", ascending=False).head(top_n).reset_index(drop=True)
    top_negative = coef_df.sort_values("weight", ascending=True).head(top_n).reset_index(drop=True)

    return {
        "classes": list(svm.classes_),
        "intercept": float(svm.intercept_[0]),
        "top_positive": top_positive,
        "top_negative": top_negative,
    }
