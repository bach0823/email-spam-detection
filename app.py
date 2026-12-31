"""Ứng dụng demo phân loại Email Spam/Ham sử dụng Pipeline TF-IDF + LinearSVC."""

from pathlib import Path
import joblib
import gradio as gr

from src.preprocessing import clean_text

# ---------------------------------------------------------------------------
# 1. Nạp mô hình đã huấn luyện và lấy thông số hiển thị trên tiêu đề
# ---------------------------------------------------------------------------
MODEL_PATH = Path(__file__).resolve().parent / "models" / "spam_svm.pkl"
pipeline = joblib.load(MODEL_PATH)

# Truy xuất bước 'tfidf' và 'svm' đã đặt tên trong src/train.py
MODEL_NGRAM_RANGE = pipeline.named_steps["tfidf"].ngram_range
MODEL_C = pipeline.named_steps["svm"].C

# ---------------------------------------------------------------------------
# 2. Dữ liệu mẫu và cấu hình hiển thị thẻ kết quả
# ---------------------------------------------------------------------------
HAM_SAMPLE = (
    "Meeting schedule update",
    "Hi team, please find the updated schedule for tomorrow's meeting at 10:00 AM. Thanks.",
)
SPAM_SAMPLE = (
    "URGENT: Claim your FREE $500 reward now!",
    (
        "Congratulations! Visit http://example.com today to claim your cash prize! "
        "Limited time offer!!!"
    ),
)

# Mỗi trạng thái gồm: (lớp CSS màu sắc, nhãn badge, tiêu đề, mô tả ngắn)
CARD_TEMPLATES = {
    "spam": (
        "result-card--spam",
        "THƯ RÁC",
        "Thư rác (Spam)",
        "Mô hình nhận diện email này có dấu hiệu thư rác.",
    ),
    "ham": (
        "result-card--ham",
        "THƯ THƯỜNG",
        "Thư bình thường (Ham)",
        "Mô hình nhận diện email này là thư hợp lệ.",
    ),
    "error": (
        "result-card--error",
        "THIẾU NỘI DUNG",
        "Chưa thể kiểm tra",
        "Vui lòng nhập ít nhất tiêu đề hoặc nội dung email để bắt đầu.",
    ),
    "idle": (
        "",
        "SẴN SÀNG",
        "Chưa có kết quả",
        "Chọn email mẫu hoặc nhập nội dung rồi nhấn Kiểm tra.",
    ),
}

# ---------------------------------------------------------------------------
# 3. CSS tùy chỉnh cho bố cục 2 cột và thẻ kết quả
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
/* Tinh chỉnh khung Gradio và bố cục 2 cột trên desktop */
.gradio-container {
    max-width: 1080px !important;
    margin: 0 auto !important;
}
.main-columns {
    gap: 24px !important;
    align-items: flex-start !important;
}
.reset-btn button {
    background: #ffffff !important;
    border: 1px solid #d1d5db !important;
    color: #4b5563 !important;
}
.result-html-wrap,
.result-html-wrap .prose {
    padding: 0 !important;
    margin: 0 !important;
}

