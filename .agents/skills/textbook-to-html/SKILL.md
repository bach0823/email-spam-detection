---
name: textbook-to-html
description: >
  Dùng skill này khi người dùng yêu cầu tổng hợp, số hóa, hoặc chuyển đổi kiến thức từ giáo trình,
  slide bài giảng, tài liệu học tập, sách giáo khoa hoặc tệp PDF/Docx/Markdown thành các trang web HTML
  tổng hợp bài giảng chuyên nghiệp, chuẩn sư phạm, hoạt động độc lập không cần file ảnh ngoại vi,
  tương thích responsive hoàn hảo trên di động và máy tính, tích hợp MathJax, TextArt và bài tập có lời giải chi tiết.
  Kích hoạt khi gặp các từ khóa: "tổng hợp giáo trình", "chuyển slide thành html", "tạo file bài giảng",
  "tóm tắt môn học", "tạo portal học tập", "tạo tài liệu ôn tập", "textbook to html".
---

# Textbook To HTML — Tổng Hợp Giáo Trình Thành Cổng Tri Thức HTML Chuyên Nghiệp

Skill này định nghĩa tiêu chuẩn và quy trình toàn diện để chuyển đổi tài liệu học thuật (sách giáo khoa, slide PowerPoint, giáo trình, bài tập) thành tài liệu HTML tương tác cao cấp, chuẩn sư phạm, hoạt động độc lập không phụ thuộc internet và tương thích hoàn hảo trên mọi thiết bị.

---

## I. NGUYÊN TẮC CỐT LÕI BẮT BUỘC (CORE INVARIANTS)

### 1. Nguyên Tắc "Zero External Image Dependency" (Không phụ thuộc ảnh ngoại vi)
- **Tuyệt đối KHÔNG dùng thẻ `<img>` trỏ tới file ảnh cục bộ ngoại vi** (như `img/fig1.png`, `images/tree.jpg`). Các tệp này sẽ bị hỏng hiển thị khi người học sao chép file HTML sang điện thoại, gửi qua mạng xã hội, hoặc lưu trữ độc lập.
- **Giải pháp thay thế trực quan**:
  - **Sơ đồ cấu trúc / Cây phân cấp / Cây quyết định / Lưu đồ thuật toán**: Sử dụng **TextArt / ASCII Art** được định dạng trong thẻ `<pre>` với `overflow-x: auto`, màu nền tối tương phản cao (`background: #0f172a; color: #38bdf8;` hoặc `#86efac`, `#fde047`) và font monospace.
  - **Biểu đồ toán học / Đồ thị phân phối / Hình vẽ vector**: Sử dụng **Inline SVG** nhúng trực tiếp trong mã HTML với thuộc tính `viewBox="0 0 W H"`, `style="width: 100%; max-width: ...; height: auto;"`.
  - **Bảng dữ liệu & So sánh**: Sử dụng bảng HTML chuẩn (`<table>`) được bọc trong container có thanh cuộn ngang mượt mà.

### 2. Nguyên Tắc Cân Bằng Cấu Trúc DOM (DOM Tree Balance Invariant)
- **Kiểm soát chặt chẽ thẻ đóng `</div>`**: Tuyệt đối không để sót thẻ đóng `</div>` mồ côi (stray closing tag).
- **Hậu quả nếu vi phạm**: Một thẻ `</div>` dư thừa sẽ đóng sớm thẻ `<section>`, `<main class="content-area">` hoặc `.layout-wrapper`, đẩy toàn bộ nội dung phía sau ra ngoài làm con trực tiếp của `<body>`. Điều này làm phá hủy toàn bộ hệ thống CSS Grid, làm mất thanh Sidebar trên Desktop và gây tràn ngang nghiêm trọng trên thiết bị di động.
- **Bắt buộc**: Luôn chạy công cụ kiểm tra tự động `TagBalanceAuditor` và chỉ bàn giao khi số lỗi thẻ đóng/mở bằng **0**.

### 3. Nguyên Tắc MathJax: Phân Định Rõ Ràng Display Math vs Inline Math
- **Công thức khối (Display Math - `$$...$$` hoặc `\[...\]`)**:
  ```css
  mjx-container[display="true"], .math-exp {
    display: block !important;
    max-width: 100% !important;
    overflow-x: auto !important;
    overflow-y: hidden !important;
    -webkit-overflow-scrolling: touch !important;
    margin: 0.75rem 0 !important;
  }
  ```
- **Công thức nội dòng (Inline Math - `$x$` hoặc `\(x\)`):**
  ```css
  mjx-container:not([display="true"]) {
    display: inline-block !important;
    max-width: 100% !important;
    vertical-align: -0.15em !important;
    margin: 0 0.15rem !important;
  }
  ```
  > [!CAUTION]
  > **TUYỆT ĐỐI CẤM**: Không bao giờ gán `display: block !important` cho bộ chọn bao quát `mjx-container` hoặc `.MathJax`. Việc này sẽ ép mọi công thức nằm trong câu văn ($c \in C_k$, $k-1$, $D$) rớt xuống thành từng dòng độc lập, bẻ vụn câu văn và phá hủy hoàn toàn giao diện!
