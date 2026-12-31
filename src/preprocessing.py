"""Các hàm tiền xử lý và làm sạch dữ liệu cho bài toán phát hiện email Spam."""

import re
import pandas as pd

# Ánh xạ nhãn nhất quán cho toàn bộ pipeline: ham=0, spam=1 (lớp dương)
LABEL_MAP = {"ham": 0, "spam": 1}

URL_PATTERN = re.compile(r"(https?://\S+|www\.\S+)", flags=re.IGNORECASE)
EMAIL_PATTERN = re.compile(r"\b[\w.\-+]+@[\w\-]+\.[\w.\-]+\b")
WHITESPACE_PATTERN = re.compile(r"\s+")


def load_raw_data(csv_path):
    """Đọc file CSV gốc của bộ dữ liệu Enron-Spam."""
    return pd.read_csv(csv_path)


def normalize_whitespace(text):
    """Chuẩn hóa khoảng trắng liên tiếp thành một dấu cách và cắt khoảng trắng hai đầu."""
    if pd.isna(text):
        return ""
    return WHITESPACE_PATTERN.sub(" ", str(text)).strip()


def clean_text(text, replace_url=True, replace_email=True):
    """Làm sạch văn bản cơ bản cho TF-IDF, giữ lại dấu câu tín hiệu như '!' và '$'."""
    if pd.isna(text):
        return ""
    cleaned = str(text)
    if replace_url:
        # Chuẩn hóa URL thành token đại diện 'urltoken' để TF-IDF nhận diện được
        cleaned = URL_PATTERN.sub(" urltoken ", cleaned)
    if replace_email:
        cleaned = EMAIL_PATTERN.sub(" emailtoken ", cleaned)
    return WHITESPACE_PATTERN.sub(" ", cleaned).strip()


def build_clean_dataset(raw_df):
    """
    Thực hiện quy trình khử trùng lặp và chuẩn hóa tạo tập dữ liệu chuẩn.

    Trả về:
        clean_df: DataFrame sạch gồm Subject, Message, Spam/Ham, label,
                  text_message, text_subject_message.
        stats: Từ điển thống kê số lượng mẫu qua từng bước.
    """
    df = raw_df.copy()
    initial_rows = len(df)

    # Điền NaN thành chuỗi rỗng sau khi đã thống kê ở bước EDA
    df["subject_raw"] = df["Subject"].fillna("")
    df["message_raw"] = df["Message"].fillna("")
    df["subject_norm"] = df["subject_raw"].map(normalize_whitespace)
    df["message_norm"] = df["message_raw"].map(normalize_whitespace)

    # Phát hiện các nhóm (Subject, Message) có mâu thuẫn nhãn và loại bỏ minh bạch
    label_nunique = df.groupby(["subject_norm", "message_norm"])["Spam/Ham"].transform("nunique")
    conflict_rows = int((label_nunique > 1).sum())
    df = df[label_nunique == 1].copy()

    # Loại bỏ các bản sao trùng (Subject, Message) sau chuẩn hóa khoảng trắng
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["subject_norm", "message_norm"], keep="first").copy()
    dedup_removed = before_dedup - len(df)

    # Loại bỏ các dòng không có cả Subject lẫn Message vì không mang thông tin văn bản
    non_empty_mask = (df["subject_norm"] != "") | (df["message_norm"] != "")
    empty_removed = int((~non_empty_mask).sum())
    df = df[non_empty_mask].copy()

    # Tạo hai cột văn bản đầu vào dùng chung cho các thực nghiệm
    df["text_message"] = df["message_raw"].map(clean_text)
    df["text_subject_message"] = (
        df["subject_raw"].map(clean_text) + " " + df["text_message"]
    ).str.strip()

    df["label"] = df["Spam/Ham"].map(LABEL_MAP)
    if df["label"].isna().any():
        raise ValueError("Phát hiện giá trị nhãn ngoài {'ham', 'spam'} trong dữ liệu.")
    df["label"] = df["label"].astype(int)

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
