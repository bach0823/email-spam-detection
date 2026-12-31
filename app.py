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
    "Mẫu thư thường": (
        "Meeting schedule update",
        "Hi team, please find the updated schedule for tomorrow's meeting at 10:00 AM. Thanks.",
    ),
    "Mẫu thư rác": (
        "URGENT: Claim your FREE $500 reward now!",
        "Congratulations! Visit http://example.com today to claim your cash prize! Limited time offer!!!",
    ),
}

CUSTOM_CSS = """
body .gradio-container,
.gradio-container,
.gradio-container .contain {
    max-width: 1080px !important;
    width: 100% !important;
    margin: 0 auto !important;
}
.header-html-wrap,
.header-html-wrap .prose {
    padding: 0 !important;
    margin: 0 !important;
}
.app-header {
    padding: 0 !important;
    margin: 0 0 14px 0 !important;
}
.app-header h1 {
    margin: 0 0 6px 0 !important;
}
.app-subtitle {
    font-size: 1.02rem;
    color: #374151;
    margin: 0 0 4px 0;
}
.app-meta {
    font-size: 0.9rem;
    color: #4b5563;
    margin: 0;
}
.sample-heading {
    margin-top: 4px !important;
    margin-bottom: 4px !important;
    font-size: 0.9rem;
    color: #374151;
}
.sample-btn button {
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    white-space: nowrap !important;
}
.btn-row {
    display: flex !important;
    flex-wrap: nowrap !important;
    gap: 10px !important;
    align-items: stretch !important;
}
.btn-row > * {
    flex: 1 1 0 !important;
    min-width: 0 !important;
}
.action-row {
    display: flex !important;
    flex-wrap: nowrap !important;
    gap: 10px !important;
    align-items: stretch !important;
    margin-top: 6px !important;
}
.action-row .primary-btn {
    flex: 1 1 0 !important;
    min-width: 0 !important;
}
.action-row .reset-btn {
    flex: 0 0 auto !important;
    min-width: 108px !important;
}
.reset-btn button {
    background: #ffffff !important;
    border: 1px solid #d1d5db !important;
    color: #4b5563 !important;
    font-weight: 500 !important;
}
.reset-btn button:hover {
    background: #f9fafb !important;
    border-color: #9ca3af !important;
}
.gradio-container input::placeholder,
.gradio-container textarea::placeholder {
    color: #6b7280 !important;
    opacity: 1 !important;
}
footer, footer * {
    color: #4b5563 !important;
}
.main-columns {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    align-items: flex-start !important;
    gap: 24px !important;
}
.main-columns > * {
    flex: 1 1 0 !important;
    min-width: 0 !important;
}
.result-html-wrap,
.result-html-wrap .prose {
    padding: 0 !important;
    margin: 0 !important;
}
.result-card {
    border-radius: 10px;
    padding: 20px 22px !important;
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
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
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
    font-size: 1.5rem;
    font-weight: 700;
    line-height: 1.3;
    margin: 0 0 6px 0;
    color: #111827;
}
.result-desc {
    font-size: 0.95rem;
    line-height: 1.45;
    margin: 0;
    color: #4b5563;
}
.score-block {
    margin: 16px 0 8px 0;
    padding: 4px 2px !important;
}
.score-label {
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #4b5563;
    margin: 0 0 6px 0;
}
.score-value {
    font-size: 1.45rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    line-height: 1.25;
    margin: 0 0 4px 0;
    color: #4b5563;
}
.score-value--empty {
    font-size: 1.1rem;
    font-weight: 600;
    color: #6b7280;
}
.score-value--spam {
    font-size: 1.75rem;
    color: #b91c1c;
}
.score-value--ham {
    font-size: 1.75rem;
    color: #15803d;
}
.score-caption {
    font-size: 0.88rem;
    color: #4b5563;
    margin: 0;
}
@media (max-width: 900px) {
    .main-columns {
        flex-direction: column !important;
    }
    .main-columns > * {
        width: 100% !important;
    }
}
"""


def render_result_card(state):
    """Tạo thẻ HTML hiển thị kết quả theo 4 trạng thái: idle, spam, ham, error."""
    if state == "spam":
        return (
            '<div class="result-card result-card--spam">'
            '<span class="result-badge">THƯ RÁC</span>'
            '<div class="result-title">Thư rác (Spam)</div>'
            '<p class="result-desc">Mô hình nhận diện email này có dấu hiệu thư rác.</p>'
            "</div>"
        )
    if state == "ham":
        return (
            '<div class="result-card result-card--ham">'
            '<span class="result-badge">THƯ THƯỜNG</span>'
            '<div class="result-title">Thư bình thường (Ham)</div>'
            '<p class="result-desc">Mô hình nhận diện email này là thư hợp lệ.</p>'
            "</div>"
        )
    if state == "error":
        return (
            '<div class="result-card result-card--error">'
            '<span class="result-badge">THIẾU NỘI DUNG</span>'
            '<div class="result-title">Chưa thể kiểm tra</div>'
            '<p class="result-desc">Vui lòng nhập ít nhất tiêu đề hoặc nội dung email để bắt đầu.</p>'
            "</div>"
        )
    return (
        '<div class="result-card">'
        '<span class="result-badge">SẴN SÀNG</span>'
        '<div class="result-title">Chưa có kết quả</div>'
        '<p class="result-desc">Chọn email mẫu hoặc nhập nội dung rồi nhấn Kiểm tra.</p>'
        "</div>"
    )


