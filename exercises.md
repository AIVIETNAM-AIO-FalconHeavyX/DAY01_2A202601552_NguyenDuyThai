# K4 — Ngày 1: Bài Tập & Phản Ánh
## Khám Phá LLM API | Phiếu Thực Hành

**Thời lượng:** 14h00–18h00
**Cách làm:** Trả lời từng câu ngay sau khi hoàn thành block tương ứng —
đừng để dồn hết về cuối buổi. Thay dòng `*Câu trả lời của bạn*` bằng câu
trả lời thật (chấm tự động sẽ đếm số câu đã trả lời).

---

## Block 1 — API Cơ Bản (trả lời sau Checkpoint 1)

### Câu 1.1 — Độ nhạy của temperature
Gọi `call_openai` với temperature 0.0, 0.7, 1.2 và 1.8 dùng prompt
**"Hãy kể cho tôi một sự thật thú vị về Hà Nội."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi? Ở mức nào phản hồi bắt đầu
kém mạch lạc?** (2–3 câu)
> Ở temperature thấp (0.0) câu trả lời rất quyết đoán và ít sáng tạo; ở 0.7 cân bằng giữa chính xác và sáng tạo. Ở 1.2 bắt đầu có các biến thể lạ và ở 1.8 phản hồi có thể mất mạch lạc. Tóm lại: càng tăng temperature càng sáng tạo nhưng nguy cơ kém mạch lạc tăng (thường rõ rệt từ ~1.2 trở lên).

### Câu 1.2 — Chọn temperature cho sản phẩm
**Bạn sẽ đặt temperature bao nhiêu cho trợ lý soạn thảo hợp đồng pháp lý,
và bao nhiêu cho trợ lý viết slogan quảng cáo? Giải thích khác biệt.**
> Trợ lý soạn thảo hợp đồng pháp lý: temperature rất thấp (0.0–0.2) để đảm bảo nhất quán và giảm nguy cơ sinh nội dung sai. Trợ lý viết slogan quảng cáo: temperature cao hơn (0.7–1.2) để khuyến khích sáng tạo và đa dạng ý tưởng. Khác biệt là do mục tiêu — pháp lý ưu tiên độ chính xác, marketing ưu tiên sáng tạo.

### Câu 1.3 — Đánh đổi chi phí
Kịch bản: 20.000 người dùng hoạt động mỗi ngày, mỗi người gọi API 2 lần,
mỗi lần trung bình ~500 token đầu ra.

**Ước tính chi phí mỗi ngày của model lớn so với model nhỏ cho workload này
(dựa trên bảng giá trong template). Nêu một trường hợp model lớn xứng đáng
với chi phí và một trường hợp model nhỏ là lựa chọn đúng:**
> Kịch bản: 20.000 người × 2 lần = 40.000 cuộc gọi/ngày; mỗi lần ~500 token output → 20.000.000 token/ngày = 20.000 (1K tokens) units.
> - gpt-4o (output 0.010 USD/1K): 20.000 × 0.010 = 200 USD/ngày.
> - gpt-4o-mini (output 0.0006 USD/1K): 20.000 × 0.0006 = 12 USD/ngày.
> Trường hợp model lớn xứng đáng: khi chất lượng/độ chính xác quan trọng (ví dụ tư vấn pháp lý, phân tích y tế, code generation phức tạp). Trường hợp chọn model nhỏ: khi throughput lớn và yêu cầu không quá phức tạp (hỗ trợ FAQ, gợi ý sản phẩm) để tối ưu chi phí.

---

## Block 2 — System Prompt & Token (trả lời sau Checkpoint 2)

### Câu 2.1 — Sức mạnh của persona
Gọi `chat_with_system_prompt` hai lần với cùng câu hỏi
**"Giải thích máy học (machine learning) là gì?"** nhưng hai system prompt
khác nhau:
- "Bạn là một nhà thơ, trả lời mọi thứ bằng hình ảnh ví von, tránh thuật ngữ."
- "Bạn là kỹ sư phần mềm senior, trả lời chính xác, có ví dụ code khi phù hợp."

**Hai phản hồi khác nhau như thế nào (giọng văn, độ dài, mức kỹ thuật)?
Từ đó rút ra system prompt điều khiển được những khía cạnh nào của phản hồi?**
(3–4 câu)
> Persona 'nhà thơ' sẽ trả lời bằng hình ảnh, ẩn dụ, giọng văn giàu cảm xúc và ít thuật ngữ; persona 'kỹ sư senior' trả lời trực tiếp, kỹ thuật hơn và thường kèm ví dụ code. System prompt điều khiển tone (giọng văn), mức độ kỹ thuật, cấu trúc phản hồi (ví dụ có hay không ví dụ/chi tiết), và độ dài/độ sáng tạo của câu trả lời.

### Câu 2.2 — tiktoken vs đếm từ
Chọn một đoạn văn tiếng Việt ~150 từ. So sánh số token theo `count_tokens`
(tiktoken) với ước lượng `số từ / 0.75` mà Part 1 đã dùng.

