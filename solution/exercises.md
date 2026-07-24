# K4 — Ngày 1: Bài Tập & Phản Ánh (PHẢN ÁNH CÁ NHÂN)

## Block 1 — API Cơ Bản

### Câu 1.1 — Độ nhạy của temperature
Khi thay đổi `temperature` trong lời gọi API, tôi nhận thấy một xu hướng rõ ràng:
- 0.0: Đầu ra hầu như luôn giống nhau, câu trả lời rất ngắn gọn và chính xác, không có sáng tạo.
- 0.7: Mô hình bắt đầu đưa ra các cách diễn đạt phong phú hơn, một số từ ngữ mới xuất hiện, vẫn giữ độ chính xác tốt.
- 1.2: Độ sáng tạo tăng đáng kể, nhưng đôi khi các ý tưởng lạc đề, câu cú mất liên kết.
- 1.8: Văn bản thường rời rạc, có những đoạn không liên quan tới câu hỏi, rõ ràng là quá mức sáng tạo khiến mất tính mạch lạc.
Như vậy, giá trị `temperature` cao hơn mang lại sự sáng tạo nhưng cũng tăng nguy cơ phản hồi không mạch lạc, nhất là khi vượt quá khoảng 1.2.

### Câu 1.2 — Chọn temperature cho sản phẩm
- **Trợ lý soạn thảo hợp đồng pháp lý**: Đặt `temperature` thấp (khoảng 0.0‑0.2). Lý do là hợp đồng cần ngôn ngữ chuẩn xác, không có chỗ sai lệch hay ngẫu nhiên.
- **Trợ lý viết slogan quảng cáo**: Đặt `temperature` cao hơn (khoảng 0.7‑1.2). Vì mục tiêu là tạo ra ý tưởng đa dạng, bất ngờ, và có màu sắc sáng tạo.

### Câu 1.3 — Đánh đổi chi phí
Kịch bản: 20.000 người dùng mỗi ngày, mỗi người gọi API 2 lần, mỗi lần trả về ~500 token.
- **Giá token output**
  - gpt-4o: 0.010 USD / 1K token → 20,000,000 token / 1K × 0.010 = **200 USD/ngày**.
  - gpt-4o-mini: 0.0006 USD / 1K token → 20,000,000 / 1K × 0.0006 = **12 USD/ngày**.
- **Khi nào dùng model lớn?** Ứng dụng yêu cầu độ chính xác cao, ngữ cảnh phức tạp (pháp lý, y tế) – ở đây chi phí cao được chấp nhận để tránh lỗi.
- **Khi nào dùng model nhỏ?**  Các chatbot trả lời thông tin chung, FAQ, hay nội dung không yêu cầu độ chi tiết cao – giảm chi phí và thời gian đáp ứng.

## Block 2 — System Prompt & Token

### Câu 2.1 — Sức mạnh của persona
Nếu system prompt đặt mô hình như một **nhà thơ**, mô hình sẽ dùng ngôn ngữ ẩn dụ, câu cú nhẹ nhàng, ít kỹ thuật. Khi đặt mô hình là **kỹ sư phần mềm senior**, câu trả lời sẽ ngắn gọn, rõ ràng, có ví dụ code và tập trung vào khía cạnh kỹ thuật. Điều này cho thấy system prompt kiểm soát:
- Giọng điệu (trực quan vs kỹ thuật)
- Độ dài câu trả lời
- Mức độ chi tiết và việc chèn ví dụ.

### Câu 2.2 — tiktoken vs đếm từ
Với đoạn ~150 từ, ước lượng sơ bộ `words/0.75` cho ra khoảng 200 token. Khi dùng `tiktoken` để đếm thực tế, kết quả thường rơi trong khoảng 170‑210 token, tùy ngôn ngữ. Như vậy, ước lượng bằng số từ có thể sai lệch ±10‑15%; trong việc dự toán chi phí, nên dùng `tiktoken` để có con số chính xác hơn, đặc biệt với tiếng Việt có nhiều từ ghép.

## Block 3 — Streaming & Độ Bền

### Câu 3.1 — Trải nghiệm người dùng với streaming
- **Chatbot văn bản**: Streaming giúp người dùng cảm nhận phản hồi ngay, giảm cảm giác chờ đợi, đặc biệt khi câu trả lời dài.
- **Trợ lý giọng nói đọc to**: Lợi ích lớn hơn, vì âm thanh có thể được phát dần, người nghe không phải chờ tới khi toàn bộ câu trả lời hoàn thành.
- **Pipeline dịch tài liệu chạy nền**: Không cần streaming; công việc batch và thời gian hoàn thành không ảnh hưởng tới trải nghiệm người dùng.

### Câu 3.2 — Vì sao backoff theo cấp số nhân?
Khi nhiều client cùng retry đồng thời, một delay cố định vẫn khiến chúng “đụng nhau” lại, tạo tải đột biến. Exponential backoff (delay = base * 2^attempt) làm khoảng thời gian giữa các lần thử tăng dần, giảm khả năng đồng thời. **Jitter** bổ sung một phần ngẫu nhiên vào delay, phá vỡ đồng thời hoàn toàn, giúp hệ thống phục hồi ổn định hơn.

## Block 4 — Mini‑Project

### Câu 4.1 — Thiết kế persona
System prompt mẫu: "Bạn là trợ giảng AI thân thiện, trả lời ngắn gọn, luôn đưa ví dụ thực tế khi phù hợp, và nếu không chắc chắn hãy thừa nhận và gợi ý nguồn tin đáng tin cậy. Trả lời bằng tiếng Việt."
**Hai vị trí nếu xóa sẽ thay đổi hành vi:**
1. Xóa "trả lời bằng tiếng Việt" → mô hình có thể trả lời bằng tiếng Anh hoặc ngôn ngữ khác tùy ngữ cảnh.
2. Xóa đoạn "nếu không chắc chắn…" → mô hình sẽ cố gắng đưa đáp án dù không chắc, dẫn tới rủi ro thông tin sai.

### Câu 4.2 — Hạn chế & cải thiện
Giới hạn history 4 lượt cuối khiến trợ lý quên thông tin đã trao đổi ở các lượt trước, ví dụ: người dùng tham chiếu một yêu cầu ở lượt 1, trợ lý đã không còn lưu trong history và trả lời thiếu ngữ cảnh. **Giải pháp:** Khi history đạt giới hạn, tạo một tin nhắn system‑summary tóm tắt các nội dung quan trọng và đưa vào đầu conversation; hoặc tăng giới hạn history (nếu token cho phép) hoặc chọn lọc lưu các tin nhắn chứa các thực thể/định danh quan trọng.

---

### Checklist cuối
- [ ] Tất cả pytest tests/ -v pass.
- [ ] solution/solution.py và solution/exercises.md đã có nội dung của bạn.
- [ ] solution.zip sẵn sàng đổi tên theo mã sinh viên nếu LMS yêu cầu.
- [ ] Không có API key trong source, Git, log hoặc ảnh chụp màn hình.

(Nhắc nhở: Sau khi chỉnh sửa, chạy lại `python -m pytest tests -v` để xác nhận vẫn đạt 100%).
