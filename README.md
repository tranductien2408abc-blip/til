# TIL — Today I Learned

<!-- TIL:BADGE:START -->
![TIL Count](https://img.shields.io/badge/TILs-4-brightgreen?style=flat-square)
<!-- TIL:BADGE:END -->
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)
![Auto Update](https://img.shields.io/badge/README-Auto--Updated-orange?style=flat-square)

> **EN:** A curated collection of bite-sized technical notes, tips, and lessons I learn every day while coding, debugging, and exploring new technologies.
>
> **VI:** Kho ghi chú ngắn gọn về những kiến thức, mẹo lập trình, lỗi đã xử lý và bài học thực tế tôi tích lũy mỗi ngày trong quá trình học và code.

---

## Quick Start / Cách sử dụng nhanh

### 1. Create a new TIL note / Tạo nhanh bài TIL mới

```bash
python scripts/new_til.py <category> "<title>"
```

Example / Ví dụ:

```bash
python scripts/new_til.py docker "Reduce image size with multi-stage builds"
python scripts/new_til.py git "Sửa commit message gần nhất với git commit --amend"
```

### 2. Update the Table of Contents / Cập nhật mục lục README

```bash
python scripts/update_readme.py
```

> **Note / Lưu ý:** GitHub Actions (`.github/workflows/update-readme.yml`) will also run this script automatically whenever you push new Markdown files to `main` (even when editing directly on GitHub Web or Mobile).

### 3. Templates & Conventions / Mẫu & Quy ước

- Note template / Mẫu bài viết: [TEMPLATE.md](./TEMPLATE.md)
- Writing & commit guide / Hướng dẫn viết & commit: [CONTRIBUTING.md](./CONTRIBUTING.md)

---

## Categories & Notes / Danh mục & Ghi chú

<!-- TIL:START -->
_Total: **4** notes across **4** categories / Tổng cộng: **4** ghi chú trong **4** chủ đề._

**Jump to / Danh mục:** [Docker (#1)](#docker) · [Git (#1)](#git) · [Kubernetes (#1)](#kubernetes) · [Linux (#1)](#linux)

### Docker

- [Clean Up Unused Docker Resources / Dọn rác Docker](./docker/clean-up-unused-docker-resources-don-rac-docker.md) — `2026-12-07`

### Git

- [Conventional Commits Basics / Quy ước Commit chuẩn](./git/conventional-commits-basics.md) — `2026-12-07`

### Kubernetes

- [Inspect Pod Logs and Events Quickly / Kiểm tra nhanh Logs và Events của Pod](./kubernetes/inspect-pod-logs-and-events.md) — `2026-12-07`

### Linux

- [Find Files by Name and Modification Time / Tìm kiếm file nhanh theo tên và thời gian sửa](./linux/find-and-filter-files-fast.md) — `2026-12-07`
<!-- TIL:END -->

---

## License / Giấy phép

Distributed under the [MIT License](./LICENSE).