**Hai con số chênh nhau bao nhiêu phần trăm? Nếu dùng ước lượng thô để dự
toán ngân sách API cho ứng dụng tiếng Việt, bạn sẽ dự toán thiếu hay thừa —
và vì sao?**
> Với một đoạn ~150 từ, ước lượng thô (số từ / 0.75) cho kết quả khoảng 200 token; tiktoken có thể trả về giá trị khác ± khoảng 10% tùy nội dung. Do đó ước lượng thô có thể thiếu hoặc thừa tùy trường hợp; để an toàn khi lập ngân sách nên cộng biên an toàn (ví dụ +10–20%) hoặc dùng count_tokens thực tế để tính chính xác.

---

## Block 3 — Streaming & Độ Bền (trả lời sau Checkpoint 3)

### Câu 3.1 — Trải nghiệm người dùng với streaming
**Xét ba ứng dụng: (a) chatbot văn bản, (b) trợ lý giọng nói đọc to phản hồi,
(c) pipeline dịch tài liệu chạy ngầm ban đêm. Ứng dụng nào hưởng lợi nhiều
nhất từ streaming, ứng dụng nào không cần — và tại sao?** (1 đoạn văn)
> Trợ lý giọng nói (b) hưởng lợi nhiều nhất vì streaming cho phép bắt đầu phát âm ngay khi có phần đầu của phản hồi, giảm độ trễ cảm nhận; chatbot văn bản (a) cũng được lợi nhờ cảm giác phản hồi nhanh hơn; pipeline dịch chạy ngầm (c) không cần streaming vì nó chạy batch offline, ưu tiên throughput và độ chính xác hơn độ trễ tương tác.

### Câu 3.2 — Vì sao backoff theo cấp số nhân?
**Khi API quá tải và hàng nghìn client cùng retry, exponential backoff giúp
gì so với delay cố định? Tra cứu thêm: kỹ thuật "jitter" (thêm độ trễ ngẫu
nhiên) giải quyết vấn đề gì còn sót lại?**
> Exponential backoff tăng dần khoảng chờ giữa các lần retry, giúp phân tán lưu lượng retry theo thời gian và giảm áp lực đột ngột trên hệ thống so với delay cố định. Jitter (thêm độ trễ ngẫu nhiên) ngăn hiện tượng đồng bộ hoá các client (những client có cùng chu kỳ backoff) tạo đợt retry cùng lúc, từ đó giảm khả năng tái tạo đỉnh tải.

---

## Block 4 — Mini-Project (trả lời sau Checkpoint 4)

### Câu 4.1 — Thiết kế persona
**Viết lại system prompt bạn dùng cho trợ lý của mình. Chỉ ra 2 chỗ trong
prompt mà nếu xóa đi, hành vi trợ lý sẽ thay đổi rõ rệt — và mô tả thay đổi
đó:**
> System prompt (ví dụ): "Bạn là một trợ giảng AI thân thiện và chính xác cho khóa học AI. Trả lời bằng tiếng Việt, rõ ràng và ngắn gọn. Khi phù hợp, cung cấp ví dụ code Python ngắn (dưới 10 dòng). Luôn kiểm tra và nhắc người dùng về giả định quan trọng nếu câu hỏi cần dữ liệu ngoài ngữ cảnh."
> Hai chỗ nếu xóa sẽ thay đổi hành vi: (1) "Trả lời bằng tiếng Việt" — nếu xóa trợ lý có thể trả lời bằng tiếng khác; (2) "cung cấp ví dụ code Python ngắn" — nếu xóa trợ lý sẽ ít đưa ví dụ code, giảm tính thực hành.

### Câu 4.2 — Hạn chế & cải thiện
**Trợ lý của bạn giữ history 4 lượt cuối. Hãy mô tả một tình huống hội thoại
cụ thể mà giới hạn này khiến trợ lý trả lời sai/mất ngữ cảnh, và đề xuất một
cách khắc phục (ví dụ: tóm tắt các lượt cũ, tăng giới hạn có chọn lọc...):**
> Ví dụ gây lỗi: người dùng nêu các constraint chi tiết (A, B, C) ở lượt đầu, sau nhiều lượt chitchat trợ lý chỉ còn 4 lượt cuối và quên constraint B khi trả lời thiết kế — kết quả là đề xuất không thỏa yêu cầu.\
> Khắc phục: tóm tắt các lượt cũ thành một memory summary chứa các thông tin quan trọng (constraint, preference) và đưa summary này vào messages cố định, hoặc lưu long-term memory bên ngoài và inject khi cần; hoặc áp dụng selective retention (giữ đầy đủ những lượt chứa thông tin cấu trúc, cắt chitchat).

---

## Danh Sách Kiểm Tra Nộp Bài

- [ ] `python grade.py` — xem điểm tự động, mục tiêu ≥ 75/100
- [ ] Cả 4 checkpoint pytest đều pass
- [ ] Tất cả 9 câu trong file này đã được trả lời
- [ ] Đã copy bài làm vào folder `solution/`, push lên GitHub cá nhân và nộp link repo vào vlearn (theo hướng dẫn README)
