# Rubric 6 Kiểm Toán First-Time Learner Comprehension

Tài liệu này bổ sung cho kiểm định tự động (nếu dự án có), tập trung vào **khả năng tiếp thu thực tế của người lần đầu học** mà các script đếm từ khóa không thể đo được.

## A. First-time Learner Audit
Khi đọc một thẻ với giả định "tôi chưa từng biết khái niệm này":
- Có thuật ngữ nào xuất hiện như thể tôi đã biết sẵn không?
- Có câu nào bắt tôi tự đoán "tại sao kết quả lại ra như vậy" không?
- Nếu tôi hỏi *"Cái này dùng để làm gì?"* và *"Nó chạy thế nào bên trong?"*, bài đã trả lời đủ chưa?

## B. Concept Introduction Audit
Với mỗi thuật ngữ / ký hiệu / API mới xuất hiện trong thẻ:
1. Liệt kê rõ tên khái niệm đó (vd: `parameter`, `argument`, `return`, `None`, `mutable`, `scope`, `UnboundLocalError`).
2. Kiểm tra: Đã được giảng ở thẻ trước chưa? Nếu chưa, có được định nghĩa & giải thích ngay trước khi dùng ở thẻ này không?

## C. Explanation Depth Audit (6 Mức độ)
Phân loại mức độ dạy của từng khái niệm trong thẻ:
1. **Chỉ nhắc tên:** Chỉ xuất hiện tên hàm/thuật ngữ → **KHÔNG ĐẠT**.
2. **Đưa định nghĩa:** Nói khái niệm là gì theo từ điển (vd *"`*args` gom positional args thành tuple"*) → **CHƯA ĐỦ cho người mới**.
3. **Giải thích bản chất:** Nói rõ bằng ngôn ngữ đời thường nó đại diện cho gì và giải quyết vấn đề gì.
4. **Giải thích cơ chế:** Chỉ rõ đầu vào → quá trình bên trong → đầu ra / tác động phụ.
5. **Minh họa ví dụ:** Code dẫn dắt từ tối giản đến rõ bẫy, kèm giải thích output.
6. **Hướng dẫn vận dụng:** Người học tự làm bài tập nhỏ dựa trên đúng cơ chế vừa học.

## D. Example Walkthrough Audit
- Ví dụ có dùng cú pháp của bài sau không?
- Có bước trung gian nào bị nhảy cóc không?
- `exampleOutput` có được giải thích *vì sao ra kết quả đó* không (hay chỉ in ra cho có)?
- Lời giải thích, phép tính tay và thuật ngữ (vd `logits` vs *xác suất*, thứ tự chiều `shape`, quy ước `axis` của thư viện) có nhất quán với toán học và code thật không?
- Với bước biến đổi dữ liệu, đã chỉ rõ **trạng thái trước → bên tiêu thụ phía sau (Downstream Consumer) → trạng thái sau** chưa?

## E. Learning Continuity Audit
Đọc liên tiếp các thẻ `(Card i → Card i+1 → Card i+2)` theo đúng thứ tự người học thấy trong `LessonPlayer`:
- Thẻ `i+1` có dùng khái niệm mà thẻ `i` mới chỉ nhắc thoáng qua không?
- Ghép thẻ `i` và `i+1` lại có tạo thành khoảng trống/bước nhảy kiến thức nào không?
- Ở chặng đọc hiểu notebook (Stage 9), chuỗi chuyển đổi biểu diễn của `X` và `y` có bị đứt mạch giữa các bước không, và các cell kiểm chứng (sanity-check) / code hiển thị (cosmetic) có được tách vai trò rõ ràng để không làm loãng luồng chính không?

## F. Practical Comprehension Audit
- Câu hỏi/bài tập đi kèm ngay sau thẻ có thực sự kiểm tra được người học hiểu cơ chế vừa giảng không, hay chỉ là câu nhớ mặt chữ / nhớ đáp án MCQ?
- Khi trả lời sai, `explanation` có chỉ ra sai ở đâu và giải thích lại cơ chế không?

## Kiểm chứng thực thi
Không kết luận đạt chỉ dựa vào đếm keyword hay kiểm tra ID `prerequisites`.

- Chạy mọi ví dụ trong một tiến trình Python (Matplotlib dùng backend `Agg`; trên Windows có
  `memmap` thì dùng thư mục tạm với `ignore_cleanup_errors=True`). So `stdout`, `stderr`,
  kiểu dữ liệu, ngoại lệ với output đã viết.
- Ghi phiên bản khi hành vi phụ thuộc môi trường: `os.path.join` Windows vs Linux/macOS;
  Pandas 3.x `str`/`datetime64[us]` vs 2.x `object`/`datetime64[ns]`; NumPy 2.x
  `np.float64(...)`, `eig(...).eigenvalues`; `logging` ghi ra `stderr`;
  `torch.amp.autocast("cuda")` cần GPU thật; `torch.load` mặc định `weights_only=True`
  từ PyTorch 2.6.
- Với hàm ngẫu nhiên và `time.time()`: cố định `seed`/`random_state` hoặc không coi output
  là hằng số.