- **Kỹ thuật sinh chuỗi trong Python**: Luôn dùng Raw String `r"""..."""` khi viết mã sinh tài liệu chứa công thức LaTeX để ngăn chặn các ký tự thoát vô tình biến thành mã điều khiển ASCII (`\frac` biến thành Form Feed `\x0c`, `\bar` biến thành Backspace `\x08`, `\right` biến thành `\r`).

### 4. Nguyên Tắc Responsive Mobile & Smart Navigation
- **Khóa tràn ngang an toàn**: Dùng `html, body { max-width: 100vw !important; overflow-x: clip !important; position: relative; }`. *(Dùng `clip` thay cho `hidden` để không làm mất ngữ cảnh cuộn của các phần tử ghim cố định)*.
- **Thanh điều hướng thông minh (Smart Reveal Topbar)**:
  - `.top-nav` sử dụng `position: fixed; top: 0; left: 0; right: 0; width: 100%;` kết hợp bù lề `body { padding-top: var(--nav-height, 56px); }`.
  - **Cuộn xuống**: Tự động trượt ẩn topbar (`transform: translateY(-100%)`) để người học có không gian đọc bài tối đa.
  - **Cuộn lên**: **Trượt hiện topbar ngay lập tức** (`transform: translateY(0)`), giúp người dùng truy cập menu, chuyển chương bất cứ lúc nào mà không cần kéo ngược lên đỉnh trang.
- **Cuộn neo đề mục (Smooth Scroll Margin)**:
  ```css
  html { scroll-behavior: smooth; }
  h2, h3, h4, .section-card, .exercise-box {
    scroll-margin-top: calc(var(--nav-height, 56px) + 1.25rem);
  }
  ```
- **Bảng dữ liệu trên điện thoại (Mobile Table UX)**:
  - **Selector chuẩn**: `table thead tr:first-child > th:first-child, table tbody tr > td:first-child { position: sticky !important; left: 0 !important; background: #fff !important; z-index: 2; white-space: nowrap !important; }`.
  - **Tuyệt đối TRÁNH `rowspan` trong bảng cuộn ngang**: Việc gộp ô `rowspan` sẽ khiến các dòng bên dưới không có cột 1, dẫn đến bộ chọn `:first-child` bắt nhầm cột 2 (nội dung) ghim cứng vào `left: 0`, gây chồng chéo và tê liệt thao tác vuốt. **Bắt buộc lặp lại giá trị cột 1 ở mọi hàng** hoặc phân nhóm bằng đường kẻ `border-top`.
  - **Độ rộng tối thiểu (Min-width)**: Các bảng nhiều cột chứa công thức toán phải có `style="min-width: 650px;"` (hoặc cao hơn) để các cột không bị ép méo khi cuộn. Bổ sung gợi ý vuốt `.table-scroll-hint`.

### 5. Nguyên Tắc Sơ Đồ Vector & Lightbox Modal (SVG Mobile Invariant)
- **Vấn đề co nhỏ chữ trên Mobile**: Tuyệt đối KHÔNG nhúng thẻ `<svg>` trần với `width: 100%` mà không có vùng cuộn bảo vệ nếu `viewBox` có chiều rộng $W \ge 650\text{px}$. Khi co xuống màn hình điện thoại ($320\text{px}$), tỷ lệ thu nhỏ $35\%$ sẽ biến chữ $12\text{px}$ thành $4\text{px}$, phá hủy hoàn toàn trải nghiệm đọc và làm mờ các thông số tensor/nhãn.
- **Tiêu chuẩn cấu trúc 3 lớp bắt buộc cho mọi sơ đồ SVG**:
  1. **Container chống co ép**: Luôn bọc `<svg>` trong cấu trúc `.svg-diagram-wrapper > .svg-diagram-scroll-area`:
     ```html
     <div class="svg-diagram-wrapper">
       <div class="diagram-top-bar">
         <span class="diagram-badge"><i class="fa-solid fa-project-diagram"></i> Tiêu đề sơ đồ</span>
         <div class="diagram-controls">
           <div class="diagram-scroll-hint"><i class="fa-solid fa-arrows-left-right"></i> Vuốt ngang xem chi tiết</div>
           <button class="diagram-fullscreen-btn" onclick="openDiagramModal(this)" title="Xem toàn màn hình"><i class="fa-solid fa-expand"></i> Phóng to</button>
         </div>
       </div>
       <div class="svg-diagram-scroll-area">
         <svg viewBox="0 0 W H">...</svg>
       </div>
       <div class="diagram-caption">Chú thích sơ đồ...</div>
     </div>
     ```
  2. **Quy tắc CSS bảo toàn độ nét trên Mobile**:
     ```css
     @media (max-width: 768px) {
       .svg-diagram-wrapper { padding: 0.85rem 0.5rem; }
       .svg-diagram-scroll-area svg {
         min-width: 760px !important;
         width: 760px !important;
       }
       .diagram-scroll-hint { display: inline-flex !important; }
       .mobile-flow-stepper { display: flex !important; }
     }
     ```
  3. **Cơ chế Lightbox Modal**: Đặt sẵn khung Modal `#diagramModal` ở cuối trang và các hàm JS `openDiagramModal` / `closeDiagramModal` hỗ trợ phóng to toàn màn hình và đóng bằng phím `Escape` hoặc chạm ra ngoài.
  4. **Sơ đồ luồng dạng thẻ dọc (Mobile-Native Flow Stepper)**: Với các pipeline tuần tự (như luồng dữ liệu, kiến trúc tensor, các bước tiền xử lý), bổ sung thêm khối `.mobile-flow-stepper` hiển thị độc quyền trên Mobile (`display: none` trên PC, `display: flex` trên Mobile) với mũi tên $\downarrow$ để người học lướt dọc dễ dàng bằng ngón tay cái.

