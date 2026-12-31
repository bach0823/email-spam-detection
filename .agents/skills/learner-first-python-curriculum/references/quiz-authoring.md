# Soạn và kiểm tra câu hỏi

## 1. Quy trình
1. Chọn mục tiêu hoặc khái niệm cần kiểm tra. Mỗi câu nhắm một điều chính.
2. Chọn dạng câu theo bảng dưới.
3. Liệt kê hiểu lầm thật của người mới về điều đó.
4. Viết đề, đáp án, đáp án nhiễu, giải thích.
5. Kiểm tra theo mục 4. Câu có code thì chạy để xác nhận đáp án.

| Muốn kiểm tra | Dạng nên dùng |
|---|---|
| Phân biệt khái niệm, đoán output | MCQ |
| Nhớ đúng cú pháp trong ngữ cảnh | Điền chỗ trống |
| Hiểu thứ tự thực thi | Sắp xếp dòng |
| Năng lực debug | Spot the bug |
| Vận dụng | Viết code nhỏ, có ví dụ đầu vào và đầu ra |

Không đặt quota cho từng dạng. Mỗi mục tiêu cần ít nhất một câu; MCQ đúng không phải bằng
chứng duy nhất cho việc đã nắm.

## 2. Đáp án nhiễu và giải thích
- Mỗi đáp án nhiễu ứng với một hiểu lầm cụ thể.
- Đáp án đúng không dài hay chi tiết hơn hẳn.
- Giải thích nói vì sao đáp án đúng đúng, và hiểu lầm nào dẫn tới đáp án sai.
- Không dùng giải thích để dạy kiến thức mới.

## 3. Spot the bug
Một lỗi mục tiêu, đủ ngữ cảnh, không chép ví dụ rồi đổi số. Giải thích nối lỗi → cơ chế →
cách sửa.

## 4. Điều kiện đạt
- [ ] Mọi token/API trong đề, code, lựa chọn, đáp án, giải thích đã được dạy trước đó.
- [ ] Chỉ có một đáp án đúng (trừ khi đề nói rõ chọn nhiều).
- [ ] Đề đủ thông tin, không phụ thuộc phiên bản hay môi trường chưa nêu.
- [ ] Không trả lời được chỉ bằng nhớ mặt chữ.
- [ ] Ưu tiên sửa: câu mâu thuẫn với bài, hỏi trước khi dạy, đáp án hoặc giải thích sai,
      lệch schema.

## 5. Ví dụ
Đã dạy: `list`, `append`, `extend`.

**Đạt**
```python
a = [1, 2]
a.append([3, 4])
print(len(a))
```
A. 3 (đúng) · B. 4 (nhầm `append` với `extend`) · C. 2 (tưởng `append` trả list mới,
không đổi `a`)

Giải thích: `append` thêm cả đối tượng `[3, 4]` thành **một** phần tử.

**Không đạt:** "Hàm nào thêm phần tử vào list?" A. `append` · B. `banana` · C. `print`.
Đáp án nhiễu vô nghĩa, chỉ cần nhớ tên.
