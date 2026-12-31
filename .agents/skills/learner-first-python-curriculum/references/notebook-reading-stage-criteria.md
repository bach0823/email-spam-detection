# Tiêu chí Chặng Đọc hiểu Notebook (Stage 9)

Chặng đọc hiểu notebook có đích là **giúp người học hiểu notebook làm gì, vì sao, theo mạch tư duy nào, và kết quả nói lên điều gì** — khác với chặng dạy code (Stage 0–8).

## 1. Chín tiêu chí bắt buộc

1. **Người chưa biết lĩnh vực vẫn theo được (kèm Output Preview):** Giải thích bằng ngôn ngữ đời thường, có các thẻ nền về đề tài và phác họa trước **bức tranh tổng thể (Input → Output Preview)** (dữ liệu đầu vào là gì, đầu ra cuối cùng có dạng như thế nào) trước khi đi vào các thao tác tiền xử lý.
2. **Đúng thứ tự công việc và chuỗi trạng thái dữ liệu:** Bám theo quy trình thực tế từ đầu đến cuối; không dùng khái niệm, ký hiệu hay bước sau trước khi giải thích chúng (và không nhảy cóc cell). Với mỗi bước biến đổi dữ liệu, chỉ rõ **trạng thái trước (`shape`, `dtype`, dạng biểu diễn) → bước sau nào tiêu thụ định dạng này (Downstream Consumer) → trạng thái sau** (và nêu rõ nếu giữ nguyên biến gốc thay vì ghi đè).
3. **Mỗi thẻ một ý, dẫn dắt tự nhiên:** Đi từ vấn đề đang gặp dẫn tới cách giải quyết; không gắn mục "Vì sao" cứng nhắc cho mọi thẻ.
4. **Chỗ khó có ví dụ tính tay và giải mã số log:** Với phép toán hoặc cơ chế dễ mơ hồ (như biến đổi âm thanh, tích chập, softmax/loss, F1), minh họa bằng vài con số nhỏ tính tay đúng giá trị toán học. Đồng thời giải mã các con số phát sinh trong log/tóm tắt thư viện bằng cách nối ngược về tham số đầu vào (vd số batch mỗi epoch từ kích thước tập train, tỷ lệ validation và `batch_size`; kích thước đầu ra trong `summary()`).
5. **Nhiều hướng xử lý khi gặp vấn đề:** Nêu các hướng xử lý khả dĩ và khi nào chọn; **chỉ đi sâu hướng notebook dùng**, các hướng khác nêu ngắn gọn, **tối đa 2–3 hướng đáng biết** (xem ví dụ tại [missing-data-multi-approach-example.md](./missing-data-multi-approach-example.md)).
6. **Code không bắt buộc và phân tầng giải thích:** Chỉ thêm code khi giúp đọc hiểu notebook. Nếu có code, đoạn code đó **phải là trích nguyên từ một cell trong notebook (ghi rõ số cell)** hoặc **là ví dụ tự đủ, chạy được và có output** — không chấp nhận đoạn code tự viết dùng biến chưa khai báo. **Phần giải thích đặt sau code**; phân tách rõ phần **logic ML cốt lõi** (giải thích đầy đủ token/cơ chế mới), **cell kiểm chứng / sanity-check** (nêu mục đích kiểm chứng và tính giữ trạng thái khi chạy lại cell) và **code hiển thị/cosmetic hoặc helper boilerplate** (tóm tắt vai trò hiển thị hoặc tách ghi chú cú pháp phụ trợ để không làm loãng mạch đọc hiểu).
7. **Nối tới cell đã kiểm tra:** Thẻ nói về việc notebook làm phải gắn/nối tới đúng cell đã mở kiểm tra trực tiếp trong file `.ipynb`.
8. **Trung thực với số liệu và nhất quán khái niệm–toán học:** Mọi con số lấy đúng từ output thật của notebook; **tách bạch rõ** (a) việc notebook làm, (b) kiến thức bổ sung và (c) suy đoán/giải thích thêm; không nói quá kết quả (vd không suy diễn augmentation có ích khi điểm test bằng nhau trên 1 lần chạy; không kết luận `overfit` khi `val_loss` chưa tăng). Kiểm tra tính nhất quán giữa lời giải thích với code và toán học (vd không gọi `logits` là *xác suất* trước `Softmax`, không gán bước tiền xử lý chỉ phục vụ một lớp như `Conv2D` là bắt buộc cho `Flatten`, không nói nhầm thứ tự chiều `shape`).
9. **Minh họa bắt buộc cho khái niệm không gian, khớp thẻ và xem lại được:** Bắt buộc có minh họa trực quan cho các phép biến đổi `shape`/trục đa chiều, luồng nối giữa các tầng, ánh xạ chỉ số lưới 1D → 2D, và **đọc chéo** các cặp đồ thị đánh giá (như `loss` vs `accuracy` tại cùng mốc epoch). Số liệu/hình ảnh trong minh họa phải khớp đúng con số trong thẻ, dùng dữ liệu thật khi minh họa dữ liệu thật, và phải được mở ra kiểm tra lại trên giao diện thực tế.

## 2. Quy tắc theo dõi biểu diễn & quy ước thư viện

- **Chuỗi chuyển đổi biểu diễn Người ↔ Máy:** Giữ rõ mạch biến đổi của dữ liệu đầu vào `X` và nhãn `y` xuyên suốt pipeline (vd: ảnh/văn bản gốc ↔ mảng số `0..255` ↔ `float32` chuẩn hóa ↔ `logits` ↔ xác suất `Softmax` ↔ chỉ số `argmax` ↔ tên nhãn người đọc được; nhãn chữ ↔ số nguyên ↔ vector one-hot) để người học không nhầm dạng dữ liệu tại từng cell.
- **Quy ước đặc thù của thư viện:** Khi thao tác phụ thuộc quy ước bố cục của thư viện đang đọc (vd `channels_last` trong TensorFlow/Keras với `axis=-1` vs `channels_first` trong PyTorch), ghi rõ quy ước đó để tránh người học áp dụng máy móc sang thư viện khác.

## 3. Khác biệt với Chặng dạy code (Stage 0–8)

- **Title-to-Content:** Chỉ yêu cầu mọi ý nêu trong `term` được giải thích rõ trong `meaning`; không bắt buộc `exampleFromNotebook`, `exampleOutput` hay câu hỏi đi kèm nếu thẻ không cần.
- **Không khuôn cứng 6 lớp:** Không ép mọi thẻ phải đủ `why`, `signature`, `exampleFromNotebook`, `advancedNote`.
