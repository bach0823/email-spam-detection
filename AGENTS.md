# FINAL PROJECT SPECIFICATION
# PHÁT HIỆN THƯ ĐIỆN TỬ RÁC BẰNG SUPPORT VECTOR MACHINE (SVM)

## 0. BỐI CẢNH VÀ MỤC ĐÍCH

Tôi đang xây dựng bài tập lớn môn Machine Learning ở bậc đại học với đề tài:

**Phát hiện thư điện tử rác (Email Spam Detection) sử dụng thuật toán Support Vector Machine (SVM).**

Đề tài đã trải qua các vòng đánh giá và phản biện. Hướng tiếp cận cốt lõi đã được thống nhất:

**Enron-Spam → EDA → Data Cleaning → TF-IDF → LinearSVC → Cross-validation → Test Evaluation → Model Interpretation.**

Bản tài liệu này là đặc tả cuối cùng của dự án, tích hợp các điều chỉnh sau phản biện.

Nhiệm vụ của bạn là đọc và sử dụng bản đặc tả này làm cơ sở thống nhất cho các công việc tiếp theo.

### Các nguyên tắc không được tự ý thay đổi

1. Thuật toán trung tâm của đề tài là SVM, cụ thể là Linear SVM triển khai bằng `LinearSVC`.
2. Dataset chính là Enron-Spam.
3. Phương pháp biểu diễn văn bản chính là TF-IDF.
4. Phạm vi là bài tập lớn đại học, độ khó trung bình, ưu tiên tính đúng đắn và khả năng giải thích.
5. Không tự ý chuyển sang BERT, LLM, Deep Learning hoặc các kỹ thuật NLP nâng cao.
6. Không thêm nhiều thuật toán chỉ để làm dự án trông phức tạp hơn.
7. Không thay đổi những quyết định đã hợp lý nếu không có bằng chứng hoặc lý do kỹ thuật cụ thể.
8. Không ưu tiên điểm số cao hơn tính đúng đắn của phương pháp thực nghiệm.

---

# I. MỤC TIÊU VÀ PHẠM VI ĐỀ TÀI

## 1. Bài toán

Xây dựng hệ thống phân loại email thành hai nhóm:

- `Spam`: Email rác, quảng cáo không mong muốn hoặc nội dung thư rác.
- `Ham`: Email bình thường, hợp lệ.

Đây là bài toán phân loại văn bản nhị phân (Binary Text Classification).

## 2. Mục tiêu thực hiện

- Tìm hiểu cơ sở lý thuyết của thuật toán Support Vector Machine.
- Khám phá và phân tích bộ dữ liệu email.
- Thực hiện tiền xử lý dữ liệu văn bản.
- Chuyển văn bản thành vector đặc trưng bằng TF-IDF.
- Xây dựng mô hình Linear SVM.
- Khảo sát ảnh hưởng của một số tham số và cách biểu diễn văn bản.
- Đánh giá mô hình bằng các chỉ số phù hợp.
- Giải thích những đặc trưng mà mô hình sử dụng.
- Phân tích các trường hợp phân loại sai và hạn chế của mô hình.

## 3. Giới hạn phạm vi

Đây là bài tập lớn Machine Learning, không phải dự án nghiên cứu NLP quy mô lớn.

Trọng tâm phải nằm ở:
- Hiểu bản chất SVM.
- Xây dựng quy trình xử lý dữ liệu đúng.
- Thiết kế thực nghiệm có kiểm soát.
- Phân tích và giải thích kết quả.

Không cần triển khai một hệ thống email hoàn chỉnh hoặc sử dụng các mô hình ngôn ngữ hiện đại.

---

# II. DATASET

## 1. Dataset chính: Enron-Spam

Nguồn:

https://github.com/MWiechmann/enron_spam_data

File dự kiến:

`enron_spam_data.csv`

Theo thông tin đã xác minh từ repository:

| Thông tin | Giá trị |
|---|---:|
| Tổng số email | 33.716 |
| Spam | 17.171 |
| Ham | 16.545 |
| Số cột | 5 |

Các cột:

| Cột | Ý nghĩa |
|---|---|
| `Message ID` | Mã định danh dòng trong file CSV gốc (không dùng làm đặc trưng và không giữ trong tập dữ liệu mô hình) |
| `Subject` | Tiêu đề email |
| `Message` | Nội dung email |
| `Spam/Ham` | Nhãn phân loại |
| `Date` | Ngày tháng email |

Giá trị nhãn dự kiến:
- `spam`
- `ham`

Chú ý: Tên cột nhãn thực tế là `Spam/Ham`, không phải `Label`. Cột `Message ID` chỉ có trong CSV gốc và bị loại bỏ ở bước tiền xử lý vì không mang ý nghĩa ngữ nghĩa cần học.

Dataset không có các trường:
- `Sender`
- `Thread_ID`

Các thông tin trên phải được kiểm tra lại khi tải file thực tế. Không được tự giả định cấu trúc của một bản CSV khác giống hoàn toàn với thông tin này.

## 2. Lý do lựa chọn

Enron-Spam được chọn vì chứa nội dung email dạng văn bản, phù hợp với quy trình:

`Raw Email → Text Preprocessing → TF-IDF → LinearSVC`.

Dataset này cho phép thực hành cả xử lý dữ liệu văn bản và xây dựng mô hình phân loại.

### Dataset thay thế

UCI Spambase:

https://archive.ics.uci.edu/dataset/94/spambase

Bộ dữ liệu có 4.601 mẫu, 57 đặc trưng số và một nhãn phân loại.

Không sử dụng UCI Spambase làm dataset chính vì các đặc trưng đã được trích xuất sẵn, không phù hợp bằng Enron-Spam với mục tiêu thực hành TF-IDF trên văn bản email.

Không bắt buộc đưa UCI Spambase vào thực nghiệm.

## 3. Hạn chế dữ liệu cần thảo luận

Enron-Spam có những hạn chế:

- Email thuộc giai đoạn lịch sử, khoảng 1999–2005.
- Ham chủ yếu đến từ môi trường email nội bộ Enron.
- Spam được thu thập từ các nguồn khác.
- Mô hình có thể học được từ khóa, chủ đề hoặc văn phong đặc trưng của Enron thay vì đặc trưng Spam tổng quát.
- Có thể xuất hiện email chuyển tiếp, trả lời, trích dẫn hoặc nội dung trùng lặp.
- Không có đầy đủ metadata để chia dữ liệu theo người gửi hoặc chuỗi hội thoại.