### 6. Nguyên Tắc Khối Code Sư Phạm Gắn Liền Tại Chỗ (In-Place Pedagogical Code Invariant — "No Naked Core Code")

> [!IMPORTANT]
> **Triết lý cốt lõi: Không để Code trần (No Naked Code)**  
> Tuyệt đối KHÔNG dán một khối code phức tạp rồi bỏ mặc người học tự suy diễn. Đồng thời, **KHÔNG gom toàn bộ code thành một section riêng biệt khổng lồ ở cuối trang** gây nặng nề và đứt gãy mạch đọc. Code xuất hiện ở bước/mục nào thì được giải thích và mổ xẻ gắn liền ngay tại chỗ đó.

#### 1. Bộ Lọc Phân Loại Code (Giữ Trang Luôn Nhẹ & Tinh Gọn):

| Loại Đoạn Code | Tiêu Chí Nhận Diện | Quy Chuẩn Trình Bày |
| :--- | :--- | :--- |
| **Đoạn Code Phụ Trợ / Ngắn** | 1–3 dòng: `import`, gán siêu tham số (`lr=0.001`), khởi tạo biến đơn giản. | Dùng khối `<pre><code>` thông thường kèm **comment giải thích trực tiếp trên dòng code**. Tuyệt đối không làm bảng mổ xẻ để tránh loãng trang. |
| **Đoạn Code Cốt Lõi (Core Logic)** | $\ge 4$ dòng: Thuật toán, biến đổi tensor, forward/backward pass, hàm loss, xử lý mask, vòng lặp huấn luyện / suy luận. | **BẮT BUỘC áp dụng Cấu Trúc 4 Lớp Sư Phạm Gắn Liền Tại Chỗ**. |

#### 2. Cấu Trúc 4 Lớp Bắt Buộc Cho Đoạn Code Cốt Lõi:

1. **Lớp 1 — Hộp Ý Nghĩa Cả Đoạn (`.nb-purpose-box`)**:
   - Nằm ngay trước khối code.
   - Giải thích ngắn gọn (2–3 câu): *Đoạn code này giải quyết bài toán gì trong bước hiện tại? Đầu vào là gì và đầu ra kỳ vọng là gì?* (Không giải thích cú pháp ở đây).
2. **Lớp 2 — Khối Code Thực Thi (`.code-container` hoặc `In [N]` hàng)**:
   - Hiển thị code sạch, định dạng font monospace (`Fira Code`), có nút sao chép (`copy-btn`).
3. **Lớp 3 — Bảng Mổ Xẻ Cú Pháp Từng Dòng Lệnh (`.syntax-table`)**:
   - Bảng 2 cột đặt ngay bên dưới khối code:
     - **Cột 1 (Cú pháp)**: Dòng lệnh hoặc cụm lệnh trọng tâm trong thẻ `<code>`.
     - **Cột 2 (Cơ chế hoạt động)**: Giải thích cặn kẽ tham số, bản chất hàm, kích thước tensor biến đổi qua câu lệnh và lý do thiết kế.
4. **Lớp 4 — Kết Quả In Ra Thực Tế (`Out [N]` hoặc `.code-output-box`)**:
   - Console output thực tế: in ra kích thước tensor (`shape`), giá trị ma trận mẫu, nhật ký huấn luyện hoặc kết quả suy luận.

#### 3. Bộ CSS Tokens Chuẩn Bắt Buộc:

