---
name: learner-first-python-curriculum
description: >-
  Tạo mới, nâng cấp hoặc kiểm định bài giảng, flashcard, quiz và giáo trình Python
  (nền tảng đến Intermediate, ecosystem, đọc hiểu notebook) cho người học lần đầu.
  Dùng khi người dùng yêu cầu soạn bài, soạn câu hỏi, sửa giáo trình, hoặc rà soát
  chất lượng giảng dạy.
---

# Learner-First Python Curriculum

## 0. Chọn luồng

| Người dùng muốn | Luồng | Được sửa file? |
|---|---|---|
| Soạn bài, quiz, giáo trình chưa có | [A. Tạo mới](#a-tạo-mới) | Có |
| Sửa, mở rộng, tái cấu trúc nội dung đã có | [B. Nâng cấp](#b-nâng-cấp) | Có, trong phạm vi đã thống nhất |
| Đánh giá, nhận xét, rà soát | [C. Audit](#c-audit) | **Không** |

- Không rõ thuộc luồng nào: hỏi một câu. Không trả lời được thì chọn C.
- Yêu cầu nhỏ (một thẻ, một câu hỏi): vẫn đi đúng luồng, mỗi bước chỉ cần vài dòng,
  không chờ duyệt bài mẫu.
- Làm trên dự án có app, script hoặc schema riêng: đọc
  [project-adapter.md](./references/project-adapter.md) trước.

## 1. Đọc file nào, khi nào

| File | Đọc khi |
|---|---|
| [concept-dependency-graph.md](./references/concept-dependency-graph.md) | Sắp thứ tự bài Python thuần (A2, B1) |
| [intermediate-python-scope.md](./references/intermediate-python-scope.md) | Chốt phạm vi Core / Extension (A2) |
| [notebook-reading-stage-criteria.md](./references/notebook-reading-stage-criteria.md) | Bài đọc hiểu notebook (bắt buộc đọc trước khi viết) |
| [missing-data-multi-approach-example.md](./references/missing-data-multi-approach-example.md) | Một vấn đề có nhiều cách xử lý |
| [title-to-content-rubric.md](./references/title-to-content-rubric.md) | Viết hoặc kiểm tra thẻ (A4, B2, C2) |
| [quiz-authoring.md](./references/quiz-authoring.md) | Soạn hoặc kiểm tra câu hỏi (A5, B2, C2) |
| [first-time-learner-audit.md](./references/first-time-learner-audit.md) | Mọi lần kiểm tra (A6, B5, C2) |

## 2. Hai loại nội dung

- **Dạy code (Stage 0–8):** Stage 0 Foundations và Stage 1 Intermediate dạy Python thuần;
  Stage 2–8 mở rộng sang NumPy, Matplotlib, Pandas, Seaborn, Scikit-learn, Librosa, PyTorch.
  Notebook Transfer Lab dùng để kiểm chứng vận dụng sau khi học, không thu hẹp Stage 0–8
  vào các notebook đó.
- **Đọc hiểu notebook (Stage 9):** giúp người học hiểu notebook làm gì, vì sao, theo mạch
  nào, kết quả nói lên điều gì. Tiêu chí riêng, không bắt buộc code hay bài tập.

## 3. Nguyên tắc cốt lõi

Teach Before Use và độ đúng kỹ thuật áp dụng cho mọi nội dung. Quy tắc về cú pháp và
ví dụ code chỉ áp dụng cho Stage 0–8.

1. **Teach Before Use:** không dùng khái niệm chưa dạy để giải thích khái niệm mới
   (không giải thích `*args` bằng "thu thập positional arguments thành tuple" khi người học
   chưa biết hai khái niệm đó). Chưa dạy thì dạy trước hoặc giải thích đủ tại chỗ.
2. **Define Before Explain:** định nghĩa thuật ngữ (`parameter`, `mutable`, `scope`...) ở lần
   dùng đầu tiên.
3. **Why Before Syntax:** nêu vấn đề đang gặp trước khi đưa cú pháp mới.
4. **Explain the Mechanism:** chỉ rõ đầu vào, hành vi bên trong, thay đổi trạng thái, đầu ra.
5. **No Conceptual Jump:** không nhảy từ ví dụ tối thiểu sang ví dụ ghép nhiều khái niệm.
   Hàm tiện ích nhiều bước thì phát triển tăng dần (tối thiểu → trình bày/nhãn → nhánh tùy chọn).
6. **Example Must Teach:** tối thiểu → cơ chế → trường hợp dễ nhầm → vận dụng khi cần;
   giải thích **vì sao** ra output đó.

Không mặc định người học biết trước thuật ngữ, không bắt tự suy ra hay tự tra Google.

**Không quota cứng:** số thẻ, số câu hỏi không phải thước đo. Chỉ tách thẻ khi một thẻ gánh
nhiều ý độc lập.

### Độ đúng kỹ thuật

Viết dễ hiểu không bù được nội dung sai.

- Phân biệt quy tắc được bảo đảm với hành vi phụ thuộc kiểu dữ liệu, phiên bản, hệ điều hành,
  backend, thiết bị, cấu hình (`channels_last` vs `channels_first`, `axis=-1`). Không viết
  "luôn", "mọi", "bắt buộc" khi chưa nêu điều kiện.
- Đánh dấu giới hạn của mô hình giản lược trước khi nó làm người học suy sai.
- API được nhắc tên chưa phải API đã dạy.
- Nhất quán khái niệm, code và toán: không gọi `logits` là xác suất trước `Softmax`, không
  nhầm thứ tự `shape`, không kết luận overfit khi `val_loss` chưa tăng, không coi bước tiền
  xử lý riêng cho một loại tầng là bắt buộc cho mọi mô hình.
- Ví dụ, output, kiểu dữ liệu, thứ tự thực thi, trạng thái trước/sau và tác động phụ phải khớp.
  Ví dụ nhiều bước thì chỉ rõ bước nào tạo ra kết quả đang giải thích.
- Không để lại văn bản nháp, câu tự hỏi của người soạn, giả định môi trường không nói ra.

### Khung 7 bước viết một bài

Khung suy nghĩ, không phải 7 mục bắt buộc trên mọi thẻ. Bước 4 và 5 chỉ cho Stage 0–8.

1. Vấn đề thực tế mà kiến thức giải quyết.
2. Khái niệm bằng ngôn ngữ tự nhiên, trước định nghĩa kỹ thuật.
3. Bản chất và cơ chế từng bước.
4. Cú pháp: từng phần, đầu vào, đầu ra, tác động phụ.
5. Ví dụ từ đơn giản đến rõ bẫy: đầu vào → từng bước chạy → output → vì sao.
6. So sánh với khái niệm dễ lẫn (`append`/`extend`, `sort`/`sorted`, `==`/`is`,
   `return`/`print`) khi thật sự có ích.
7. Nhiệm vụ nhỏ dựa đúng trên kiến thức vừa dạy.

### Phạm vi kiến thức (Stage 0–8)

Đối chiếu 4 nguồn: giáo trình chuẩn, tài liệu thư viện, tác vụ thực tế, bài toán kiểm chứng.
Thiếu kiến thức khiến người học không làm được việc trong mục tiêu chặng thì thêm vào đúng
thứ tự tiên quyết. Tách `[Mở rộng]` khỏi `Core`.

### Cấm

- Biến flashcard thành danh sách định nghĩa khô.
- Giải thích qua loa: "rất đơn giản", "chỉ cần nhớ", "Python tự xử lý".
- Ví dụ đầu tiên phức tạp, hoặc dùng thư viện ngoài ở Stage 0–1.
- Nhồi mục cho đủ checklist, hoặc cắt phần giải thích cần thiết cho ngắn.
- Nhồi code phụ trợ/getter chưa dạy (`.get_offsets()`, `.get_width()`, `.get_size_inches()`,
  `.to_dict("records")`, `io.BytesIO`/`seek(0)` thừa) vào ví dụ chỉ để ép in ra output.

## A. Tạo mới

| Bước | Đầu vào | Việc làm | Đầu ra | Qua bước khi |
|---|---|---|---|---|
| A1. Xác định | Yêu cầu | Người học đã biết gì, học xong làm được gì, loại nội dung, định dạng giao | 3–5 mục tiêu | Mỗi mục tiêu kiểm tra được bằng một việc cụ thể |
| A2. Lập thứ tự | Mục tiêu | Liệt kê khái niệm, phụ thuộc, Core/Extension | Danh sách bài theo thứ tự | Không khái niệm nào dùng trước khi dạy |
| A3. Bài mẫu | Bài đầu tiên | Viết **một** bài theo khung 7 bước | Bài mẫu | Người dùng duyệt độ sâu và văn phong |
| A4. Viết tiếp | Bài mẫu đã duyệt | Viết các bài còn lại, chạy ví dụ | Nội dung đầy đủ | Output khớp, title-to-content đạt |
| A5. Quiz | Mục tiêu, nội dung | Theo quiz-authoring | Câu hỏi và giải thích | Mỗi mục tiêu có ít nhất một câu đạt |
| A6. Kiểm tra | Toàn bộ | Chạy code, chạy 6 audit, đọc liền mạch | Danh sách lỗi đã xử lý | Không còn lỗi chặn |

Không có ai để duyệt ở A3: làm tiếp, ghi rõ giả định ở đầu báo cáo.

## B. Nâng cấp

| Bước | Đầu vào | Việc làm | Đầu ra | Qua bước khi |
|---|---|---|---|---|
| B1. Đọc nguồn | Repo/tài liệu | `git status`; đọc source of truth thật, không dựa handoff hay tóm tắt cũ | Danh sách file, hiện trạng | Đã đọc mọi file trong phạm vi |
| B2. Audit | Hiện trạng | Chạy C2 trên phạm vi | Bảng lỗi | Mỗi lỗi có bằng chứng |
| B3. Chốt phạm vi | Bảng lỗi | Đề xuất sửa gì, không sửa gì, rủi ro | Kế hoạch | Người dùng đồng ý; yêu cầu đã nói rõ phạm vi thì làm luôn |
| B4. Sửa | Kế hoạch | Sửa tối thiểu, tránh format churn | Diff | Giữ nguyên ID thẻ/câu hỏi, `prerequisites`, schema lưu trữ, mastery identity (buộc đổi thì báo rủi ro trước) |
| B5. Kiểm lại | Diff | Chạy code, kiểm tra của dự án, `git diff --check`, đọc lại thẻ kề trước và sau | Kết quả kiểm chứng | Không phát sinh lỗi chặn |

Chỉ sửa hoặc tách thẻ khi có lý do sư phạm rõ ràng.

## C. Audit

| Bước | Đầu vào | Việc làm | Đầu ra | Qua bước khi |
|---|---|---|---|---|
| C1. Phạm vi | Yêu cầu | Đọc source of truth trong phạm vi | Danh sách file/thẻ | Phạm vi rõ |
| C2. Kiểm tra | Nội dung | 6 audit, title-to-content, quiz, chạy code | Ghi chú theo vị trí | Đã đọc liên tiếp theo thứ tự người học thấy |
| C3. Báo cáo | Ghi chú | Lập bảng lỗi, xếp theo mức độ | Bảng và kết luận | Không sửa file nào |

### Bảng lỗi

`Vị trí | Loại | Mức độ | Bằng chứng | Đề xuất`

- **Chặn:** sai kỹ thuật, đáp án sai, output không khớp, hỏi hoặc dùng trước khi dạy mà người
  học không thể tự hiểu.
- **Nên sửa:** nhảy bước, giải thích nông, thuật ngữ chưa định nghĩa nhưng đoán được,
  đáp án nhiễu vô nghĩa.
- **Gợi ý:** văn phong, trình bày, mở rộng tùy chọn.

## 4. Báo cáo cuối

Nêu: việc đã làm, file đã đổi, giả định, việc còn lại. Phân biệt 5 tầng bằng chứng, chỉ nhận
tầng đã thật sự làm:

1. Đọc trực tiếp mã nguồn.
2. Chạy script Python hoặc audit tự động.
3. Build (TypeScript/Vite...).
4. Kiểm thử trên trình duyệt hoặc thiết bị.
5. Phản hồi của người học thật.

Script báo `0 issues` hay build xanh không chứng minh người mới đã hiểu.
