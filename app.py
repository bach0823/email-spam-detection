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

CUSTOM_CSS = """
.gradio-container {
    max-width: 1120px !important;
    margin: 0 auto !important;
}
.app-header {
    margin-bottom: 8px;
}
.app-subtitle {
    font-size: 1.02rem;
    color: #374151;
    margin: 4px 0 2px 0;
}
.app-meta {
    font-size: 0.86rem;
    color: #6b7280;
    margin: 0;
}
.sample-heading {
    margin-top: 8px !important;
    margin-bottom: 2px !important;
    font-size: 0.9rem;
    color: #4b5563;
}
.sample-btn button {
    font-size: 0.88rem !important;
    font-weight: 500 !important;
}
.result-card {
    border-radius: 10px;
    padding: 18px 20px;
    border: 1px solid #e5e7eb;
    background: #f9fafb;
}
.result-card--spam {
    background: #fef2f2;
    border-color: #fecaca;
}
.result-card--ham {
    background: #f0fdf4;
    border-color: #bbf7d0;
}
.result-card--error {
    background: #fffbeb;
    border-color: #fde68a;
}
.result-badge {
    display: inline-block;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 8px;
    background: #e5e7eb;
    color: #374151;
}
.result-card--spam .result-badge {
    background: #fee2e2;
    color: #b91c1c;
}
.result-card--ham .result-badge {
    background: #dcfce7;
    color: #15803d;
}
.result-card--error .result-badge {
    background: #fef3c7;
    color: #b45309;
}
.result-title {
    font-size: 1.55rem;
    font-weight: 700;
    line-height: 1.25;
    margin: 0 0 6px 0;
    color: #111827;
}
.result-desc {
    font-size: 0.95rem;
    margin: 0;
    color: #4b5563;
}
@media (max-width: 900px) {
    .main-columns {
        flex-direction: column !important;
    }
}
"""


def render_result_card(state):
    """Tạo thẻ HTML hiển thị kết quả theo 4 trạng thái: idle, spam, ham, error."""
    if state == "spam":
        return (
            '<div class="result-card result-card--spam">'
            '<span class="result-badge">SPAM</span>'
            '<div class="result-title">Thư rác</div>'
            '<p class="result-desc">Email này được mô hình nhận diện là thư rác.</p>'
            "</div>"
        )
    if state == "ham":
        return (
            '<div class="result-card result-card--ham">'
            '<span class="result-badge">HAM</span>'
            '<div class="result-title">Thư bình thường</div>'
            '<p class="result-desc">Email này được mô hình nhận diện là thư bình thường.</p>'
            "</div>"
        )
    if state == "error":
        return (
            '<div class="result-card result-card--error">'
            '<span class="result-badge">THIẾU NỘI DUNG</span>'
            '<div class="result-title">Chưa thể kiểm tra</div>'
            '<p class="result-desc">Vui lòng nhập ít nhất tiêu đề (Subject) hoặc nội dung (Message) để bắt đầu.</p>'
            "</div>"
        )
    return (
        '<div class="result-card">'
        '<span class="result-badge">SẴN SÀNG</span>'
        '<div class="result-title">Chưa có kết quả</div>'
        '<p class="result-desc">Nhập email và nhấn Kiểm tra để bắt đầu.</p>'
        "</div>"
    )


def predict_email(subject, message):
    """Tiền xử lý đầu vào giống lúc huấn luyện và trả về thẻ kết quả cùng điểm phân loại."""
    subject_clean = clean_text(subject)
    message_clean = clean_text(message)
    combined_text = f"{subject_clean} {message_clean}".strip()

    if not combined_text:
        return render_result_card("error"), ""

    pred_label = int(pipeline.predict([combined_text])[0])
    decision_score = float(pipeline.decision_function([combined_text])[0])

    state = "spam" if pred_label == 1 else "ham"
    return render_result_card(state), f"{decision_score:+.4f}"


def load_sample(sample_name):
    """Nạp nhanh nội dung mẫu thử vào hai ô nhập liệu và xóa kết quả cũ."""
    subj, msg = SAMPLE_EMAILS[sample_name]
    return subj, msg, render_result_card("idle"), ""


def reset_form():
    """Đặt lại toàn bộ ô nhập liệu và kết quả về trạng thái ban đầu."""
    return "", "", render_result_card("idle"), ""


with gr.Blocks(title="Phát hiện Email Spam (TF-IDF + LinearSVC)") as demo:
    gr.HTML(
        '<div class="app-header">'
        "<h1>Phát hiện Thư điện tử rác</h1>"
        '<p class="app-subtitle">Hệ thống phân loại email tự động thành thư rác và thư bình thường.</p>'
        f'<p class="app-meta">TF-IDF (ngram_range={MODEL_NGRAM_RANGE}) · LinearSVC (C={MODEL_C}) · Enron-Spam</p>'
        "</div>"
    )

    with gr.Row(elem_classes=["main-columns"]):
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
                lines=8,
            )
            with gr.Row():
                predict_btn = gr.Button("Kiểm tra", variant="primary")
                reset_btn = gr.Button("Đặt lại", variant="secondary")

            gr.Markdown("**Thử nhanh với email mẫu**", elem_classes=["sample-heading"])
            with gr.Row():
                ham_btn = gr.Button(
                    "Mẫu Ham (Nội bộ)",
                    variant="secondary",
                    size="sm",
                    elem_classes=["sample-btn"],
                )
                spam_btn = gr.Button(
                    "Mẫu Spam (Quảng cáo)",
                    variant="secondary",
                    size="sm",
                    elem_classes=["sample-btn"],
                )

        with gr.Column(scale=1):
            gr.Markdown("### 02 · Kết quả")
            result_card = gr.HTML(value=render_result_card("idle"))
            result_score = gr.Textbox(
                label="Điểm phân loại",
                value="",
                placeholder="Hiển thị sau khi nhấn Kiểm tra",
                lines=1,
                interactive=False,
            )
            with gr.Accordion("Điểm phân loại là gì?", open=False):
                gr.Markdown(
                    "- **Điểm dương (`+`)**: mô hình nghiêng về **Spam**.\n"
                    "- **Điểm âm (`-`)**: mô hình nghiêng về **Ham**.\n"
                    "- Giá trị càng xa `0` thể hiện mẫu càng nằm xa ranh giới phân loại theo hướng tương ứng.\n\n"
                    "*Lưu ý:* Đây là điểm số nội bộ của mô hình, không phải xác suất. "
                    "Ví dụ `+1.7781` không có nghĩa email có `177,81%` khả năng là thư rác."
                )

    predict_btn.click(
        fn=predict_email,
        inputs=[subject_input, message_input],
        outputs=[result_card, result_score],
    )
    reset_btn.click(
        fn=reset_form,
        inputs=[],
        outputs=[subject_input, message_input, result_card, result_score],
    )
    ham_btn.click(
        fn=lambda: load_sample("Mẫu Ham (Nội bộ)"),
        inputs=[],
        outputs=[subject_input, message_input, result_card, result_score],
    )
    spam_btn.click(
        fn=lambda: load_sample("Mẫu Spam (Quảng cáo)"),
        inputs=[],
        outputs=[subject_input, message_input, result_card, result_score],
    )

if __name__ == "__main__":
    demo.launch(css=CUSTOM_CSS)
