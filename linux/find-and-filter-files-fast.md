# Find Files by Name and Modification Time / Tìm kiếm file nhanh theo tên và thời gian sửa

- **Date / Ngày:** 2026-12-07
- **Tags:** `linux`, `cli`, `find`

## Context / Vấn đề gặp phải

**EN:** Quickly locating recently modified configuration files or large logs inside nested directories on Linux servers.

**VI:** Cần tìm nhanh các file cấu hình vừa được chỉnh sửa gần đây hoặc các file log có dung lượng lớn nằm sâu trong nhiều thư mục trên máy chủ Linux.

## Solution / Ghi chú chính

```bash
# Find all .yaml files (case-insensitive) under current directory
find . -type f -iname "*.yaml"

# Find files modified within the last 24 hours
find /var/log -type f -mtime -1

# Find files larger than 50MB and print their size
find / -type f -size +50M -exec ls -lh {} + 2>/dev/null
```

**Note / Lưu ý:**
- `-mtime -1`: less than 1 day ago (trong vòng 24 giờ qua).
- `2>/dev/null`: suppresses `Permission denied` noise (ẩn bớt lỗi không có quyền truy cập).

## References / Tài liệu tham khảo

- [GNU Findutils Manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