```css
/* Hộp ý nghĩa tổng thể (Lớp 1) */
.nb-purpose-box {
  background: #f0fdf4;
  border-left: 4px solid #16a34a;
  border-radius: 6px;
  padding: 0.85rem 1.15rem;
  margin: 0.75rem 0 1rem;
  font-size: 0.92rem;
  color: #14532d;
  line-height: 1.65;
}
.nb-purpose-box strong {
  color: #15803d;
  display: flex;
  align-items: center;
  gap: 0.4rem;
  margin-bottom: 0.35rem;
  font-size: 0.95rem;
}

/* Bảng mổ xẻ cú pháp (Lớp 3) */
.nb-line-breakdown { margin: 1rem 0 0.75rem; }
.nb-breakdown-title {
  font-weight: 700;
  color: #0284c7;
  margin-bottom: 0.5rem;
  display: flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.92rem;
}
.syntax-table {
  width: 100%;
  border-collapse: collapse;
  margin: 0.4rem 0 0.75rem;
  font-size: 0.86rem;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
}
.syntax-table th {
  background: #f8fafc;
  color: #334155;
  font-weight: 700;
  padding: 0.6rem 0.85rem;
  text-align: left;
  border-bottom: 2px solid #cbd5e1;
}
.syntax-table td {
  padding: 0.6rem 0.85rem;
  border-bottom: 1px solid #f1f5f9;
  vertical-align: top;
  line-height: 1.6;
}
.syntax-table tr:hover { background: #f8fafc; }
.syntax-table td:first-child { width: 32%; white-space: nowrap; color: #0f172a; }
.syntax-table td code {
  background: #f1f5f9;
  color: #1e293b;
  padding: 0.15rem 0.4rem;
  border-radius: 4px;
  font-family: 'Fira Code', monospace;
  font-size: 0.82rem;
}
```

#### 4. Quy Tắc Escape Token Đặc Biệt Trong HTML (HTML Token Escape Rule):

> [!CAUTION]
> **CẢNH BÁO LỖI DOM HIERARCHY**:  
> Khi mã nguồn chứa các token bao quanh bởi dấu ngoặc nhọn `<...>` như `<pad>`, `<sos>`, `<eos>`, `<unk>`, `<cls>`, `<sep>`, v.v., **`HTMLParser` sẽ hiểu nhầm đây là thẻ mở HTML** và báo lỗi tag mồ côi làm FAIL cổng kiểm định Master Gate (Check 1).  
> **Bắt buộc escape thành thực thể HTML**:  
> `<pad>` $\to$ `&lt;pad&gt;`, `<sos>` $\to$ `&lt;sos&gt;`, `<eos>` $\to$ `&lt;eos&gt;`, `<unk>` $\to$ `&lt;unk&gt;`.  
> Trong mọi script sinh HTML, luôn chạy bước quét và thay thế:
> ```python
> for tok, esc in [('<pad>', '&lt;pad&gt;'), ('<sos>', '&lt;sos&gt;'), ('<eos>', '&lt;eos&gt;'), ('<unk>', '&lt;unk&gt;')]:
>     html_str = html_str.replace(tok, esc)
> ```

---

## II. CẤU TRÚC SƯ PHẠM CHUẨN (PEDAGOGICAL STRUCTURE)

### 1. Profile 1: Comprehensive Course (Mặc định cho toàn diện giáo trình)

Mỗi file HTML tổng hợp giáo trình thông thường được tổ chức thành 4 tầng kiến thức chuẩn mực:

```mermaid
graph TD
    T1["Tầng 1: Hero Banner & Tóm Tắt Trực Quan<br><i>(Mục tiêu, Metadata, Key Takeaways)</i>"]
    T2["Tầng 2: Lý Thuyết Trọng Tâm & Khái Niệm<br><i>(Sections, Callouts, TextArt Flowcharts, So sánh)</i>"]
    T3["Tầng 3: Ví Dụ Minh Họa Từng Bước<br><i>(Step-by-step Tracing, Bảng chạy thuật toán thực tế)</i>"]
    T4["Tầng 4: Hệ Thống Bài Tập & Lời Giải Chi Tiết<br><i>(Exercise Boxes, Step-by-step Solution, Copyable Code)</i>"]
    
    T1 --> T2 --> T3 --> T4
```

1. **Tầng 1: Hero Banner**: Tiêu đề chương/bài, môn học, tác giả, thời lượng đọc dự kiến, thẻ tag chủ đề (`.hero-tag`), hộp tóm tắt các điểm trọng tâm (Key takeaways).
2. **Tầng 2: Lý Thuyết Cốt Lõi**: Đánh số thứ tự các đề mục rõ ràng (`h2` $\to$ `h3` $\to$ `h4`), hộp ghi chú phân màu (`.callout-info`, `.callout-warning`, `.callout-success`), thẻ so sánh dạng lưới (`.feature-card`).
3. **Tầng 3: Ví Dụ Minh Họa Từng Bước**: Trình bày trực quan từng vòng lặp (Iterations) bằng bảng số liệu thực nghiệm hoặc lưu đồ.
4. **Tầng 4: Hệ Thống Bài Tập Toàn Diện**: Mỗi bài tập bọc trong `.exercise-box`, có câu hỏi, lời giải chi tiết và khối code thực thi (Python/SQL) trong `.code-container` kèm nút Sao chép (`copy-btn`).

---

### 2. Profile 2: Algorithm & Math Focus (Chuyên sâu Lý thuyết & Toán học Thuật toán)

> [!TIP]
> **Khi nào kích hoạt Profile 2?**
> Kích hoạt khi tài liệu là bài giảng chuyên sâu về thuật toán/mô hình (như Deep Learning, Machine Learning, Tối ưu hóa) hoặc khi người học yêu cầu: *"tập trung lý thuyết/thuật toán"*, *"mảng tính toán"*, *"chỉ thuật toán"*.

