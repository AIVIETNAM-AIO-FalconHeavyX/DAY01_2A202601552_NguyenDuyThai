# K4 — Ngày 1: Bài Tập & Phản Ánh (GIẢI)

## Block 1 — API Cơ Bản

### Câu 1.1 — Độ nhạy của temperature
Gọi call_openai với temperature khác nhau ta thấy: ở temperature = 0.0 phản hồi rất ổn định, câu từ chính xác và lặp lại; ở 0.7 phản hồi tự nhiên, có vài lựa chọn từ ngữ sáng tạo hơn; ở 1.2 bắt đầu xuất hiện câu hơi bất ngờ, đôi khi lạc hướng; ở 1.8 nhiều khả năng văn bản trở nên ít mạch lạc và có nội dung không liên quan. Như vậy giá trị lớn làm tăng tính sáng tạo nhưng cũng tăng rủi ro mất mạch logic — sự kém mạch lạc rõ rệt hơn từ ~1.2–1.8.

### Câu 1.2 — Chọn temperature cho sản phẩm
- Trợ lý soạn thảo hợp đồng pháp lý: temperature thấp (0.0–0.2). Lý do: cần độ chính xác, nhất quán và tránh phát sinh nội dung sai lệch.
- Trợ lý viết slogan quảng cáo: temperature cao hơn (0.7–1.2). Lý do: cần ý tưởng sáng tạo, đa dạng ngôn ngữ và bất ngờ có thể là lợi thế.

### Câu 1.3 — Đánh đổi chi phí
Kịch bản: 20.000 người dùng * 2 lần/ngày * 500 token output mỗi lần = 20,000,000 token output/ngày.
- Với gpt-4o (output $0.010 / 1K token): 20,000,000/1000 * 0.010 = $200/ngày.
- Với gpt-4o-mini (output $0.0006 / 1K token): 20,000,000/1000 * 0.0006 = $12/ngày.
Trường hợp model lớn xứng đáng: ứng dụng pháp lý, y tế, nơi lỗi có hậu quả lớn và cần hiểu biết sâu, ngữ cảnh phức tạp. Trường hợp model nhỏ phù hợp: chatbot hỗ trợ thông tin chung, FAQ, hoặc trợ lý nội dung không chuyên, nơi chi phí và độ trễ là ưu tiên.

## Block 2 — System Prompt & Token

### Câu 2.1 — Sức mạnh của persona
System prompt kiểu "nhà thơ" làm cho giọng văn giàu hình ảnh, nhiều ẩn dụ và tránh thuật ngữ kỹ thuật; câu trả lời ngắn gọn mang tính cảm xúc. Còn "kỹ sư phần mềm senior" trả lời rõ ràng, mang tính kỹ thuật cao, có ví dụ code và cấu trúc luận điểm chặt chẽ. Từ đó thấy system prompt điều khiển: giọng điệu, độ dài, mức độ kỹ thuật, lựa chọn ví dụ (code hay ẩn dụ) và cách trình bày (kể chuyện vs kỹ thuật).

### Câu 2.2 — tiktoken vs đếm từ
(Ví dụ minh họa) Đoạn ~150 từ: ước lượng thô words/0.75 = 200 token. Dùng tiktoken có thể cho kết quả khác (thường trong khoảng 170–210 tuỳ ngôn ngữ và tokenization). Nếu ước lượng bằng words/0.75 có thể hơi thừa hoặc thiếu tuỳ ngôn ngữ — với tiếng Việt ước lượng thô có thể thừa nhẹ hoặc thiếu nếu nhiều từ ghép; do đó dùng tiktoken cho kế toán chi phí chính xác hơn. Kết luận: nên dùng tiktoken để dự toán chặt chẽ; ước lượng thô chỉ dùng khi không có công cụ đếm.

## Block 3 — Streaming & Độ Bền

### Câu 3.1 — Trải nghiệm người dùng với streaming
- (a) Chatbot văn bản: hưởng lợi vì cảm nhận độ trơn tru, người dùng thấy phản hồi ngay.
- (b) Trợ lý giọng nói đọc to phản hồi: hưởng lợi rất nhiều vì streaming cho phép bắt đầu nói ngay mà không phải chờ hoàn toàn.
- (c) Pipeline dịch tài liệu chạy ngầm ban đêm: ít cần streaming vì công việc chạy batch, latency không quan trọng.

### Câu 3.2 — Vì sao backoff theo cấp số nhân?
Exponential backoff giảm tải đột ngột (thundering herd) bằng cách kéo dài khoảng thời gian giữa các retry và phân tán lại nỗ lực theo thời gian; nếu nhiều client retry đồng thời với delay cố định thì vẫn đồng bộ và gây quá tải lặp lại. Kỹ thuật "jitter" thêm độ trễ ngẫu nhiên để phá vỡ sự đồng bộ hóa giữa các client (tránh cùng retry ở cùng một thời điểm), giúp giảm spike retry và cải thiện khả năng phục hồi.

## Block 4 — Mini-Project

### Câu 4.1 — Thiết kế persona
System prompt ví dụ:
"Bạn là một trợ giảng AI thân thiện, trình bày rõ ràng, ưu tiên giải thích ngắn gọn cho sinh viên, luôn đưa ví dụ thực tế khi phù hợp, và nếu không biết câu trả lời hãy thừa nhận giới hạn và gợi ý cách tìm nguồn tin chính xác. Trả lời bằng tiếng Việt."

Hai chỗ nếu xóa đi sẽ thay đổi hành vi:
1) Nếu xóa câu "trả lời bằng tiếng Việt" → model có thể trả lời bằng tiếng khác (tiếng Anh) tuỳ ngữ cảnh.
2) Nếu xóa đoạn "nếu không biết...thừa nhận giới hạn" → model có khuynh hướng tự tin đưa thông tin không chắc chắn thay vì cảnh báo, dẫn đến rủi ro lan truyền thông tin sai.

### Câu 4.2 — Hạn chế & cải thiện
Giới hạn history 4 lượt cuối có thể khiến trợ lý mất ngữ cảnh khi người dùng tham chiếu tới điều được nhắc ở lượt trao đổi sớm hơn (ví dụ: user mô tả một yêu cầu chi tiết ở lượt 1, sau 5 lượt user nói "the requirement ở trên" — trợ lý có thể quên chi tiết đó). Cách khắc phục: khi history dài, tóm tắt các lượt cũ thành một message system-summary và giữ summary này trong conversation (hoặc tăng giới hạn chọn lọc: giữ toàn bộ các message có chứa thực thể/cấu hình quan trọng). Tóm tắt tuần tự (rolling summary) thường là cách hiệu quả để giữ ý nghĩa mà tiết kiệm token.

---

Danh sách kiểm tra nộp bài:
- `python grade.py` — chấm tự động (nếu môi trường có pytest)
- Đã copy solution vào folder `solution/` (cả solution.py và exercises.md)


*Ghi chú:* Các câu trả lời trên nhằm mục tiêu hoàn thiện file exercises.md cho nộp bài; giảng viên có thể chấm chất lượng nội dung khi chấm tay.