/* Thẻ trạng thái kết quả và khối Điểm phân loại */
.result-card {
    border-radius: 10px;
    padding: 20px 22px !important;
    border: 1px solid #e5e7eb;
    background: #f9fafb;
}
.result-card--spam { background: #fef2f2; border-color: #fecaca; }
.result-card--ham { background: #f0fdf4; border-color: #bbf7d0; }
.result-card--error { background: #fffbeb; border-color: #fde68a; }
.result-badge {
    display: inline-block;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
    background: #e5e7eb;
    color: #374151;
}
.result-card--spam .result-badge { background: #fee2e2; color: #b91c1c; }
.result-card--ham .result-badge { background: #dcfce7; color: #15803d; }
.result-card--error .result-badge { background: #fef3c7; color: #b45309; }
.result-title { font-size: 1.5rem; font-weight: 700; margin: 0 0 6px 0; color: #111827; }
.result-desc { font-size: 0.95rem; margin: 0; color: #4b5563; }
.score-block { margin: 16px 0 8px 0; padding: 4px 2px !important; }
.score-label {
    font-size: 0.8rem;
    font-weight: 600;
    text-transform: uppercase;
    color: #4b5563;
    margin: 0 0 6px 0;
}
.score-value { font-size: 1.75rem; font-weight: 700; margin: 0 0 4px 0; }
.score-value--empty { font-size: 1.1rem; font-weight: 600; color: #6b7280; }
.score-value--spam { color: #b91c1c; }
.score-value--ham { color: #15803d; }
.score-caption { font-size: 0.88rem; color: #4b5563; margin: 0; }

/* Xếp dọc thành 1 cột trên màn hình nhỏ (mobile) */
@media (max-width: 900px) {
    .main-columns { flex-direction: column !important; }
}
"""


# ---------------------------------------------------------------------------
# 4. Các hàm xử lý giao diện và dự đoán
# ---------------------------------------------------------------------------
def render_result(state, score=None):
    """Tạo HTML gộp cả thẻ kết quả và Điểm phân loại vào một khối duy nhất."""
    modifier, badge, title, desc = CARD_TEMPLATES[state]
    card_class = f"result-card {modifier}".strip()

    if score is None:
        score_text = "Chưa có"
        score_class = "score-value score-value--empty"
        caption = (
            "Cần nhập nội dung email để tính điểm."
            if state == "error"
            else "> 0: thư rác · < 0: thư thường"
        )
    else:
        sign = "+" if score > 0 else ""
        score_text = f"{sign}{score:.4f}"
        if state == "spam":
            score_class = "score-value score-value--spam"
        else:
            score_class = "score-value score-value--ham"
        caption = "> 0: thư rác · < 0: thư thường (không phải xác suất %)"

    return (
        f'<div class="{card_class}">\n'
        f'  <span class="result-badge">{badge}</span>\n'
        f'  <div class="result-title">{title}</div>\n'
        f'  <p class="result-desc">{desc}</p>\n'
        "</div>\n"
        '<div class="score-block">\n'
        '  <div class="score-label">Điểm phân loại</div>\n'
        f'  <div class="{score_class}">{score_text}</div>\n'
        f'  <p class="score-caption">{caption}</p>\n'
        "</div>"
    )


def predict_email(subject, message):
    """Tiền xử lý đầu vào giống lúc huấn luyện và suy luận qua decision_function."""
    # Chuẩn hóa khoảng trắng và ghép Subject + Message giống bước huấn luyện mô hình
    combined_text = f"{clean_text(subject)} {clean_text(message)}".strip()
    if not combined_text:
        return render_result("error")

    # Với ham=0, spam=1: điểm > 0 nghiêng về Spam, <= 0 nghiêng về Ham (tách tại ngưỡng 0)
    decision_score = float(pipeline.decision_function([combined_text])[0])
    state = "spam" if decision_score > 0 else "ham"
    return render_result(state, decision_score)


def load_ham_sample():
    """Nạp mẫu thư thường vào ô nhập và đặt lại kết quả."""
    return HAM_SAMPLE[0], HAM_SAMPLE[1], render_result("idle")


def load_spam_sample():
    """Nạp mẫu thư rác vào ô nhập và đặt lại kết quả."""
    return SPAM_SAMPLE[0], SPAM_SAMPLE[1], render_result("idle")


def reset_form():
    """Đặt lại toàn bộ ô nhập liệu và kết quả về trạng thái ban đầu."""
    return "", "", render_result("idle")


# ---------------------------------------------------------------------------
# 5. Bố cục giao diện Gradio và gắn sự kiện nút bấm
# ---------------------------------------------------------------------------
with gr.Blocks(title="Phát hiện Email Spam (TF-IDF + LinearSVC)") as demo:
    gr.Markdown(
        "# Phát hiện Thư điện tử rác\n"
        "Hệ thống phân loại email tự động thành thư rác và thư bình thường. "
        "**Chỉ hỗ trợ email tiếng Anh.**\n\n"
        f"`TF-IDF (ngram_range={MODEL_NGRAM_RANGE}) · LinearSVC (C={MODEL_C}) · Enron-Spam`"
    )

    with gr.Row(elem_classes=["main-columns"]):
        with gr.Column(scale=1):
            gr.Markdown("### 01 · Đầu vào\n**Thử nhanh với email mẫu**")
            with gr.Row():
                ham_btn = gr.Button("Mẫu thư thường", variant="secondary", size="sm", scale=1)
                spam_btn = gr.Button("Mẫu thư rác", variant="secondary", size="sm", scale=1)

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
            with gr.Row():
                predict_btn = gr.Button("Kiểm tra", variant="primary", scale=2)
                reset_btn = gr.Button(
                    "Đặt lại",
                    variant="secondary",
                    scale=1,
                    min_width=108,
                    elem_classes=["reset-btn"],
                )

        with gr.Column(scale=1):
            gr.Markdown("### 02 · Kết quả")
            result_html = gr.HTML(
                value=render_result("idle"),
                elem_classes=["result-html-wrap"],
            )
            with gr.Accordion("ℹ️ Điểm phân loại là gì?", open=False):
                gr.Markdown(
                    "- **Điểm dương (`> 0`)**: mô hình nghiêng về **Thư rác**.\n"
                    "- **Điểm âm (`< 0`)**: mô hình nghiêng về **Thư thường**.\n"
                    "- Giá trị càng xa `0` thể hiện mẫu càng nằm xa ranh giới "
                    "phân loại theo hướng tương ứng.\n\n"
                    "*Lưu ý:* Đây là điểm số nội bộ của mô hình, không phải xác suất `%`. "
                    "Ví dụ `+1.7781` không có nghĩa email có `177,81%` khả năng là thư rác."
                )

    form_outputs = [subject_input, message_input, result_html]
    predict_btn.click(
        fn=predict_email,
        inputs=[subject_input, message_input],
        outputs=[result_html],
    )
    reset_btn.click(fn=reset_form, inputs=[], outputs=form_outputs)
    ham_btn.click(fn=load_ham_sample, inputs=[], outputs=form_outputs)
    spam_btn.click(fn=load_spam_sample, inputs=[], outputs=form_outputs)

if __name__ == "__main__":
    demo.launch(css=CUSTOM_CSS)