Những hạn chế này cần được kiểm tra và thảo luận trong báo cáo.

Không được khẳng định mô hình có khả năng phát hiện mọi loại email Spam hiện đại chỉ dựa vào kết quả trên dataset này.

## 4. Nguồn và quyền sử dụng dữ liệu

Repository đóng gói được xác định có giấy phép GPL-3.0. Tuy nhiên, không mặc định giấy phép của repository bao phủ toàn bộ nội dung email gốc.

Khi sử dụng:
- Ghi rõ nguồn dữ liệu.
- Trích dẫn công trình hoặc nguồn dữ liệu gốc khi xác định được.
- Không công khai thông tin cá nhân nhạy cảm xuất hiện trong email.
- Không tự suy diễn quyền sử dụng thương mại từ giấy phép của repository.

---

# III. EDA — KHÁM PHÁ DỮ LIỆU

EDA là phần bắt buộc, phải thực hiện trước khi xây dựng mô hình.

## 1. Khám phá tổng quan

Kiểm tra:

- Số dòng và số cột.
- Kiểu dữ liệu.
- Tên và ý nghĩa các cột.
- Giá trị thiếu.
- Chuỗi rỗng.
- Số lượng và tỷ lệ Spam/Ham.
- Độ dài Subject.
- Độ dài Message.
- Các email đại diện thuộc hai lớp.

Trực quan hóa:
- Phân bố nhãn.
- Phân bố độ dài email.
- Phân bố độ dài Subject.
- Một số thống kê từ khóa đặc trưng.

Không tạo biểu đồ chỉ để trang trí. Mỗi biểu đồ cần phục vụ một nhận xét hoặc câu hỏi cụ thể.

## 2. Kiểm tra cấu trúc nội dung email

Khảo sát:

- Header như `From:`, `To:`, `Subject:`.
- Các chuỗi `Forwarded by`, `Original Message`.
- Tiền tố `Re:`, `Fwd:`.
- Nội dung email được trích dẫn.
- HTML.
- URL.
- Địa chỉ email.
- Ký tự đặc biệt.
- Email quá ngắn hoặc không có Message.

Word Cloud có thể sử dụng làm hình minh họa, nhưng không thay thế việc thống kê từ và cụm từ có định lượng.

## 3. Kiểm tra dữ liệu thiếu

Phân tích riêng:
- `Subject` bị thiếu.
- `Message` bị thiếu.
- Cả hai đều bị thiếu.
- Chuỗi rỗng sau khi đọc CSV.

Không nhầm chuỗi rỗng với `NaN`.

Khi xử lý văn bản, giá trị thiếu có thể được thay bằng chuỗi `""`, nhưng phải thống kê và báo cáo trước khi chuyển đổi.

---

# IV. XỬ LÝ TRÙNG LẶP VÀ CHẤT LƯỢNG DỮ LIỆU

Đây là một trong những phần quan trọng nhất của dự án vì có ảnh hưởng trực tiếp đến độ tin cậy của kết quả đánh giá.

Không được thực hiện deduplication một cách máy móc.

## 1. Phân biệt các loại trùng lặp

### A. Trùng lặp hoàn toàn

Các dòng giống hệt nhau ở toàn bộ dữ liệu liên quan.

Có thể loại bỏ bản ghi lặp nếu không có thông tin bổ sung cần bảo toàn.

### B. Cùng `(Subject, Message)` và cùng nhãn

Các email có cùng tiêu đề, cùng nội dung và cùng nhãn.

Đây là những bản ghi trùng lặp về nội dung đối với bài toán hiện tại.

Có thể giữ một bản ghi đại diện nhằm tránh một nội dung xuất hiện nhiều lần trong quá trình chia train/test.

### C. Cùng `(Subject, Message)` nhưng khác nhãn

Đây là trường hợp có mâu thuẫn nhãn.

Không được:
- Tự động chọn nhãn đa số.
- Xóa một lớp mà không kiểm tra.
- Giữ lại nhiều bản sao mâu thuẫn rồi chia ngẫu nhiên.

Cần kiểm tra và thống kê. Nếu không thể xác định nhãn đáng tin cậy, loại nhóm mâu thuẫn khỏi tập huấn luyện chính và ghi rõ số lượng, lý do trong báo cáo.

### D. Cùng `Message` nhưng khác `Subject`

Hai email có thể có nội dung giống nhau nhưng tiêu đề khác nhau.

Không tự động loại bỏ toàn bộ trường hợp này trong tập dữ liệu chuẩn vì Subject là một biến đầu vào có thể mang thông tin hữu ích.

Cần thống kê:
- Số nhóm Message giống nhau nhưng Subject khác nhau.
- Số nhóm có cùng nhãn.
- Số nhóm có nhãn mâu thuẫn.
- Số bản ghi thuộc các nhóm này.

### E. Message rỗng

Không được dùng:

`drop_duplicates(subset=["Message"])`

một cách trực tiếp.

Lý do: Nhiều email có Message rỗng nhưng Subject khác nhau. Những email này vẫn có thể cung cấp thông tin hữu ích khi sử dụng cả Subject và Message.

## 2. Quy trình deduplication chính

Thực hiện theo thứ tự:

1. Đọc dữ liệu gốc.
2. Thống kê số lượng bản ghi.
3. Kiểm tra `NaN` và chuỗi rỗng.
4. Phát hiện bản ghi trùng hoàn toàn.
5. Kiểm tra nhóm có cùng `(Subject, Message)`.
6. Phân biệt nhóm cùng nhãn và nhóm khác nhãn.
7. Xử lý các nhóm mâu thuẫn theo quy tắc minh bạch.
8. Loại bỏ bản sao nội dung hợp lệ đã xác định.
9. Kiểm tra lại phân bố nhãn.
10. Báo cáo số lượng trước và sau xử lý.

Có thể chuẩn hóa khoảng trắng để phục vụ kiểm tra trùng lặp, nhưng phải phân biệt rõ giữa trùng lặp chính xác và trùng lặp sau chuẩn hóa.

Không tự động loại bỏ các email gần giống nhau dựa trên một thuật toán fuzzy matching nếu chưa đánh giá độ chính xác của phương pháp đó.

## 3. Email gần trùng lặp (Near-duplicate)

