# Contributing & Writing Guide / Quy ước viết TIL

## Folder Structure / Cấu trúc thư mục

- Each top-level folder is a lowercase **category** (e.g., `git/`, `kubernetes/`, `linux/`, `python/`, `docker/`, `networking/`).
- File names use lowercase **kebab-case** ASCII without accents (e.g., `inspect-pod-logs-and-events.md`).
- Keep each note focused on **one concrete idea** (ideal reading time: 1–3 minutes).

*(Mỗi thư mục cấp 1 là một chủ đề viết thường; tên file dùng chữ thường nối bằng dấu `-`, không dấu. Mỗi bài chỉ tập trung vào 1 kiến thức/mẹo cụ thể để dễ tra cứu lại.)*

## Writing Style / Phong cách ghi chú

- You can write in **English**, **Vietnamese**, or **Bilingual (EN/VI)** — prioritize clarity and future-you readability.
- Always start the file with a single `# Title` heading (the auto-TOC script reads this line).
- Include runnable code snippets or commands whenever possible.
- Link official documentation or articles in `References`.

## Commit Message Convention / Quy ước Commit

Follow [Conventional Commits](https://www.conventionalcommits.org/):

- `til(<category>): add note about <topic>` — adding a new TIL entry
- `docs(<category>): refine <topic>` — updating or clarifying an existing note
- `chore: update scripts or workflow` — repository maintenance

Example / Ví dụ:

```bash
git add kubernetes/inspect-pod-logs-and-events.md README.md
git commit -m "til(kubernetes): add note about inspecting pod logs and events"
git push
```
