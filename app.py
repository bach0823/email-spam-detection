"""Ứng dụng demo phân loại Email Spam/Ham sử dụng Pipeline TF-IDF + LinearSVC."""

from pathlib import Path
import joblib
import gradio as gr

from src.preprocessing import clean_text

MODEL_PATH = Path(__file__).resolve().parent / "models" / "spam_svm.pkl"
pipeline = joblib.load(MODEL_PATH)

MODEL_NGRAM_RANGE = pipeline.named_steps["tfidf"].ngram_range
MODEL_C = pipeline.named_steps["svm"].C

SAMPLE_EMAILS = {
    "Mẫu Ham (Nội bộ)": (
        "Meeting schedule update",
        "Hi team, please find the updated schedule for tomorrow's meeting at 10:00 AM. Thanks.",
    ),
    "Mẫu Spam (Quảng cáo)": (
        "URGENT: Claim your FREE $500 reward now!",
        "Congratulations! Visit http://example.com today to claim your cash prize! Limited time offer!!!",
    ),
}


def predict_email(subject, message):
    """Tiền xử lý đầu vào giống lúc huấn luyện và trả về nhãn cùng decision_score."""
    subject_clean = clean_text(subject)
    message_clean = clean_text(message)
    combined_text = f"{subject_clean} {message_clean}".strip()

    if not combined_text:
        return (
            "Lỗi: Chưa có nội dung",
            "Vui lòng nhập ít nhất tiêu đề (Subject) hoặc nội dung (Message) để kiểm tra.",
        )

    pred_label = int(pipeline.predict([combined_text])[0])
    decision_score = float(pipeline.decision_function([combined_text])[0])

    if pred_label == 1:
        label_text = "SPAM (Thư rác)"
    else:
        label_text = "HAM (Thư hợp lệ)"

    score_note = (
        f"decision_score = {decision_score:+.4f}\n"
        "(Lưu ý: Đây là điểm quyết định khoảng cách tới siêu phẳng LinearSVC, "
        "dương nghiêng về Spam, âm nghiêng về Ham — không phải xác suất %.)"
    )
    return label_text, score_note


def load_sample(sample_name):
    """Nạp nhanh nội dung mẫu thử vào hai ô nhập liệu và xóa kết quả cũ."""
    subj, msg = SAMPLE_EMAILS[sample_name]
    return subj, msg, "", ""


def reset_form():
    """Đặt lại toàn bộ ô nhập liệu và kết quả về trạng thái ban đầu."""
    return "", "", "", ""


with gr.Blocks(title="Phát hiện Email Spam (TF-IDF + LinearSVC)") as demo:
    gr.Markdown(
        "# Phát hiện Thư điện tử rác (Email Spam Detection)\n"
        f"Demo mô hình **TF-IDF (`ngram_range={MODEL_NGRAM_RANGE}`) + LinearSVC (`C={MODEL_C}`)** "
        "huấn luyện trên bộ dữ liệu Enron-Spam."
    )

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 01 · Đầu vào")
            subject_input = gr.Textbox(
                label="Tiêu đề email (Subject)",
                placeholder="Nhập tiêu đề email...",
                lines=1,
            )
            message_input = gr.Textbox(
                label="Nội dung email (Message)",
                placeholder="Nhập nội dung email...",
                lines=7,
            )
            with gr.Row():
                predict_btn = gr.Button("Kiểm tra", variant="primary")
                reset_btn = gr.Button("Đặt lại", variant="secondary")

            gr.Markdown("**Mẫu thử nhanh:**")
            with gr.Row():
                ham_btn = gr.Button("Mẫu Ham (Nội bộ)")
                spam_btn = gr.Button("Mẫu Spam (Quảng cáo)")

        with gr.Column(scale=1):
            gr.Markdown("### 02 · Kết quả")
            result_label = gr.Textbox(label="Kết quả phân loại", interactive=False)
            result_score = gr.Textbox(
                label="Điểm quyết định (decision_function)",
                lines=4,
                interactive=False,
            )

    predict_btn.click(
        fn=predict_email,
        inputs=[subject_input, message_input],
        outputs=[result_label, result_score],
    )
    reset_btn.click(
        fn=reset_form,
        inputs=[],
        outputs=[subject_input, message_input, result_label, result_score],
    )
    ham_btn.click(
        fn=lambda: load_sample("Mẫu Ham (Nội bộ)"),
        inputs=[],
        outputs=[subject_input, message_input, result_label, result_score],
    )
    spam_btn.click(
        fn=lambda: load_sample("Mẫu Spam (Quảng cáo)"),
        inputs=[],
        outputs=[subject_input, message_input, result_label, result_score],
    )

if __name__ == "__main__":
    demo.launch()