Ngay cả sau khi deduplication chính xác, dataset vẫn có thể có:

- Email trả lời cùng chuỗi hội thoại.
- Email chuyển tiếp.
- Nội dung cũ được trích dẫn.
- Nội dung chỉ khác một vài dòng hoặc timestamp.

Cần khảo sát tỷ lệ xuất hiện của các chuỗi như `Forwarded by`, `Original Message`, `Re:` và `Fwd:`.

Exact deduplication không bảo đảm loại bỏ toàn bộ near-duplicate.

Đây là một hạn chế cần ghi nhận trong báo cáo.

Không bắt buộc phải xây dựng hệ thống phát hiện near-duplicate phức tạp.

## 4. Tập dữ liệu chuẩn

Sau khi hoàn thành EDA và quy tắc xử lý trùng lặp, tạo một tập dữ liệu chuẩn duy nhất dùng cho các thực nghiệm.

Mục tiêu:
- Tất cả thực nghiệm sử dụng cùng cơ sở dữ liệu.
- Không tùy tiện loại mẫu khác nhau giữa các mô hình.
- Các so sánh có thể kiểm chứng và tái lập.

Lưu lại:
- Số mẫu ban đầu.
- Số mẫu bị loại.
- Lý do loại.
- Số mẫu cuối.
- Phân bố nhãn cuối.

---

# V. TIỀN XỬ LÝ VĂN BẢN

## 1. Phạm vi xử lý

Giữ mức tiền xử lý cơ bản, phù hợp với TF-IDF.

Dự kiến:

1. Chuyển `NaN` trong Subject/Message thành chuỗi rỗng.
2. Kết hợp Subject và Message khi dùng cả hai.
3. Chuẩn hóa khoảng trắng.
4. Xem xét HTML và các ký tự đặc biệt.
5. Xem xét URL và địa chỉ email.
6. Chuyển nhãn thành dạng số.

Không bắt buộc:
- Stemming.
- Lemmatization.
- BERT.
- LLM.
- Các kỹ thuật NLP phức tạp.

## 2. Giữ lại tín hiệu hữu ích

Không mặc định xóa mọi dấu câu, URL, email hoặc ký tự đặc biệt.

Các dấu hiệu như `!`, `$`, URL và địa chỉ email có thể có giá trị phân biệt Spam.

Có thể khảo sát phương án chuẩn hóa URL và email thành token đại diện như `<URL>` hoặc `<EMAIL>` nếu cần.

Tuy nhiên, đây không phải thực nghiệm chính và không được làm quá phức tạp phần tiền xử lý.

## 3. Tổ chức văn bản đầu vào

Xây dựng hai cách biểu diễn phục vụ thực nghiệm:

**Cách A — Message only**

Chỉ sử dụng nội dung email.

**Cách B — Subject + Message**

Kết hợp tiêu đề và nội dung email thành một chuỗi.

Hai cách biểu diễn phải sử dụng cùng tập dữ liệu chuẩn và cùng nhãn.

---

# VI. TF-IDF — CHUYỂN ĐỔI VĂN BẢN THÀNH VECTOR

Sử dụng `TfidfVectorizer` của Scikit-learn.

Cấu hình cơ sở:

```python
TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95,
    max_features=50000,
    sublinear_tf=True
)
```

Ý nghĩa:

| Tham số | Ý nghĩa |
|---|---|
| `ngram_range=(1, 2)` | Dùng unigram và bigram |
| `min_df=2` | Loại từ xuất hiện quá ít |
| `max_df=0.95` | Loại từ xuất hiện trong quá nhiều tài liệu |
| `max_features=50000` | Giới hạn số lượng đặc trưng |
| `sublinear_tf=True` | Áp dụng biến đổi log cho tần suất từ |

Đây là cấu hình cơ sở, có thể được kiểm chứng trong thực nghiệm.

## Yêu cầu chống Data Leakage

`TfidfVectorizer` phải nằm trong `Pipeline` cùng với `LinearSVC`.

Ví dụ về cấu trúc:

```python
Pipeline([
    ("tfidf", TfidfVectorizer(...)),
    ("svm", LinearSVC(...))
])
```

Không được fit TF-IDF trên toàn bộ dữ liệu trước khi chia train/test.

Trong Cross-validation, mỗi fold phải tự fit TF-IDF trên phần training của fold tương ứng.

Điều này bảo đảm từ điển và trọng số IDF không lấy thông tin từ validation fold.

---

# VII. THUẬT TOÁN CHÍNH — LINEAR SVM

Sử dụng:

`LinearSVC` của Scikit-learn.

Cấu hình cơ sở:

```python
LinearSVC(
    C=1.0,
    random_state=42
)
```

## 1. Lý do lựa chọn

- TF-IDF thường tạo vector nhiều chiều và thưa.
- LinearSVC phù hợp với loại dữ liệu này.
- Khả năng tính toán phù hợp với quy mô dataset.
- Có thể giải thích mô hình thông qua trọng số `coef_`.
- Phù hợp với trọng tâm kiến thức SVM của môn học.

## 2. Không đưa RBF SVM vào thực nghiệm chính

Không bắt buộc sử dụng:

`SVC(kernel="rbf")`

Lý do:
- Dữ liệu có số chiều cao.
- Ma trận TF-IDF thưa.
- Linear SVM là lựa chọn hợp lý và nhẹ hơn cho quy mô hiện tại.

Không cần chạy toàn bộ dataset bằng RBF chỉ để chứng minh LinearSVC tốt hơn.

## 3. Nội dung lý thuyết cần trình bày

Chương cơ sở lý thuyết phải giải thích được:

- Hyperplane.
- Support vectors.
- Margin.
- Maximum margin.
- Hard-margin và soft-margin.
- Tham số C.
- Hinge loss.
- Nguyên lý phân loại tuyến tính.

Không chỉ mô tả cách gọi hàm `LinearSVC` trong thư viện.

---

# VIII. CHIA DỮ LIỆU

## 1. Chia train/test

Sau khi hoàn thành quy trình xử lý dữ liệu:

- Training set: 80%.
- Testing set: 20%.
- `stratify=y`.
- `random_state=42`.

Phân bố Spam/Ham sau khi xử lý phải được thống kê lại.

Không mặc định tỷ lệ lớp sau deduplication vẫn giống ban đầu.

## 2. Vai trò của từng tập

