# Clean Up Unused Docker Resources / Dọn rác Docker

- **Date / Ngày:** 2026-12-07
- **Tags:** `docker`, `cli`

## Context / Vấn đề gặp phải

<!-- Describe the context or problem briefly -->
# Kiểm tra Docker đang chiếm bao nhiêu dung lượng
docker system df

# Xóa container đã dừng, network không dùng và dangling images
docker system prune

# Xóa triệt để hơn (kể cả image không có container nào dùng)
docker system prune -a

## Solution / Ghi chú chính

```bash
# Add command, code snippet, or configuration here
```

## References / Tài liệu tham khảo

https://docs.docker.com/engine/manage-resources/pruning/
