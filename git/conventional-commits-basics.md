# Conventional Commits Basics / Quy ước Commit chuẩn

- **Date / Ngày:** 2026-12-07
- **Tags:** `git`, `workflow`, `best-practices`

## Context / Vấn đề gặp phải

**EN:** Writing random commit messages like `update`, `fix`, or `abc` makes Git history hard to read and search later.

**VI:** Viết commit message tùy tiện kiểu `update`, `fix`, `abc` khiến lịch sử Git rất khó đọc, khó tra cứu lại thay đổi khi dự án lớn dần.

## Solution / Ghi chú chính

Use the `<type>(<scope>): <short description>` format:

```text
feat(auth): add JWT refresh token endpoint
fix(api): handle null payload on user update
docs(readme): add local setup instructions
refactor(parser): simplify markdown heading regex
chore(ci): update checkout action to v4
til(git): add note on conventional commits
```

Common types / Các tiền tố hay dùng:
- `feat`: New feature / Thêm tính năng mới
- `fix`: Bug fix / Sửa lỗi
- `docs`: Documentation only / Chỉ sửa tài liệu
- `refactor`: Code restructure without behavior change / Tái cấu trúc code
- `test`: Add or update tests / Thêm hoặc sửa test
- `chore`: Tooling, dependencies, configs / Công cụ, cấu hình, bảo trì

## References / Tài liệu tham khảo

- [Conventional Commits Specification](https://www.conventionalcommits.org/)