**Training set:**
- Huấn luyện mô hình.
- Thực hiện Cross-validation.
- Lựa chọn tham số và cấu hình.

**Testing set:**
- Chỉ đánh giá cấu hình cuối cùng.
- Không dùng để chọn tham số.
- Không dùng để quyết định thay đổi tiền xử lý sau khi đã xem kết quả.

## 3. Cross-validation

Sử dụng:

```python
StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)
```

Thực hiện Cross-validation trên training set.

Báo cáo:
- Giá trị trung bình.
- Độ lệch chuẩn.

Các cấu hình so sánh phải dùng cùng cách chia fold trong cùng một nhóm thực nghiệm.

Nếu có sử dụng nhiều lần CV để lựa chọn mô hình thì các chỉ số CV được hiểu là kết quả phục vụ model selection, có thể hơi lạc quan do quá trình lựa chọn. Kết quả test cuối cùng mới là đánh giá độc lập quan trọng nhất.

## 4. Group Split

Dataset không có `Sender` hoặc `Thread_ID`.

Vì vậy:
- Không giả định có thể Group Split theo người gửi hoặc chuỗi hội thoại.
- Không bắt buộc Group Split theo Subject.
- Không dùng Subject làm Group ID chính thức nếu chưa chứng minh được ý nghĩa nhóm.

Group Split theo Subject chỉ là hướng khảo sát bổ sung, không phải quy trình bắt buộc.

---

# IX. BA NHÓM THỰC NGHIỆM CHÍNH

Đề tài có ba nhóm thực nghiệm.

Tất cả thực nghiệm sử dụng:
- Cùng tập dữ liệu chuẩn.
- Cùng quy trình tiền xử lý, trừ yếu tố đang khảo sát.
- Cùng cách chia fold trong từng phép so sánh.
- Pipeline TF-IDF + LinearSVC.
- Cross-validation trên training set.

## THỰC NGHIỆM 1 — ẢNH HƯỞNG CỦA N-GRAM

So sánh:

| Cấu hình | `ngram_range` |
|---|---|
| A | `(1, 1)` |
| B | `(1, 2)` |

Giữ `C=1.0` và các yếu tố khác cố định trong phép so sánh cơ sở.

Mục tiêu:

Đánh giá xem Bigram có cải thiện khả năng phân loại so với Unigram hay không.

Phân tích kết quả bằng các chỉ số CV.

## THỰC NGHIỆM 2 — ẢNH HƯỞNG CỦA THAM SỐ C

Khảo sát:

```python
C = [0.01, 0.1, 1, 10, 100]
```

Mục tiêu:

Đánh giá ảnh hưởng của tham số regularization đến khả năng phân loại.

Theo dõi:
- F1-score.
- Precision.
- Recall.
- Accuracy.
- Độ lệch chuẩn giữa các fold.
- Cảnh báo hội tụ.

Nếu cần, có thể tăng `max_iter`. Ghi lại cấu hình thực tế sử dụng.

## THỰC NGHIỆM 3 — ẢNH HƯỞNG CỦA SUBJECT

So sánh:

| Cấu hình | Văn bản đầu vào |
|---|---|
| A | Chỉ Message |
| B | Subject + Message |

Mục tiêu:

Đánh giá việc bổ sung tiêu đề email có giúp mô hình cải thiện khả năng phát hiện Spam hay không.

Giữ các tham số TF-IDF và LinearSVC giống nhau trong phép so sánh.

Sử dụng cùng dữ liệu và cùng fold để so sánh công bằng.

---

# X. ĐIỀU CHỈNH QUAN TRỌNG: XÁC NHẬN CẤU HÌNH KẾT HỢP CUỐI CÙNG

Đây là yêu cầu được bổ sung sau vòng phản biện cuối cùng.

## 1. Vấn đề tương tác giữa N-gram và C

Không được mặc định:

- Cấu hình unigram tốt nhất.
- Cấu hình C tốt nhất.

Khi ghép hai cấu hình tốt nhất lại sẽ chắc chắn tạo ra mô hình tốt nhất.

Lý do:
- Unigram và Unigram + Bigram tạo ra các không gian đặc trưng khác nhau.
- Mức regularization phù hợp có thể khác nhau giữa hai cách biểu diễn.

## 2. Phương pháp xác nhận

Thực hiện một lưới nhỏ:

| `ngram_range` | C |
|---|---|
| `(1, 1)` | 0.01 |
| `(1, 1)` | 0.1 |
| `(1, 1)` | 1 |
| `(1, 1)` | 10 |
| `(1, 1)` | 100 |
| `(1, 2)` | 0.01 |
| `(1, 2)` | 0.1 |
| `(1, 2)` | 1 |
| `(1, 2)` | 10 |
| `(1, 2)` | 100 |

Đây là 10 cấu hình, có thể triển khai bằng `GridSearchCV` hoặc quy trình tương đương.

Tất cả phải được đánh giá bằng cùng 5-fold CV trên training set.

Mục tiêu:
- Quan sát tương tác giữa N-gram và C.
- Chọn cấu hình cuối cùng dựa trên kết quả CV.
- Tránh ghép các kết quả tối ưu riêng lẻ mà chưa kiểm chứng.

Đây là lưới nhỏ, không cần mở rộng thành tìm kiếm tham số diện rộng.

## 3. Kết hợp với thực nghiệm Subject

Sau khi lựa chọn được cấu hình TF-IDF và C, dùng cấu hình đó trong thực nghiệm Subject.

So sánh Message-only với Subject + Message bằng cùng 5-fold CV và cùng fold.

Nếu kết quả cho thấy lựa chọn trường đầu vào ảnh hưởng rõ rệt, có thể xác nhận lại cấu hình cuối cùng trên dữ liệu training.

Không được sử dụng test set để lựa chọn giữa các cấu hình.

## 4. Nguyên tắc lựa chọn mô hình cuối

- Sử dụng F1-score của lớp Spam làm chỉ số so sánh chính.
- Đồng thời xem Precision và Recall.
- Theo dõi độ lệch chuẩn CV.
- Không chọn cấu hình chỉ vì Accuracy cao nhất.
- Nếu chênh lệch nhỏ, ưu tiên cấu hình đơn giản hơn và ổn định hơn.
- Ghi lại rõ lý do lựa chọn.

Sau khi chốt cấu hình, huấn luyện Pipeline trên toàn bộ training set và đánh giá test đúng một lần.

---

