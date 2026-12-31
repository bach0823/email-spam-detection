"""Các hàm tiền xử lý và làm sạch dữ liệu cho bài toán phát hiện email Spam."""

import pandas as pd

# Ánh xạ nhãn nhất quán cho toàn bộ pipeline: ham=0, spam=1 (lớp dương)
LABEL_MAP = {"ham": 0, "spam": 1}


def load_raw_data(csv_path):
    """Đọc file CSV gốc của bộ dữ liệu Enron-Spam."""
    return pd.read_csv(csv_path)


def clean_text(text):
    """
    Làm sạch văn bản cơ bản cho TF-IDF.
    Chỉ chuẩn hóa khoảng trắng và giữ nguyên token gốc ('!', '$', 'http', 'www')
    vì dữ liệu Enron-Spam đã tách sẵn khoảng trắng quanh dấu câu.
    """
    if pd.isna(text):
        return ""
    return " ".join(str(text).split())


def build_clean_dataset(raw_df):
    """
    Thực hiện quy trình khử trùng lặp và chuẩn hóa tạo tập dữ liệu chuẩn.

    Trả về:
        clean_df: DataFrame sạch gồm Subject, Message, Spam/Ham, Date, label,
                  text_message, text_subject_message.
        stats: Từ điển thống kê số lượng mẫu qua từng bước.
    """
    df = raw_df.copy()
    initial_rows = len(df)

    # Mã hóa và kiểm tra nhãn trước khi gom nhóm để không bỏ sót nhãn NaN
    df["label"] = df["Spam/Ham"].map(LABEL_MAP)
    if df["label"].isna().any():
        raise ValueError("Phát hiện giá trị nhãn ngoài {'ham', 'spam'} trong dữ liệu.")
    df["label"] = df["label"].astype(int)

    df["text_subject"] = df["Subject"].map(clean_text)
    df["text_message"] = df["Message"].map(clean_text)
    df["text_subject_message"] = (df["text_subject"] + " " + df["text_message"]).str.strip()

    # Tìm và loại bỏ các nhóm (Subject, Message) có nhiều hơn 1 nhãn khác nhau
    group_label_counts = df.groupby(["text_subject", "text_message"])["label"].nunique()
    conflict_keys = group_label_counts[group_label_counts > 1].index
    is_conflict = df.set_index(["text_subject", "text_message"]).index.isin(conflict_keys)
    conflict_rows = int(is_conflict.sum())
    df = df[~is_conflict]

    # Loại bỏ các bản sao trùng (Subject, Message) sau chuẩn hóa khoảng trắng
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["text_subject", "text_message"], keep="first")
    dedup_removed = before_dedup - len(df)

    # Loại bỏ các dòng không có cả Subject lẫn Message
    non_empty_mask = df["text_subject_message"] != ""
    empty_removed = int((~non_empty_mask).sum())
    df = df[non_empty_mask]

    clean_df = df[
        ["Subject", "Message", "Spam/Ham", "Date", "label", "text_message", "text_subject_message"]
    ].reset_index(drop=True)

    stats = {
        "initial_rows": initial_rows,
        "conflict_removed": conflict_rows,
        "dedup_removed": dedup_removed,
        "empty_removed": empty_removed,
        "final_rows": len(clean_df),
        "final_ham": int((clean_df["label"] == 0).sum()),
        "final_spam": int((clean_df["label"] == 1).sum()),
    }
    return clean_df, stats
