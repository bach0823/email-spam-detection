# Adapter cho dự án app học Python (dự án ngoài)

Các đường dẫn và lệnh dưới đây thuộc dự án app flashcard gốc, **không** có sẵn ở mọi repo.
Kiểm tra file tồn tại trước khi dùng. Dự án khác thì viết adapter riêng theo cùng các mục.
Đường dẫn tính từ gốc dự án đó.

## Source of truth
- `src/data/curriculum/stages/stage0.ts`–`stage9.ts`, `index.ts`, `walkthroughs.ts`,
  `walkthroughMapper.ts`, `types.ts`
- `src/data/annotatedNotebooks.json` (đối chiếu với `walkthroughs.ts`)
- Phần render: `FlashcardView.tsx`, `CardText.tsx`, `components/visuals/`, `LessonPlayer.tsx`,
  `RoadmapView.tsx`, `index.html`, `manifest.webmanifest`
- Notebook Transfer Lab: `Income Prediction`, `UrbanSound8K`. Stage 9 dùng
  `urbansound8k_cnn.ipynb`.

## Schema
- Trường thẻ: `term`, `meaning`, `why`, `signature`, `dataMechanism`, `beginnerGotcha`,
  `realWorldLink`, `exampleFromNotebook`, `exampleOutput`, `advancedNote`.
- `assesses` là kiến thức câu hỏi trực tiếp kiểm tra; `prerequisites` là kiến thức nền.
  Không suy diễn cái này từ cái kia.
- Trạng thái (`storage.ts`): `unseen`, `viewed`, `understood`, `needs_review`, `mastered`.
  Không gắn `mastered` chỉ vì một câu đúng hay một lần chuyển thẻ.
- Gắn `[Mở rộng]` là `Extension` trong `docs/curriculum_coverage_matrix.md`.

- Trường câu hỏi: `prompt`, `codeSnippet`, `codeTemplate`, `options`, `correctLines`,
  `explanation`. Soát khái niệm chưa dạy ở mọi trường này.

## Kiểm tra bao phủ (Stage 0–8)
- Không dùng `docs/curriculum_coverage_matrix.md` làm bằng chứng duy nhất; đối chiếu tài liệu
  thư viện, tác vụ thực tế và code/bài tập chạy được.
- `scripts/audit_learner_first.mjs` kiểm 3 tầng: `meaning`, `exampleFromNotebook`,
  `assesses ?? prerequisites`.
- Câu hỏi phải hợp lệ ở mọi dạng (`MCQ`, `Fill-in-the-blank`, `Reorder`, `Parameterized`,
  `Walkthrough`, `Module Quiz`, `Spiral Review`) và cả 3 chế độ roadmap (`all`,
  `income_prediction`, `urbansound8k`).
- Soát mâu thuẫn giữa `dataMechanism`/`beginnerGotcha` và `exampleFromNotebook`
  (ví dụ chạy trên toàn tập trong khi cảnh báo cấm rò rỉ).

## Lệnh
```bash
node scripts/audit_learner_first.mjs --strict
npx tsc --noEmit
npm run build
git diff --check
```
Kiểm thử trình duyệt bằng Playwright nếu có.