# XI. LƯU Ý ĐẶC BIỆT CHO THỰC NGHIỆM 3 — MESSAGE TRÙNG NHAU NHƯNG SUBJECT KHÁC NHAU

Đây là vấn đề được bổ sung sau phản biện gần nhất.

Giả sử có hai email:

| Subject | Message | Label |
|---|---|---|
| Meeting tomorrow | Please attend the meeting tomorrow. | Ham |
| Project update | Please attend the meeting tomorrow. | Ham |

Hai mẫu không trùng theo `(Subject, Message)`.

Tuy nhiên:

- Với cấu hình Message-only, hai mẫu tạo ra đầu vào giống nhau.
- Với cấu hình Subject + Message, hai mẫu tạo ra đầu vào khác nhau.

Nếu cùng một nội dung Message xuất hiện ở cả training và validation/test, thực nghiệm Message-only có thể được hưởng lợi từ những mẫu nội dung giống nhau ở hai phía.

## Quy trình bắt buộc

Trong EDA, thống kê riêng:

1. Số Message không rỗng bị trùng nhưng Subject khác nhau.
2. Số nhóm có cùng nhãn.
3. Số nhóm có nhãn khác nhau.
4. Số lượng email thuộc các nhóm đó.
5. Mức độ phổ biến của những nhóm trùng lặp này.

Không tự động loại bỏ toàn bộ vì Subject có thể mang thông tin khác nhau.

### Cách xử lý khi thực nghiệm

Nếu số lượng nhóm Message trùng nhau không đáng kể:

- Giữ tập dữ liệu chuẩn chung.
- Dùng cùng fold cho Message-only và Subject + Message.
- Ghi nhận vấn đề này trong phần hạn chế của thực nghiệm.

Nếu số lượng đáng kể:

- Cân nhắc phép kiểm chứng bổ sung bằng Group-aware Cross-validation theo nội dung Message đã chuẩn hóa.
- Các bản ghi có cùng Message được gán vào cùng một group, để tránh nội dung giống nhau đi vào cả train và validation.
- Dùng `StratifiedGroupKFold` nếu phiên bản Scikit-learn và cấu trúc dữ liệu hỗ trợ.
- Nếu không thể phân tầng nhóm hợp lý, phải nêu rõ giới hạn thay vì cố ép phương pháp chia dữ liệu.

Trong phép kiểm chứng group-aware, cả hai cấu hình Message-only và Subject + Message phải dùng cùng group folds để bảo đảm so sánh công bằng.

Không được trộn kết quả của các phương pháp chia fold khác nhau thành một bảng so sánh mà không giải thích.

**Lưu ý:** Không bắt buộc phải biến Group-aware CV thành quy trình chính. Đây là kiểm chứng bổ sung được kích hoạt khi EDA cho thấy nguy cơ đủ đáng kể.

---

# XII. ĐÁNH GIÁ MÔ HÌNH

Các chỉ số chính:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion Matrix.

Sử dụng `spam` làm lớp dương khi tính Precision, Recall và F1.

Nếu mã hóa nhãn:

- `ham = 0`
- `spam = 1`

Phải nhất quán trong toàn bộ pipeline và báo cáo.

## 1. Giải thích các trường hợp

- True Positive: Spam được dự đoán đúng.
- True Negative: Ham được dự đoán đúng.
- False Positive: Ham bị dự đoán nhầm thành Spam.
- False Negative: Spam bị dự đoán nhầm thành Ham.

Phân tích hai loại lỗi đặc biệt quan trọng:

- False Positive: Email hợp lệ có nguy cơ bị đưa vào Spam.
- False Negative: Email Spam có nguy cơ lọt vào hộp thư chính.

## 2. ROC-AUC

Có thể bổ sung ROC-AUC bằng `decision_function()` của LinearSVC.

Không bắt buộc sử dụng PR-AUC nếu dữ liệu sau xử lý vẫn gần cân bằng và không có lý do cụ thể để bổ sung.

Không thêm chỉ số chỉ nhằm làm báo cáo dài hơn.

## 3. Điểm quyết định không phải xác suất

`LinearSVC` không có `predict_proba()` trực tiếp.

`decision_function()` cho điểm quyết định dựa trên vị trí tương đối với siêu phẳng phân loại.

Không được diễn giải giá trị này thành phần trăm xác suất hoặc độ tin cậy.

Nếu muốn có xác suất, cần phương pháp hiệu chỉnh như `CalibratedClassifierCV`, nhưng đây không phải yêu cầu của dự án.

---

# XIII. GIẢI THÍCH MÔ HÌNH BẰNG coef_

Đây là nội dung bắt buộc.

Sau khi huấn luyện LinearSVC, khai thác:
- `coef_`
- Tên đặc trưng TF-IDF.
- `classes_`

Với bài toán nhị phân, trích xuất:

- Top 20 đặc trưng có trọng số dương cao.
- Top 20 đặc trưng có trọng số âm thấp.

Nếu sử dụng `ham=0`, `spam=1`, kiểm tra `classes_` để xác định chính xác chiều dấu trước khi kết luận đặc trưng nào nghiêng về Spam hoặc Ham.

## Mục đích phân tích

1. Xem các từ/cụm từ nào đóng góp mạnh vào quyết định của mô hình.
2. Đánh giá các từ khóa có hợp lý với đặc điểm Spam/Ham hay không.
3. Kiểm tra những từ đặc thù nội bộ Enron.
4. Tìm dấu hiệu mô hình đang dựa quá nhiều vào chủ đề hoặc nguồn dữ liệu.
5. Liên hệ với hạn chế về tính đại diện của Enron-Spam.

Đặc biệt cần quan sát các từ khóa liên quan đến:
- Tên nhân viên.
- Thuật ngữ năng lượng.
- Tên công ty.
- Địa danh.
- Header email nội bộ.

Không được kết luận rằng trọng số lớn chứng minh một từ gây ra kết quả phân loại.

`coef_` phản ánh đóng góp tuyến tính của đặc trưng trong mô hình, không phải quan hệ nhân quả và không chứng minh khả năng tổng quát hóa trên email hiện đại.

---

# XIV. PHÂN TÍCH LỖI

Chọn khoảng 10–20 email bị phân loại sai, có tính đại diện.

Phân tích:
- Nhãn thật.
- Nhãn dự đoán.
- Subject.
- Nội dung liên quan.
- `decision_function()` nếu cần.
- Nhóm nguyên nhân có thể xảy ra.

