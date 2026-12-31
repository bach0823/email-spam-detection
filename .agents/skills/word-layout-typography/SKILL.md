---
name: word-layout-typography
description: Quy chuẩn dàn trang tệp Microsoft Word (.docx), gồm Space Before/After, ngắt trang, bảng, ảnh và xử lý khoảng trống bất thường ở đầu, giữa, cuối trang. Dùng khi tạo hoặc sửa .docx, và khi người dùng phàn nàn về dòng trống, trang bị hụt, chữ bị giãn, bảng hoặc ảnh nhảy trang, trang chỉ còn vài dòng, thiếu số trang, hoặc mục lục sai số trang.
---

# Dàn trang và kiểm soát khoảng trống trong Word

Mục tiêu là loại bỏ khoảng trống **bất thường** mà không làm mất nội dung hay phá cấu trúc tài liệu.

## 1. Chọn chế độ trước khi làm

- **Tạo tài liệu mới:** áp dụng toàn bộ quy chuẩn bên dưới.
- **Sửa tài liệu có sẵn:** giữ template, font, lề và style của người dùng. Chỉ sửa chỗ gây lỗi. Lưu ra tệp mới. Không đổi thiết lập dàn trang toàn cục (như Widow control trên Normal) nếu nó không sửa lỗi nào. Được tự thu nhỏ hình để hết gap theo giới hạn ở mục 5, rồi báo lại. Hỏi trước khi đảo thứ tự nội dung, cắt chữ hoặc thu hình quá giới hạn.

**Trước khi sửa:** render bản gốc, ghi lại số trang, các trang có gap, footer và mục lục để so sánh sau.

**Khoảng trống cố ý, giữ nguyên:** trang bìa, cuối chương, trang trước phần bắt đầu trang mới, chỗ ký tên, dòng để điền, trang ngang dành cho bảng.

## 2. Space Before / After

Đặt khoảng cách trong **style** (Normal, Heading, List, Caption), hạn chế định dạng trực tiếp từng đoạn. Các số dưới đây là mặc định cho tài liệu mới.

| Style | Before | After |
|---|---|---|
| Normal | 0 pt | 6 pt |
| Heading 1 | 18 pt | 8 pt |
| Heading 2 | 12 pt | 6 pt |
| List | 0 pt | 6 pt, bật Contextual Spacing |
| Chữ trong ô bảng | 0 pt | 0 pt (ô nhiều đoạn có thể thêm 3 pt) |

- **Không dùng đoạn rỗng để giãn dòng.**
- **Gộp khoảng cách:** mặc định Word lấy giá trị lớn hơn giữa After của đoạn trên và Before của đoạn dưới. Nếu tệp bật `w:doNotUseHTMLParagraphAutoSpacing` trong `settings.xml` thì hai giá trị được cộng.
- **Bảng, border, shading:** khoảng cách ở điểm tiếp giáp có thể khác dự kiến. Render để kiểm tra rồi mới chỉnh, không trừ hao theo phỏng đoán.
- **Contextual Spacing:** bỏ khoảng cách giữa các đoạn **cùng style**. Đoạn đầu và cuối nhóm vẫn giữ khoảng cách với đoạn khác style. List Bullet đứng cạnh List Number không được gộp.

```python
from docx.oxml import OxmlElement

def bat_contextual_spacing(style):
    pPr = style.element.get_or_add_pPr()
    if pPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}contextualSpacing') is None:
        pPr.insert_element_before(
            OxmlElement('w:contextualSpacing'),
            'w:mirrorIndents', 'w:suppressOverlap', 'w:jc', 'w:textDirection',
            'w:textAlignment', 'w:textboxTightWrap', 'w:outlineLvl', 'w:divId',
            'w:cnfStyle', 'w:rPr', 'w:sectPr', 'w:pPrChange')
```

## 3. Đầu trang

- Để Word tự ngắt trang khi có thể.
- Khi một phần bắt buộc sang trang mới, đặt `page_break_before = True` và `space_before = 0` trên chính tiêu đề đó. Không đặt Page Break trong một đoạn riêng.
- `suppressTopSpacing` **không** dùng cho Space Before. Nó chỉ liên quan đến giãn dòng At least / Exactly ở dòng đầu trang.

## 4. Giữa trang

### Đoạn rỗng