Cấu trúc 4 tầng được tối ưu hóa đặc biệt cho tư duy toán học:
* **Tầng 1: Không Gian Bài Toán & Formula Cheat Sheet**:
  - Định nghĩa không gian đầu vào $\mathbf{x} \in \mathbb{R}^D$, không gian nhãn $l \in \{-1, +1\}$ hoặc $\mathbb{R}^C$.
  - Bảng ghi nhớ nhanh công thức toán học cốt lõi (Linear score, Decision rule, Update mechanics).
  - *Lược bỏ hoàn toàn bối cảnh lịch sử hoặc câu chuyện bên lề không phục vụ tính toán*.
* **Tầng 2: Cơ Chế Toán Học & Chứng Minh Đại Số**:
  - Biểu diễn vector mở rộng, tổng tuyến tính thuần nhất $y = \mathbf{w}^T \mathbf{x}$.
  - Ý nghĩa hình học của siêu phẳng quyết định $\mathbf{w}^T \mathbf{x} = 0$ và vector pháp tuyến $\mathbf{w}$ (trực quan hóa bằng **Inline SVG**).
  - Bản chất toán học của thuật toán cập nhật (tại sao cộng/trừ vector lại kéo điểm số dịch chuyển đúng hướng).
  - **Chứng minh lý thuyết & giới hạn**: Dẫn xuất biến đổi đại số chứng minh mâu thuẫn hệ phương trình (như bài toán XOR vô nghiệm) hoặc điều kiện hội tụ.
* **Tầng 3: Bảng Mô Phỏng Số Học (Numerical Trace Table)**:
  - Bảng chạy thực nghiệm trên tập dữ liệu số cụ thể (các tọa độ thực số, tính điểm số $y$, theo dõi sự thay đổi của vector trọng số qua từng bước).
* **Tầng 4: Hệ Thống 100% Bài Tập Toán Học (Math-Focused Exercises)**:
  - **Chỉ tập trung vào bài tập toán học**: Tính toán điểm số bằng tay, cập nhật vector theo sai số, tính toán số chiều và kích thước ma trận tham số $\mathbf{W}_{C \times D}$, và bài tập chứng minh đại số/hình học (khoảng cách đại số đến siêu phẳng $d = \frac{\mathbf{w}^T \mathbf{x} + b}{\|\mathbf{w}\|}$, tính bất biến tỷ lệ của trọng số).
  - **Tuyệt đối KHÔNG nhồi nhét khối code lập trình ứng dụng dài dòng** nếu người học không yêu cầu.

---

## III. MẪU BOILERPLATE HTML CHUẨN