Các nhóm lỗi có thể gồm:
- Ham chứa từ khóa thường gặp trong Spam.
- Spam ngắn, ít từ đặc trưng.
- Email chứa header chuyển tiếp.
- Email trả lời có nội dung trích dẫn.
- Nội dung có ngữ cảnh mơ hồ.
- Hạn chế của TF-IDF đối với ngữ nghĩa và ngữ cảnh.

Không nhận xét cảm tính. Nhận xét cần dựa trên nội dung mẫu và đặc trưng mô hình.

Phải ẩn thông tin cá nhân nhạy cảm trước khi đưa ví dụ vào báo cáo.

---

# XV. ỨNG DỤNG DEMO — KHÔNG BẮT BUỘC

Sau khi hoàn thành toàn bộ phần cốt lõi, có thể làm ứng dụng nhỏ.

Công nghệ:
- Streamlit hoặc Gradio.
- Scikit-learn.
- Joblib.

Chức năng:
1. Nhập Subject.
2. Nhập Message.
3. Nhấn nút dự đoán.
4. Hiển thị Spam hoặc Ham.

Có thể hiển thị điểm quyết định nếu giải thích rõ đó không phải xác suất.

Không cần làm giao diện cầu kỳ. Phần demo chỉ là phần mở rộng, không được ảnh hưởng đến thời gian và chất lượng thực nghiệm chính.

---

# XVI. CẤU TRÚC DỰ ÁN

Sử dụng cấu trúc vừa phải:

```text
spam-email-detection/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_experiments.ipynb
│   └── 03_model_analysis.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── train.py
│   └── evaluate.py
│
├── models/
│   └── spam_svm.pkl
│
├── app.py
├── requirements.txt
└── README.md
```

## Quy ước vai trò

**`src/`:**
- Chứa logic xử lý dữ liệu.
- Chứa các hàm tiền xử lý.
- Xây dựng Pipeline.
- Huấn luyện mô hình.
- Đánh giá mô hình.
- Các chức năng dùng lại giữa nhiều notebook.

**`notebooks/`:**
- Thực hiện EDA.
- Gọi các hàm từ `src/`.
- Chạy thực nghiệm.
- Tạo bảng và biểu đồ.
- Phân tích trọng số và trường hợp phân loại sai.

**`models/`:**
- Lưu Pipeline cuối cùng.

Không viết lại toàn bộ logic huấn luyện trong notebook nếu đã có hàm tương ứng trong `src/`.

Không chia thành quá nhiều module nhỏ không cần thiết.

---

# XVII. CẤU TRÚC BÁO CÁO

Báo cáo gồm 5 chương.

## Chương 1. Giới thiệu đề tài

- Lý do chọn đề tài.
- Giới thiệu bài toán Spam Detection.
- Mục tiêu.
- Phạm vi.
- Phương pháp thực hiện.

## Chương 2. Cơ sở lý thuyết

- Phân loại văn bản.
- TF-IDF.
- Support Vector Machine.
- Linear SVM.
- Hyperplane, margin, support vectors.
- Soft-margin và tham số C.
- Hinge loss.
- Các chỉ số đánh giá.

## Chương 3. Dữ liệu và tiền xử lý

- Giới thiệu Enron-Spam.
- Nguồn dữ liệu.
- Cấu trúc.
- EDA.
- Phân tích dữ liệu thiếu.
- Phân tích và xử lý trùng lặp.
- Làm sạch văn bản.
- TF-IDF.
- Phương pháp chia dữ liệu.

## Chương 4. Xây dựng và đánh giá mô hình

- Pipeline TF-IDF + LinearSVC.
- Quy trình huấn luyện.
- Thiết lập Cross-validation.
- Ba nhóm thực nghiệm.
- Kết quả lựa chọn cấu hình.
- Kết quả đánh giá trên Test.
- Confusion Matrix.
- Phân tích `coef_`.
- Phân tích các email phân loại sai.
- Thảo luận hạn chế của dataset.

## Chương 5. Kết luận và hướng phát triển

- Tổng kết kết quả.
- Ưu điểm.
- Hạn chế.
- Hướng phát triển.

Bố cục này được giữ nguyên, không cần tạo thêm chương chỉ để tăng độ dài báo cáo.

---

# XVIII. PHẠM VI CÔNG VIỆC

## 1. Phần bắt buộc

1. Tải và kiểm tra Enron-Spam.
2. EDA đầy đủ.
3. Kiểm tra dữ liệu thiếu và trùng lặp.
4. Xây dựng quy tắc deduplication.
5. Phân tích trùng lặp Message phục vụ thực nghiệm 3.
6. Tiền xử lý văn bản.
7. Xây dựng Pipeline TF-IDF + LinearSVC.
8. Chia train/test 80/20.
9. Thực hiện 5-fold Cross-validation trên train.
10. Thực hiện ba nhóm thực nghiệm.
11. Xác nhận cấu hình kết hợp N-gram × C.
12. Đánh giá mô hình cuối trên test.
13. Phân tích Precision, Recall, F1 và Confusion Matrix.
14. Phân tích `coef_`.
15. Phân tích 10–20 mẫu lỗi.
16. Hoàn thành báo cáo năm chương.

## 2. Phần mở rộng

Chỉ thực hiện khi hoàn thành phần bắt buộc:

- Group-aware CV kiểm chứng trùng lặp Message.
- Kiểm chứng chia dữ liệu theo thời gian.
- Thử nghiệm thêm mô hình đối chiếu.
- Ứng dụng Streamlit hoặc Gradio.
- Hiệu chỉnh xác suất.

## 3. Không bắt buộc

- RBF SVM.
- BERT.
- LLM.
- Stemming.
- Lemmatization.
- Các kiến trúc Deep Learning.
- Nhiều thuật toán đối chiếu.
- Các kỹ thuật tối ưu quá phức tạp.

---

# XIX. QUY TRÌNH TRIỂN KHAI THEO GIAI ĐOẠN

Khi bắt đầu làm dự án, cần đi theo trình tự:

### Giai đoạn 1 — Data Acquisition & EDA

- Tải dataset.
- Đọc CSV.
- Kiểm tra schema.
- Kiểm tra thiếu và trùng lặp.
- Phân tích nhãn.
- Khảo sát nội dung.
- Chốt quy tắc làm sạch.

