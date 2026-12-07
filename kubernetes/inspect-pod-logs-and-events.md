# Inspect Pod Logs and Events Quickly / Kiểm tra nhanh Logs và Events của Pod

- **Date / Ngày:** 2026-12-07
- **Tags:** `kubernetes`, `kubectl`, `debugging`

## Context / Vấn đề gặp phải

**EN:** When a Kubernetes Pod stays in `CrashLoopBackOff`, `Pending`, or `ImagePullBackOff`, looking only at `kubectl get pods` is not enough to find the root cause.

**VI:** Khi một Pod trong Kubernetes bị `CrashLoopBackOff`, `Pending` hay `ImagePullBackOff`, chỉ chạy `kubectl get pods` sẽ không đủ thông tin để biết nguyên nhân gốc rễ.

## Solution / Ghi chú chính

Combine `describe` (control plane & scheduling events) with `logs` (application output):

```bash
# 1. Check Pod events at the bottom of the output (image pull, OOMKilled, scheduling)
kubectl describe pod <pod-name> -n <namespace>

# 2. Stream current container logs
kubectl logs -f <pod-name> -n <namespace>

# 3. View logs of the PREVIOUS crashed container (crucial for CrashLoopBackOff!)
kubectl logs --previous <pod-name> -n <namespace>

# 4. Sort recent cluster events by timestamp
kubectl get events -n <namespace> --sort-by='.lastTimestamp'
```

**Tip / Mẹo:** Always try `--previous` first when a container restarts immediately — standard `kubectl logs` only shows the newly started instance.

## References / Tài liệu tham khảo

- [Kubernetes Docs — Debug Running Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/)