```html
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes">
  <title>Tên Môn Học - Tên Chương</title>
  
  <!-- Fonts & Icons -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Fira+Code:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  
  <!-- MathJax Configuration -->
  <script>
    window.MathJax = {
      tex: {
        inlineMath: [['$', '$'], ['\\(', '\\)']],
        displayMath: [['$$', '$$'], ['\\[', '\\]']]
      }
    };
  </script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

  <style>
    :root {
      --primary: #2563eb;
      --primary-dark: #1e40af;
      --text-main: #0f172a;
      --text-muted: #475569;
      --bg-page: #f8fafc;
      --bg-card: #ffffff;
      --border-color: #e2e8f0;
      --nav-height: 56px;
      --radius: 12px;
      --radius-sm: 8px;
    }
    @media (max-width: 768px) {
      :root { --nav-height: 54px; }
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    html, body {
      max-width: 100vw !important;
      overflow-x: clip !important;
      position: relative;
    }
    body {
      font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      background-color: var(--bg-page);
      color: var(--text-main);
      line-height: 1.7;
      font-size: 16px;
      padding-top: var(--nav-height);
    }

    h2, h3, h4, .section-card, .exercise-box {
      scroll-margin-top: calc(var(--nav-height) + 1.25rem);
    }

    /* Smart Reveal Topbar */
    .top-nav {
      position: fixed;
      top: 0; left: 0; right: 0; width: 100%;
      z-index: 1000;
      background: rgba(255, 255, 255, 0.95);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid var(--border-color);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
      transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.3s ease;
      will-change: transform;
    }
    .top-nav.nav-hidden {
      transform: translateY(-100%);
      box-shadow: none;
    }
    .top-nav.nav-scrolled {
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    }
    .nav-container {
      max-width: 1400px;
      margin: 0 auto;
      padding: 0.75rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      height: var(--nav-height);
    }
    .brand-logo {
      display: flex; align-items: center; gap: 0.75rem;
      font-weight: 700; font-size: 1.15rem; color: var(--primary-dark);
      text-decoration: none;
    }
    .nav-links { display: flex; gap: 1.5rem; align-items: center; }
    .nav-link { text-decoration: none; color: var(--text-muted); font-weight: 500; }
    .nav-link.active { color: var(--primary); font-weight: 700; }
    .mobile-menu-btn { display: none; background: none; border: none; font-size: 1.25rem; cursor: pointer; }

    /* Layout Wrapper */
    .layout-wrapper {
      max-width: 1400px;
      margin: 1.5rem auto;
      padding: 0 1.5rem;
      display: grid;
      grid-template-columns: 280px 1fr;
      gap: 2rem;
      align-items: start;
    }
    .sidebar {
      position: sticky;
      top: calc(var(--nav-height) + 1.5rem);
      max-height: calc(100vh - var(--nav-height) - 3rem);
      overflow-y: auto;
      background: var(--bg-card);
      border-radius: var(--radius);
      border: 1px solid var(--border-color);
      padding: 1.5rem;
    }
    .content-area { min-width: 0; }

    /* Section Cards */
    .section-card {
      background: var(--bg-card);
      border-radius: var(--radius);
      border: 1px solid var(--border-color);
      padding: 2.25rem;
      margin-bottom: 2rem;
    }

    /* MathJax Invariants */
    mjx-container[display="true"], .math-exp {
      display: block !important;
      max-width: 100% !important;
      overflow-x: auto !important;
      overflow-y: hidden !important;
      -webkit-overflow-scrolling: touch !important;
      margin: 0.75rem 0 !important;
    }
    mjx-container:not([display="true"]) {
      display: inline-block !important;
      max-width: 100% !important;
      vertical-align: -0.15em !important;
      margin: 0 0.15rem !important;
    }

    /* SVG Diagram Wrappers & Mobile Touch-Scroll */
    .svg-diagram-wrapper {
      margin: 1.5rem 0;
      padding: 1.25rem;
      background: #ffffff;
      border-radius: var(--radius);
      border: 1px solid var(--border-color);
      text-align: center;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
      position: relative;
    }
    .svg-diagram-scroll-area {
      width: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      padding: 0.5rem 0;
    }
    .svg-diagram-scroll-area::-webkit-scrollbar { height: 6px; }
    .svg-diagram-scroll-area::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
    .svg-diagram-scroll-area svg {
      width: 100%;
      max-width: 840px;
      height: auto;
      display: block;
      margin: 0 auto;
    }
    .diagram-top-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.75rem;
      padding-bottom: 0.5rem;
      border-bottom: 1px dashed var(--border-color);
      flex-wrap: wrap;
      gap: 0.5rem;
    }
    .diagram-badge {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      font-size: 0.8rem;
      font-weight: 700;
      color: var(--primary-dark);
      background: #eff6ff;
      padding: 0.25rem 0.65rem;
      border-radius: 20px;
    }
    .diagram-controls { display: flex; align-items: center; gap: 0.5rem; }
    .diagram-scroll-hint {
      display: none;
      align-items: center;
      gap: 0.35rem;
      font-size: 0.76rem;
      color: #0284c7;
      background: #f0f9ff;
      border: 1px solid #bae6fd;
      padding: 0.2rem 0.55rem;
      border-radius: 12px;
      font-weight: 600;
      animation: pulseHint 2.5s infinite ease-in-out;
    }
    @keyframes pulseHint {
      0%, 100% { opacity: 1; transform: translateX(0); }
      50% { opacity: 0.8; transform: translateX(3px); }
    }
    .diagram-fullscreen-btn {
      background: #f8fafc;
      border: 1px solid var(--border-color);
      color: var(--text-muted);
      border-radius: var(--radius-sm);
      padding: 0.25rem 0.65rem;
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.35rem;
      transition: all 0.2s;
    }
    .diagram-fullscreen-btn:hover {
      background: #eff6ff;
      color: var(--primary);
      border-color: var(--primary);
    }
    .diagram-caption {
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-top: 0.75rem;
      font-style: italic;
    }

    /* Mobile Native Flow Stepper (Thẻ dọc cho mobile) */
    .mobile-flow-stepper {
      display: none;
      flex-direction: column;
      gap: 0.75rem;
      margin: 1rem 0 1.25rem 0;
      text-align: left;
    }
    .flow-step-card {
      background: #ffffff;
      border: 1px solid var(--border-color);
      border-left: 4px solid var(--primary);
      border-radius: var(--radius-sm);
      padding: 0.85rem 1rem;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }
    .flow-arrow-down {
      display: flex;
      justify-content: center;
      align-items: center;
      color: #94a3b8;
      font-size: 1rem;
      margin: -0.25rem 0;
    }

    /* Fullscreen Diagram Lightbox Modal */
    .diagram-modal-overlay {
      display: none;
      position: fixed;
      top: 0; left: 0; width: 100vw; height: 100vh;
      background: rgba(15, 23, 42, 0.88);
      backdrop-filter: blur(8px);
      z-index: 2000;
      padding: 1rem;
      box-sizing: border-box;
      justify-content: center;
      align-items: center;
    }
    .diagram-modal-overlay.active { display: flex; }
    .diagram-modal-content {
      background: #ffffff;
      border-radius: var(--radius);
      max-width: 95vw;
      max-height: 92vh;
      width: 950px;
      overflow: auto;
      padding: 1.5rem;
      position: relative;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.35);
    }
    .diagram-modal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
      padding-bottom: 0.75rem;
      border-bottom: 1px solid var(--border-color);
    }
    .diagram-modal-title { font-weight: 700; font-size: 1.1rem; color: var(--text-main); }
    .diagram-modal-close {
      background: #f1f5f9; border: none; width: 32px; height: 32px;
      border-radius: 50%; font-size: 1.25rem; cursor: pointer;
      display: flex; align-items: center; justify-content: center;
      color: var(--text-muted); transition: all 0.2s;
    }
    .diagram-modal-close:hover { background: #fee2e2; color: #ef4444; }
    .diagram-modal-body { overflow-x: auto; text-align: center; padding: 0.5rem 0; }
    .diagram-modal-body svg { min-width: 760px; width: 100%; height: auto; }

    /* Responsive Rules */
    @media (max-width: 1024px) {
      .layout-wrapper { grid-template-columns: 1fr; }
      .sidebar { display: none; }
      .mobile-fab-group { display: flex !important; }
    }
    @media (max-width: 768px) {
      .mobile-menu-btn { display: block; }
      .nav-links { display: none; }
      .section-card { padding: 1.25rem 1rem; }
      .svg-diagram-wrapper { padding: 0.85rem 0.5rem; }
      .svg-diagram-scroll-area svg {
        min-width: 760px !important;
        width: 760px !important;
      }
      .diagram-scroll-hint { display: inline-flex !important; }
      .mobile-flow-stepper { display: flex !important; }
    }
  </style>
</head>
<body>

  <!-- Smart Reveal Top Nav -->
  <nav class="top-nav">
    <div class="nav-container">
      <a href="index.html" class="brand-logo">
        <i class="fa-solid fa-graduation-cap"></i>
        <span>Portal Bài Giảng</span>
      </a>
      <button class="mobile-menu-btn" onclick="openNavDrawer()" aria-label="Mở menu"><i class="fa-solid fa-bars"></i></button>
      <div class="nav-links">
        <a href="index.html" class="nav-link">Trang chủ</a>
        <a href="#" class="nav-link active">Chương hiện tại</a>
      </div>
    </div>
  </nav>

  <!-- Main Content Structure -->
  <div class="layout-wrapper">
    <aside class="sidebar">
      <!-- Desktop Sidebar TOC -->
    </aside>

    <main class="content-area">
      <!-- Section Cards -->
      <section class="section-card">
        <!-- Content -->
      </section>
    </main>
  </div>

  <!-- Fullscreen Diagram Lightbox Modal -->
  <div class="diagram-modal-overlay" id="diagramModal" onclick="closeDiagramModal(event)">
    <div class="diagram-modal-content" onclick="event.stopPropagation()">
      <div class="diagram-modal-header">
        <div class="diagram-modal-title" id="diagramModalTitle"><i class="fa-solid fa-diagram-project"></i> Sơ Đồ Kiến Trúc Toàn Cảnh</div>
        <button class="diagram-modal-close" onclick="closeDiagramModal()" aria-label="Đóng">&times;</button>
      </div>
      <div class="diagram-modal-body" id="diagramModalBody"></div>
    </div>
  </div>

  <!-- Smart Top-Nav Reveal & Lightbox Modal Script -->
  <script>
    (function() {
      let lastScrollY = window.pageYOffset || document.documentElement.scrollTop;
      let ticking = false;
      const topNav = document.querySelector('.top-nav');
      if (!topNav) return;

      const SCROLL_THRESHOLD = 8;
      const TOP_ZONE = 60;

      function updateNav() {
        const currentScrollY = window.pageYOffset || document.documentElement.scrollTop;
        const diff = currentScrollY - lastScrollY;

        if (currentScrollY <= TOP_ZONE) {
          topNav.classList.remove('nav-hidden');
          topNav.classList.remove('nav-scrolled');
        } else {
          topNav.classList.add('nav-scrolled');
          if (diff > SCROLL_THRESHOLD) {
            topNav.classList.add('nav-hidden');
          } else if (diff < -SCROLL_THRESHOLD) {
            topNav.classList.remove('nav-hidden');
          }
        }
        lastScrollY = Math.max(0, currentScrollY);
        ticking = false;
      }

      window.addEventListener('scroll', function() {
        if (!ticking) {
          window.requestAnimationFrame(updateNav);
          ticking = true;
        }
      }, { passive: true });
    })();

    // Diagram Fullscreen Modal Functions
    function openDiagramModal(btn) {
      const wrapper = btn.closest('.svg-diagram-wrapper');
      if (!wrapper) return;
      const svg = wrapper.querySelector('svg');
      const caption = wrapper.querySelector('.diagram-caption');
      if (!svg) return;

      const modal = document.getElementById('diagramModal');
      const modalBody = document.getElementById('diagramModalBody');
      const modalTitle = document.getElementById('diagramModalTitle');

      if (caption && modalTitle) {
        modalTitle.innerHTML = '<i class="fa-solid fa-diagram-project"></i> ' + caption.innerText;
      }
      modalBody.innerHTML = svg.outerHTML;
      modal.classList.add('active');
      document.body.style.overflow = 'hidden';
    }

    function closeDiagramModal(event) {
      if (event && event.target && event.target.closest('.diagram-modal-content') && !event.target.classList.contains('diagram-modal-close')) {
        return;
      }
      const modal = document.getElementById('diagramModal');
      if (modal) {
        modal.classList.remove('active');
        document.body.style.overflow = '';
      }
    }

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') {
        closeDiagramModal();
      }
    });
  </script>
</body>
</html>
```