**Đầu ra:** Báo cáo EDA và tập dữ liệu chuẩn được xử lý.

### Giai đoạn 2 — Preprocessing & Baseline

- Tạo hai cách biểu diễn văn bản.
- Xây dựng Pipeline TF-IDF + LinearSVC.
- Chia train/test.
- Xây dựng baseline.

**Đầu ra:** Pipeline baseline có thể chạy và tái lập.

### Giai đoạn 3 — Experiments

- Thực nghiệm N-gram.
- Thực nghiệm C.
- Xác nhận lưới N-gram × C.
- Thực nghiệm Message vs Subject + Message.
- Kiểm tra trùng lặp Message nếu cần.

**Đầu ra:** Bảng kết quả CV và cấu hình cuối cùng được lựa chọn.

### Giai đoạn 4 — Final Evaluation

- Huấn luyện lại trên toàn bộ train.
- Đánh giá test một lần.
- Tính các chỉ số.
- Vẽ Confusion Matrix.
- Phân tích lỗi.
- Phân tích `coef_`.

**Đầu ra:** Kết quả đánh giá cuối cùng có thể đưa vào báo cáo.

### Giai đoạn 5 — Report & Optional Demo

- Hoàn thiện báo cáo.
- Kiểm tra code và tính tái lập.
- Làm ứng dụng demo nếu còn thời gian.

---

# XX. YÊU CẦU VỀ CHẤT LƯỢNG VÀ TÍNH TÁI LẬP

Trong suốt quá trình thực hiện:

1. Cố định random seed ở những nơi phù hợp.
2. Ghi rõ phiên bản thư viện.
3. Lưu cấu hình mô hình.
4. Lưu kết quả từng thực nghiệm.
5. Phân biệt kết quả CV và kết quả test.
6. Không dùng test set để điều chỉnh mô hình.
7. Không tạo số liệu minh họa rồi trình bày như kết quả thực nghiệm thật.
8. Không bỏ qua các cảnh báo hội tụ.
9. Không che giấu các mẫu phân loại sai.
10. Không khẳng định mô hình tổng quát hóa tốt hơn phạm vi dataset cho phép.

Các kết quả phải có thể tái lập bằng code và dữ liệu đã sử dụng.

---

# XXI. CHECKLIST NGHIỆM THU CUỐI CÙNG

Trước khi coi đề tài hoàn thành, cần xác nhận:

## Dữ liệu
- [ ] Đã xác minh file và tên cột thực tế.
- [ ] Đã kiểm tra số lượng và phân bố nhãn.
- [ ] Đã kiểm tra NaN và chuỗi rỗng.
- [ ] Đã kiểm tra các loại trùng lặp.
- [ ] Đã xử lý nhóm có nhãn mâu thuẫn minh bạch.
- [ ] Đã thống kê Message trùng nhưng Subject khác nhau.

## Mô hình
- [ ] TF-IDF nằm trong Pipeline.
- [ ] Sử dụng LinearSVC.
- [ ] Nhãn Spam/Ham được mã hóa nhất quán.
- [ ] Không fit TF-IDF trên test.
- [ ] Không có leakage rõ ràng từ quy trình tiền xử lý.

## Thực nghiệm
- [ ] Đã chạy so sánh Unigram và Bigram.
- [ ] Đã chạy khảo sát tham số C.
- [ ] Đã kiểm tra tổ hợp N-gram × C.
- [ ] Đã chạy so sánh Message và Subject + Message.
- [ ] Đã dùng cùng fold trong các phép so sánh cần đối chiếu.
- [ ] Đã xác định cấu hình cuối trên CV.
- [ ] Test chỉ được dùng cho đánh giá cuối.

## Đánh giá và giải thích
- [ ] Có Accuracy, Precision, Recall, F1.
- [ ] Có Confusion Matrix.
- [ ] Đã phân tích FP và FN.
- [ ] Đã giải thích Top trọng số `coef_`.
- [ ] Đã phân tích 10–20 mẫu lỗi.
- [ ] Đã nêu hạn chế của Enron-Spam.

## Báo cáo
- [ ] Có đủ 5 chương.
- [ ] Lý thuyết SVM giải thích được bản chất.
- [ ] Các bảng và biểu đồ có nhận xét.
- [ ] Kết quả báo cáo khớp với code.
- [ ] Nguồn dữ liệu được ghi rõ.

---

# XXII. YÊU CẦU ĐỐI VỚI AGENT

Bạn cần tuân thủ các quy tắc sau khi hỗ trợ dự án:

1. Coi đây là tài liệu đặc tả chính thức của dự án.
2. Không tự ý thay đổi thuật toán, dataset hoặc phạm vi.
3. Không viết code trước khi xác định rõ giai đoạn đang triển khai.
4. Khi phát hiện vấn đề, hãy phân biệt lỗi bắt buộc sửa với cải tiến tùy chọn.
5. Không tự tạo dữ liệu hoặc kết quả thực nghiệm.
6. Khi đưa ra nhận xét, phải chỉ rõ căn cứ kỹ thuật.
7. Không lặp lại các vấn đề đã được giải quyết nếu không có bằng chứng mới.
8. Không biến phần mở rộng thành yêu cầu bắt buộc.
9. Ưu tiên code dễ hiểu, dễ kiểm tra và phù hợp với trình độ sinh viên đại học.
10. Giữ tính nhất quán giữa notebook, source code và báo cáo.

Nếu làm việc với repository, hãy kiểm tra trạng thái hiện tại trước khi sửa:
- Đọc cấu trúc thư mục.
- Đọc các file hiện có.
- Xác định phần nào đã hoàn thành.
- Không ghi đè hoặc viết lại phần đang hoạt động khi chưa có lý do.
- Chia công việc thành các bước nhỏ có thể kiểm chứng.
- Không thực hiện thay đổi ngoài phạm vi yêu cầu.

## KẾT LUẬN VÀ QUYẾT ĐỊNH CUỐI

Hướng tiếp cận được chốt:

**Enron-Spam + TF-IDF + LinearSVC.**

Đây là đề tài Machine Learning ứng dụng ở mức trung bình, có khả năng triển khai trên CPU laptop cá nhân, không phụ thuộc GPU mạnh.

Trọng tâm đánh giá chất lượng dự án là:

- Tính đúng đắn của quy trình xử lý dữ liệu.
- Khả năng kiểm soát data leakage.
- Thiết kế thực nghiệm công bằng.
- Hiểu và giải thích được Linear SVM.
- Phân tích có căn cứ các kết quả và hạn chế.

**Không cần thay đổi lớn thêm về thiết kế. Chuyển sang triển khai theo đúng các giai đoạn và checklist trong tài liệu này.**

---

# FINAL ADDENDUM — CÁC ĐIỀU CHỈNH KỸ THUẬT CUỐI CÙNG

Các nội dung dưới đây bổ sung và thay thế những phần tương ứng trong FINAL PROJECT SPECIFICATION. Những phần khác tiếp tục được giữ nguyên.

## 1. Cấu hình LinearSVC và hàm mất mát

Sử dụng cấu hình:

```python
LinearSVC(
    C=1.0,
    loss="squared_hinge",
    random_state=42
)
```

Scikit-learn LinearSVC mặc định sử dụng Squared Hinge Loss.

Trong phần cơ sở lý thuyết:
- Trình bày Hinge Loss của SVM.
- Giải thích Squared Hinge Loss là biến thể bình phương của Hinge Loss.
- Nêu rõ mô hình triển khai thực tế sử dụng Squared Hinge Loss.

Không đổi sang `loss="hinge"` chỉ để đồng nhất tên gọi trong phần lý thuyết.

Khi khảo sát C, giữ nguyên loại loss và các tham số còn lại.

## 2. Cấu hình TF-IDF và tokenization

Cấu hình cơ sở:

```python
TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95,
    max_features=50000,
    sublinear_tf=True,
    token_pattern=r"(?u)\b\w\w+\b|[!$]"
)
```

Việc thay đổi `token_pattern` nhằm giữ lại `!` và `$` như các token riêng bên cạnh từ thông thường.

Các token URL được chuẩn hóa thành dạng từ có thể nhận diện, chẳng hạn `urltoken`, nếu bước tiền xử lý thực hiện chuẩn hóa URL.

Không bắt buộc xây dựng tokenizer NLP riêng.

Giữ cấu hình tokenization giống nhau trong các thực nghiệm, trừ khi đang khảo sát chính yếu tố đó.

## 3. Tổ chức lưới thực nghiệm N-gram × C

Cố định đầu vào chính là `Subject + Message`.

Sử dụng một lưới 10 cấu hình:

- `ngram_range`: `(1, 1)` và `(1, 2)`.
- `C`: `0.01, 0.1, 1, 10, 100`.

Thực hiện bằng một `GridSearchCV` với cùng 5-fold `StratifiedKFold` trên training set.

Có thể trích xuất kết quả của thực nghiệm N-gram và C từ cùng kết quả CV, không cần chạy hai quy trình tìm kiếm độc lập.

Sau đó thực hiện thực nghiệm Message-only vs Subject + Message, sử dụng cùng tham số đã lựa chọn và cùng fold để so sánh.

Nếu Message-only được chọn làm đầu vào của mô hình cuối cùng, phải xác nhận lại cấu hình tương ứng trên CV trước khi đánh giá test.

## 4. Giới hạn max_features

Giữ `max_features=50000` cho các cấu hình so sánh chính.

Khi phân tích Unigram vs Unigram + Bigram, phải ghi rõ hai loại n-gram cùng cạnh tranh trong giới hạn 50.000 đặc trưng.

Do đó, kết quả thể hiện hiệu quả của hai cấu hình biểu diễn văn bản dưới cùng ngân sách đặc trưng, không phải tác động thuần túy của việc thêm Bigram mà không thay đổi thành phần từ vựng.

Không bắt buộc thực hiện thêm thử nghiệm `max_features=None`.

## 5. Diễn giải kết quả Cross-validation

Báo cáo:
- Điểm từng fold.
- Mean.
- Standard deviation.
- Chênh lệch điểm giữa các fold tương ứng.

Không mặc định cấu hình có F1 cao hơn một lượng rất nhỏ là tốt hơn rõ rệt.

Nếu chênh lệch nhỏ so với độ dao động CV, phải ghi nhận kết quả chưa cho thấy sự khác biệt thực nghiệm rõ ràng.

Không sử dụng từ "có ý nghĩa thống kê" nếu chưa thực hiện kiểm định thống kê phù hợp.

## 6. Ngưỡng kiểm tra trùng lặp Message

Trong EDA, thống kê tỷ lệ email thuộc các nhóm có `Message` không rỗng trùng nhau nhưng `Subject` khác nhau.

Định nghĩa ngưỡng vận hành:

- Dưới 5% số email thuộc các nhóm Message trùng: ghi nhận thống kê và thảo luận hạn chế.
- Từ 5% trở lên: thực hiện kiểm chứng bổ sung bằng Group-aware Cross-validation cho thực nghiệm Message-only vs Subject + Message.

Ngưỡng 5% là quy tắc vận hành của dự án, không phải tiêu chuẩn khoa học phổ quát.

Nếu Message-only được lựa chọn làm mô hình cuối, phải sử dụng cách chia dữ liệu có xét nhóm Message cả trong holdout train/test và Cross-validation, nhằm tránh cùng nội dung xuất hiện ở cả hai phía.

Khi sử dụng `StratifiedGroupKFold`, phải kiểm tra tỷ lệ lớp và kích thước thực tế của từng fold.

## 7. Support Vectors

Trình bày Support Vectors trong chương cơ sở lý thuyết để giải thích nguyên lý SVM.

Không yêu cầu trích xuất `support_vectors_`, `support_` hoặc `n_support_` từ `LinearSVC`.

Phần giải thích mô hình thực nghiệm tập trung vào `coef_`, `intercept_` và `decision_function()`.

## 8. Mô hình đối chiếu

Multinomial Naive Bayes không thuộc phạm vi bắt buộc.

Chỉ xem xét nếu giảng viên yêu cầu hoặc sau khi toàn bộ phần SVM đã hoàn thành.

Không thêm KNN, RBF SVM hoặc Deep Learning vào phạm vi chính.

## 9. Nguyên tắc cuối

Giữ nguyên:
- Dataset Enron-Spam.
- TF-IDF.
- LinearSVC.
- Ba nhóm thực nghiệm chính.
- Cấu trúc báo cáo năm chương.
- Phạm vi bài tập lớn Machine Learning mức trung bình.

Không tiếp tục mở rộng đặc tả nếu chưa có vấn đề kỹ thuật mới được xác minh.