`paragraph.text.strip() == ""` **không** đủ để xóa: đoạn chứa ảnh, ngắt trang hay ngắt section cũng có text rỗng. Dùng hàm dưới đây để liệt kê ứng viên, xem lại từng đoạn rồi mới xóa. Hàm cố ý thận trọng: chỉ xét phần thân (không xét ô bảng, header, footer) và bỏ qua mọi thứ không chắc chắn.

```python
from docx.oxml.ns import qn

def doan_rong_co_the_xoa(doc):
    """Trả về các phần tử w:p rỗng có thể xóa. Không tự xóa."""
    body = doc.element.body
    khoi = [e for e in body.iterchildren()
            if e.tag in (qn('w:p'), qn('w:tbl'), qn('w:sdt'), qn('w:sectPr'))]
    cam_trong_pPr = {qn(t) for t in (
        'w:sectPr', 'w:pageBreakBefore', 'w:numPr', 'w:pBdr',
        'w:shd', 'w:framePr', 'w:pPrChange')}
    noi_dung_trong = {qn(t) for t in (
        'w:rPr', 'w:t', 'w:tab', 'w:br', 'w:cr', 'w:lastRenderedPageBreak')}
    dinh_dang_hien = {qn(t) for t in ('w:u', 'w:highlight', 'w:shd', 'w:bdr')}

    def style_co_cau_truc(p):
        s = next((x.style for x in doc.paragraphs if x._p is p), None)
        while s is not None:
            pPr = s.element.pPr
            if pPr is not None and any(c.tag in cam_trong_pPr for c in pPr):
                return True
            s = s.base_style
        return False

    def rong(p):
        for con in p:
            if con.tag == qn('w:pPr'):
                if any(e.tag in cam_trong_pPr | {qn('w:ins'), qn('w:del')}
                       for e in con.iter()):
                    return False
            elif con.tag == qn('w:r'):
                for e in con:
                    if e.tag not in noi_dung_trong:
                        return False
                    if e.tag == qn('w:t') and (e.text or '').strip():
                        return False
                    if e.tag == qn('w:br') and e.get(qn('w:type')) in ('page', 'column'):
                        return False
                rPr = con.find(qn('w:rPr'))
                if rPr is not None and any(e.tag in dinh_dang_hien for e in rPr):
                    return False
            elif con.tag != qn('w:proofErr'):
                return False
        return not style_co_cau_truc(p)

    ket_qua = []
    for i, e in enumerate(khoi):
        if e.tag != qn('w:p') or not rong(e):
            continue
        truoc = khoi[i - 1].tag if i > 0 else None
        sau = khoi[i + 1].tag if i + 1 < len(khoi) else None
        # Sau bảng: giữ nếu đoạn này đang ngăn hai bảng hoặc kết thúc tài liệu
        if truoc == qn('w:tbl') and sau in (qn('w:tbl'), qn('w:sectPr'), None):
            continue
        # Chuỗi đoạn rỗng giữa hai bảng: giữ tất cả để người dùng tự xem
        j, k = i - 1, i + 1
        while j >= 0 and khoi[j].tag == qn('w:p') and rong(khoi[j]):
            j -= 1
        while k < len(khoi) and khoi[k].tag == qn('w:p') and rong(khoi[k]):
            k += 1
        if (j >= 0 and khoi[j].tag == qn('w:tbl') and
                (k >= len(khoi) or khoi[k].tag in (qn('w:tbl'), qn('w:sectPr')))):
            continue
        ket_qua.append(e)
    return ket_qua
```

Sau khi xem lại, xóa bằng `p.getparent().remove(p)`. Đoạn rỗng có thể đang là chỗ ký tên hoặc chỗ điền: những trường hợp này code không nhận ra được.

### Bảng

- Chiều cao hàng để tự động. Tạo độ thoáng bằng cell margin.
- Chia độ rộng cột theo lượng nội dung, tránh một cột quá hẹp làm hàng cao bất thường.

### Ảnh, biểu đồ, shape

- Ảnh lớn: đặt In line, riêng một đoạn căn giữa. Giãn dòng của đoạn đó không để Exactly, vì ảnh sẽ bị cắt.
- Ảnh nhỏ cần chữ bao quanh: dùng Square hoặc Top and Bottom, cách chữ khoảng 0,1 in.

### Khoảng trống ngang

- Đoạn căn đều (Justify) có Shift+Enter dễ làm chữ bị kéo giãn. Đổi thành ngắt đoạn hoặc căn trái.
- Canh cột bằng tab stop hoặc bảng, không dùng nhiều dấu cách hay nhiều tab.