---

## IV. BỘ CÔNG CỤ TỰ NGHIỆM THU BẮT BUỘC (MASTER VERIFICATION GATE)

> [!CAUTION]
> **QUY TẮC BẤT DI BẤT DỊCH (THE IRON GATE MANDATE)**:
> Agent **TUYỆT ĐỐI KHÔNG ĐƯỢC** tuyên bố hoàn thành task hoặc bàn giao tệp cho người dùng khi chưa tự mình thực thi công cụ kiểm định tự động:
> ```bash
> python "<path-to-skill>/scripts/verify_html_portal.py" <thư_mục_hoặc_tệp_html>
> ```
> Kết quả kiểm tra bắt buộc phải đạt: **`Total Errors: 0`**. Nếu phát hiện bất kỳ lỗi nào, Agent phải tự sửa triệt để và chạy lại lệnh kiểm thử cho đến khi toàn bộ 7 cổng đều trả về `PASSED`.

### 1. Chi Tiết 7 Chốt Kiểm Soát Tự Động (The 7 Checkpoints)

| Chốt Kiểm Tra | Tên Trạm Kiểm Soát | Hành Vi & Lỗi Ngăn Chặn | Ngưỡng Cho Phép |
| :--- | :--- | :--- | :--- |
| **Check 1** | **DOM Hierarchy & Tag Balance** | Quét toàn bộ cây DOM bằng `HTMLParser`. Phát hiện thẻ đóng mồ côi (`</div>`), thẻ mở quên đóng, và đặc biệt là **`<main>` bị đóng sớm trước các `<section>`** (nguyên nhân gây sập CSS Grid và tràn lề mobile). | **0 lỗi** |
| **Check 2** | **Zero External Image Invariant** | Regex quét `<img\b[^>]*>`. Cấm hoàn toàn ảnh ngoại vi trỏ đường dẫn cục bộ; ép buộc chuyển hóa sang TextArt (`<pre>`) hoặc Inline SVG. | **0 thẻ `<img>`** |
| **Check 3** | **MathJax Inline vs Display CSS** | Phát hiện các CSS rule nguy hiểm dạng `mjx-container { display: block !important; }` bẻ vụn câu chữ; xác thực sự hiện diện của `mjx-container:not([display="true"]) { display: inline-block !important; }`. | **0 vi phạm** |
| **Check 4** | **Corrupted LaTeX Escape Codes** | Quét các ký tự điều khiển ASCII vô hình (`\x08` Backspace, `\x0c` FormFeed, `\r`, `\0`) do lập trình viên/Agent quên dùng raw string `r"""..."""` khi viết script sinh công thức toán học (`\frac`, `\bar`). | **0 ký tự lỗi** |
| **Check 5** | **Navigation & Mobile Viewport** | Xác nhận 4 trụ cột UX: `.top-nav` dùng `position: fixed`, script `Smart Top-Nav Reveal on Scroll Up` hoạt động, chống tràn ngang bằng `overflow-x: clip`, và neo đề mục `scroll-margin-top`. | **100% đạt chuẩn** |
| **Check 6** | **Relative Links Integrity** | Trích xuất toàn bộ `href` tương đối (chuyển chương, chuyển bài tập) và kiểm tra sự tồn tại vật lý của tệp đích trên ổ đĩa. Ngăn chặn liên kết chết (404). | **0 link hỏng** |
| **Check 7** | **JavaScript Syntax & Runtime Safety** | Phân tích cú pháp tất cả các khối `<script>` nội dòng qua engine Node.js / parser để đảm bảo không có lỗi cú pháp, lỗi ngoặc hay biến chưa khai báo. | **0 syntax error** |

### 2. Vị Trí Script Nghiệm Thu Tự Động
Script kiểm định hoàn chỉnh được đóng gói sẵn cùng skill tại:
`scripts/verify_html_portal.py`

Lệnh chạy mẫu:
```bash
python C:\Users\ASUS\.gemini\config\skills\textbook-to-html\scripts\verify_html_portal.py summarybaigiang
```
Khi đầu ra đạt:
```text
FINAL SUMMARY REPORT
========================================================
Total HTML files audited: N
Total Errors:   0
Total Warnings: 0

🎉 ALL VERIFICATION CHECKS PASSED! The HTML portal is 100% production-ready.
```
Lúc đó Agent mới được phép bàn giao sản phẩm cho người học.