def render_score_block(score=None, state="idle"):
    """Tạo khối typography hiển thị Điểm phân loại (không dùng kiểu ô nhập liệu)."""
    if score is None:
        caption = (
            "Cần nhập nội dung email để tính điểm."
            if state == "error"
            else "&gt; 0: thư rác · &lt; 0: thư thường"
        )
        return (
            '<div class="score-block">'
            '<div class="score-label">Điểm phân loại</div>'
            '<div class="score-value score-value--empty">Chưa có</div>'
            f'<p class="score-caption">{caption}</p>'
            "</div>"
        )

    value_class = "score-value--spam" if state == "spam" else "score-value--ham"
    direction = "&gt; 0: thư rác" if state == "spam" else "&lt; 0: thư thường"
    return (
        '<div class="score-block">'
        '<div class="score-label">Điểm phân loại</div>'
        f'<div class="score-value {value_class}">{score:+.4f}</div>'
        f'<p class="score-caption">{direction} (&gt; 0: thư rác, &lt; 0: thư thường · không phải xác suất %)</p>'
        "</div>"
    )


def predict_email(subject, message):
    """Tiền xử lý đầu vào giống lúc huấn luyện và trả về thẻ kết quả cùng điểm phân loại."""
    subject_clean = clean_text(subject)
    message_clean = clean_text(message)
    combined_text = f"{subject_clean} {message_clean}".strip()

    if not combined_text:
        return render_result_card("error"), render_score_block(None, "error")

    pred_label = int(pipeline.predict([combined_text])[0])
    decision_score = float(pipeline.decision_function([combined_text])[0])

    state = "spam" if pred_label == 1 else "ham"
    return render_result_card(state), render_score_block(decision_score, state)


def load_sample(sample_name):
    """Nạp nhanh nội dung mẫu thử vào hai ô nhập liệu và xóa kết quả cũ."""
    subj, msg = SAMPLE_EMAILS[sample_name]
    return subj, msg, render_result_card("idle"), render_score_block(None, "idle")


def reset_form():
    """Đặt lại toàn bộ ô nhập liệu và kết quả về trạng thái ban đầu."""
    return "", "", render_result_card("idle"), render_score_block(None, "idle")


with gr.Blocks(title="Phát hiện Email Spam (TF-IDF + LinearSVC)") as demo:
    gr.HTML(
        '<div class="app-header">'
        "<h1>Phát hiện Thư điện tử rác</h1>"
        '<p class="app-subtitle">Hệ thống phân loại email tự động thành thư rác và thư bình thường. '
        "<strong>Chỉ hỗ trợ email tiếng Anh.</strong></p>"
        f'<p class="app-meta">TF-IDF (ngram_range={MODEL_NGRAM_RANGE}) · LinearSVC (C={MODEL_C}) · Enron-Spam</p>'
        "</div>",
        elem_classes=["header-html-wrap"],
    )

    with gr.Row(elem_classes=["main-columns"]):
        with gr.Column(scale=1):
            gr.Markdown("### 01 · Đầu vào")
            gr.Markdown("**Thử nhanh với email mẫu**", elem_classes=["sample-heading"])
            with gr.Row(elem_classes=["btn-row"]):
                ham_btn = gr.Button(
                    "Mẫu thư thường",
                    variant="secondary",
                    size="sm",
                    min_width=0,
                    elem_classes=["sample-btn"],
                )
                spam_btn = gr.Button(
                    "Mẫu thư rác",
                    variant="secondary",
                    size="sm",
                    min_width=0,
                    elem_classes=["sample-btn"],
                )

            subject_input = gr.Textbox(
                label="Tiêu đề email (Subject)",
                placeholder="Nhập tiêu đề email tiếng Anh...",
                lines=1,
            )
            message_input = gr.Textbox(
                label="Nội dung email (Message)",
                placeholder="Nhập nội dung email tiếng Anh...",
                lines=8,
            )
            with gr.Row(elem_classes=["action-row"]):
                predict_btn = gr.Button(
                    "Kiểm tra",
                    variant="primary",
                    min_width=0,
                    elem_classes=["primary-btn"],
                )
                reset_btn = gr.Button(
                    "Đặt lại",
                    variant="secondary",
                    min_width=0,
                    elem_classes=["reset-btn"],
                )

        with gr.Column(scale=1):
            gr.Markdown("### 02 · Kết quả")
            result_card = gr.HTML(
                value=render_result_card("idle"),
                elem_classes=["result-html-wrap"],
            )
            result_score = gr.HTML(
                value=render_score_block(None, "idle"),
                elem_classes=["result-html-wrap"],
            )
            with gr.Accordion("ℹ️ Điểm phân loại là gì?", open=False):
                gr.Markdown(
                    "- **Điểm dương (`> 0`)**: mô hình nghiêng về **Thư rác**.\n"
                    "- **Điểm âm (`< 0`)**: mô hình nghiêng về **Thư thường**.\n"
                    "- Giá trị càng xa `0` thể hiện mẫu càng nằm xa ranh giới phân loại theo hướng tương ứng.\n\n"
                    "*Lưu ý:* Đây là điểm số nội bộ của mô hình, không phải xác suất `%`. "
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
        fn=lambda: load_sample("Mẫu thư thường"),
        inputs=[],
        outputs=[subject_input, message_input, result_card, result_score],
    )
    spam_btn.click(
        fn=lambda: load_sample("Mẫu thư rác"),
        inputs=[],
        outputs=[subject_input, message_input, result_card, result_score],
    )

if __name__ == "__main__":
    demo.launch(css=CUSTOM_CSS)
