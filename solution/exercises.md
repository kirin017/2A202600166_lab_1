# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> *Khi temperature thấp 0.0, câu trả lời rất ổn định, giống nhau và mang tính chính xác cao. Khi tăng lên nội dung trở nên đa dạng hơn, sáng tạo hơn nhưng cũng dễ xuất hiện thông tin ít liên quan hoặc kém chính xác. Temperature càng cao thì độ ngẫu nhiên càng lớn.*

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> *Khoảng 0.2–0.4, vì chatbot hỗ trợ khách hàng cần câu trả lời ổn định, chính xác và nhất quán, không cần quá sáng tạo.*

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> *Tổng số token mỗi ngày ≈ 10,000 × 3 × 350 = 10.5 triệu token/ngày.
Với pricing thực tế, GPT-4o thường đắt hơn GPT-4o-mini khoảng 10–20 lần (tuỳ input/output), nên tổng chi phí cũng sẽ cao hơn trong khoảng này.*

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> *GPT-4o phù hợp cho các tác vụ cần độ chính xác cao, suy luận phức tạp như phân tích tài liệu pháp lý, y tế hoặc hỗ trợ lập trình. GPT-4o-mini phù hợp cho các tác vụ khối lượng lớn, yêu cầu nhanh và rẻ như chatbot CSKH, FAQ, hoặc xử lý nội dung đơn giản.*

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> *Streaming quan trọng khi cần trải nghiệm thời gian thực, ví dụ chatbot, trợ lý AI hoặc ứng dụng chat vì người dùng thấy phản hồi ngay lập tức, giảm cảm giác chờ đợi. Ngược lại, non-streaming phù hợp khi cần kết quả hoàn chỉnh để xử lý tiếp như gọi API backend, xử lý batch, hoặc khi UI không yêu cầu hiển thị từng phần nội dung.*


## Danh Sách Kiểm Tra Nộp Bài
- [ ] Tất cả tests pass: `pytest tests/ -v`
- [ ] `call_openai` đã triển khai và kiểm thử
- [ ] `call_openai_mini` đã triển khai và kiểm thử
- [ ] `compare_models` đã triển khai và kiểm thử
- [ ] `streaming_chatbot` đã triển khai và kiểm thử
- [ ] `retry_with_backoff` đã triển khai và kiểm thử
- [ ] `batch_compare` đã triển khai và kiểm thử
- [ ] `format_comparison_table` đã triển khai và kiểm thử
- [ ] `exercises.md` đã điền đầy đủ
- [ ] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