## 5. Cuối trang

- **Widow control:** tài liệu mới thì bật. Tài liệu có sẵn thì giữ nguyên thiết lập cũ. Bật nó có thể kéo cả đoạn 2 dòng sang trang sau và làm trang tràn dài thêm.
- **Trang chỉ còn 1–3 dòng tràn sang** là lỗi phải xử lý, kể cả khi ngay sau đó là chương mới. Ưu tiên thu nhỏ nhẹ một hình ở các trang trước. Nếu cần, tắt Widow control riêng ở đoạn gây tràn. Mục tiêu là trang đó biến mất, không chỉ ngắn đi.
- `keep_with_next = True` cho tiêu đề, caption nằm trên bảng/hình, câu dẫn ngắn trước danh sách hoặc bảng. Caption nằm dưới hình thì đặt trên đoạn chứa hình. Không bật tràn lan: chuỗi dài sẽ kéo cả khối sang trang sau.
- `keep_together` chỉ dùng cho khối ngắn.
- **Bảng dài:** lặp hàng tiêu đề, không cho một hàng bị cắt đôi. Hàng nào cao gần nửa trang thì cho phép cắt, nếu không sẽ tạo khoảng trống lớn.
- **Bảng ngắn cần nằm trọn một trang:** bật `keep_with_next` cho các đoạn ở mọi hàng trừ hàng cuối.

```python
def dat_thuoc_tinh_hang(row, ten):  # ten: 'w:cantSplit' hoặc 'w:tblHeader'
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn(ten)) is None:
        trPr.append(OxmlElement(ten))
```

- **Ảnh bị đẩy sang trang sau** để lại gap (khoảng trên 1/4 trang): thu ảnh trên bản nháp, giữ tỷ lệ, thử lần lượt 95%, 90%, 85%, 80% và render sau mỗi mức. Lấy mức **lớn nhất** giải quyết được. Không xuống dưới 80% so với kích thước ban đầu và chữ trong hình vẫn phải đọc được. Không đạt thì giữ nguyên và báo người dùng các phương án.

```python
def thu_nho_hinh(shape, ty_le):  # shape: phần tử của doc.inline_shapes
    assert 0.8 <= ty_le <= 1
    w, h = shape.width, shape.height
    shape.width, shape.height = int(w * ty_le), int(h * ty_le)
```

Luôn thử từ tệp gốc, không thu chồng nhiều lần. Sửa lần lượt từ đầu tài liệu xuống, vì mỗi thay đổi làm các trang sau dịch chuyển.

## 6. Số trang (header / footer)

Kiểm tra **mọi section**. Nếu bật Different Odd & Even Pages thì phải có footer trang chẵn. Nếu bật Different First Page thì kiểm tra cả trang đầu.

```python
def bao_cao_footer(doc):
    print('Chẵn/lẻ khác nhau:', doc.settings.odd_and_even_pages_header_footer)
    for i, sec in enumerate(doc.sections):
        ds = {'lẻ/mặc định': sec.footer}
        if doc.settings.odd_and_even_pages_header_footer:
            ds['chẵn'] = sec.even_page_footer
        if sec.different_first_page_header_footer:
            ds['trang đầu'] = sec.first_page_footer
        for ten, f in ds.items():
            x = f._element.xml if not f.is_linked_to_previous else ''
            tt = 'nối với section trước' if not x else ('có PAGE' if 'PAGE' in x else 'KHÔNG có PAGE')
            print(f'Section {i + 1}, {ten}: {tt}')
```

"Nối với section trước" ở section 1 nghĩa là không có footer. Cách sửa:

- Không cần chẵn lẻ khác nhau (hai bên giống hệt, không in đối xứng): đặt `odd_and_even_pages_header_footer = False`. Kiểm tra header chẵn trước, vì nội dung của nó sẽ không còn hiện.
- Cần giữ: tạo footer chẵn có trường PAGE, cùng định dạng với footer lẻ.

Trang bìa không đánh số thì giữ nguyên.

## 7. Mục lục (làm sau cùng)

Chỉ cập nhật khi bố cục và số trang đã chốt. Gồm mục lục, danh mục hình và danh mục bảng.

- Nếu **thêm, xóa hoặc đổi tên** tiêu đề, caption: cần cập nhật toàn bộ trường trong Word (chọn mục lục, F9, Update entire table). Nói người dùng làm bước này nếu không tự làm được.
- Nếu **chỉ số trang đổi**: dùng hàm dưới đây để sửa số đã lưu, giữ nguyên định dạng. Số lấy từ bản render LibreOffice.
- **Sửa footer (mục 6) trước khi chạy hàm:** trang không có số sẽ bị báo là không tìm thấy.
- Các mục đứng trước `trang_bat_dau` (Lời cảm ơn, Danh mục…) hàm không tìm, phải kiểm tra tay.
- Không lưu đè tệp bằng cách mở rồi xuất lại qua LibreOffice, vì định dạng có thể đổi.

```python
import re, unicodedata
from docx.oxml.ns import qn

def cap_nhat_so_trang_muc_luc(doc, pdf_text, trang_bat_dau):
    """pdf_text: kết quả pdftotext -layout. trang_bat_dau: trang PDF (đếm từ 1)
    đầu tiên SAU các mục lục. Trả về (các số đã đổi, các mục không tìm thấy)."""
    def chuan(t):
        return re.sub(r'[\W_]', '', unicodedata.normalize('NFC', t))
    trang = pdf_text.split('\f')
    dong = [[chuan(l) for l in t.splitlines() if chuan(l) and '....' not in l] for t in trang]
    so_in = []
    for t in trang:
        cuoi = [l.strip() for l in t.splitlines() if l.strip()][-1:]
        so_in.append(cuoi[0] if cuoi and re.fullmatch(r'\d+|[ivxlcIVXLC]+', cuoi[0]) else None)
    body = doc.element.body
    bm = {b.get(qn('w:name')): b for b in body.iter(qn('w:bookmarkStart'))}

    def tim(ten):
        b = bm.get(ten)
        if b is None:
            return None
        p = b if b.tag == qn('w:p') else next(b.iterancestors(qn('w:p')), None)
        if p is None:
            p = b.getnext()
        khoa = chuan(''.join(x.text or '' for x in p.iter(qn('w:t'))))[:25]
        if not khoa:
            return None
        for gap in (False, True):  # ưu tiên khớp đúng chữ hoa, thường
            for i in range(trang_bat_dau - 1, len(trang)):
                for j in range(len(dong[i])):
                    doan = ''.join(dong[i][j:j + 3])
                    a, k = (doan.casefold(), khoa.casefold()) if gap else (doan, khoa)
                    if a.startswith(k):
                        return so_in[i]
        return None

    doi, thieu = [], []
    for p in body.iter(qn('w:p')):
        ten, trong_so = None, False
        for e in p.iter(qn('w:instrText'), qn('w:fldChar'), qn('w:t')):
            if e.tag == qn('w:instrText'):
                m = re.search(r'PAGEREF\s+(\S+)', e.text or '')
                if m:
                    ten = m.group(1)
            elif e.tag == qn('w:fldChar'):
                loai = e.get(qn('w:fldCharType'))
                if loai == 'separate' and ten:
                    trong_so = True
                elif loai == 'end':
                    ten, trong_so = None, False
            elif trong_so:
                moi = tim(ten)
                if moi is None:
                    thieu.append(ten)
                elif moi != e.text:
                    doi.append((ten, e.text, moi))
                    e.text = moi
                trong_so = False
    return doi, thieu
```

Sau khi sửa, render lại và đối chiếu từng dòng mục lục với trang thật. Mục nào nằm trong danh sách không tìm thấy thì kiểm tra tay.

## 8. Kiểm tra bắt buộc

python-docx không biết chỗ nào sang trang, nên phải render mới thấy khoảng trống.

```bash
soffice --headless --convert-to pdf output.docx
rm -f page-*.png
pdftoppm -png -r 80 output.pdf page
```

1. Xem **từng trang**: đầu, giữa, cuối trang, bảng, ảnh, số trang (cả trang chẵn). So với bản gốc: không được phát sinh gap hay trang tràn mới.
2. Sửa nguyên nhân, render lại và xem lại cả những trang phía sau.
3. Sau 3 vòng vẫn còn lỗi thì dừng và nói rõ chỗ nào còn lại, vì sao.
4. Đối chiếu số trang trong mục lục sau lần render cuối.
5. Khi báo cáo, liệt kê hình đã thu (mức bao nhiêu), lỗi có sẵn đã sửa, lỗi còn lại, và nói rõ đã kiểm tra bằng LibreOffice. Word có thể dàn trang hơi khác, nhất là khi thiếu font.

Nếu không render được, nói rõ là chưa kiểm tra bố cục.
