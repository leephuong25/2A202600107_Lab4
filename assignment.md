3.  [cite_start]**Cấu hình:** Tạo file `.env` chứa `OPENAI_API_KEY`[cite: 17, 18].
4.  [cite_start]**Kiểm tra (Sanity Check):** Viết file `test_api.py` để đảm bảo gọi được model `gpt-4o-mini`[cite: 19, 24, 25].

---

## 🧠 PHẦN 1: THIẾT KẾ SYSTEM PROMPT (45 Phút)
[cite_start]Tạo file `system_prompt.txt` theo cấu trúc XML để định hình "não bộ" cho Agent[cite: 28]:

* [cite_start]**Persona:** Là trợ lý TravelBuddy thân thiện, am hiểu du lịch Việt Nam, nói chuyện tự nhiên[cite: 30, 31, 33].
* [cite_start]**Tools Instruction:** Chỉ dẫn Agent sử dụng 3 công cụ: `search_flights`, `Google Hotels`, và `calculate_budget`[cite: 38, 39, 40, 41, 42].
* [cite_start]**Response Format:** Trình bày kết quả theo cấu trúc: Chuyến bay, Khách sạn, Tổng chi phí, và Gợi ý thêm[cite: 44, 45, 46, 47, 48, 49].
* [cite_start]**Constraints (Rào cản):** Từ chối các yêu cầu không liên quan đến du lịch (như viết code, làm bài tập)[cite: 51, 52].

---

## 🛠 PHẦN 2: LẬP TRÌNH CUSTOM TOOLS (45 Phút)
Viết file `tools.py` để tạo "tay chân" cho Agent. [cite_start]Các công cụ cần có logic kết nối với nhau[cite: 57, 61, 62]:

1.  [cite_start]**`search_flights(origin, destination)`:** * Tra cứu trong `FLIGHTS_DB`[cite: 199, 209].
    * [cite_start]Cần xử lý tra cứu ngược chiều nếu không tìm thấy (ví dụ: tìm từ B đến A khi khách hỏi A đến B)[cite: 213, 275].
2.  [cite_start]**`Google Hotels(city, max_price_per_night)`:** * Lọc khách sạn theo thành phố và ngân sách[cite: 217, 224, 226].
    * [cite_start]Sắp xếp kết quả theo đánh giá (rating) giảm dần[cite: 228, 276].
3.  [cite_start]**`calculate_budget(total_budget, expenses)`:** * Parse chuỗi chi phí (ví dụ: "vé máy bay: 800000") để tính toán[cite: 236, 246, 277].
    * [cite_start]Cảnh báo nếu số tiền chi tiêu vượt quá ngân sách[cite: 244, 270].

---

## 🔄 PHẦN 3: TRIỂN KHAI LANGGRAPH (60 Phút)
[cite_start]Viết file `agent.py` để tạo vòng lặp quyết định của Agent[cite: 281, 283, 284]:

* [cite_start]**State:** Định nghĩa `AgentState` để lưu trữ danh sách tin nhắn[cite: 298, 299].
* [cite_start]**Nodes:** * `agent_node`: Nơi LLM nhận tin nhắn và quyết định gọi tool hoặc trả lời[cite: 305, 309].
    * [cite_start]`tool_node`: Thực thi các công cụ đã định nghĩa[cite: 320, 321].
* [cite_start]**Graph:** Kết nối các node bằng các cạnh (edges) và cạnh có điều kiện (`tools_condition`) để tạo luồng tư duy[cite: 318, 322, 324].

---

## 🧪 PHẦN 4: KIỂM THỬ (TEST CASES) (45 Phút)
[cite_start]Bạn cần chạy Agent và thử nghiệm 5 kịch bản sau[cite: 347, 349]:

| STT | Loại Test | Mô tả | Kỳ vọng |
| :--- | :--- | :--- | :--- |
| 1 | Câu hỏi trực tiếp | "Xin chào! Tôi muốn đi du lịch." | [cite_start]Chào hỏi, không gọi tool[cite: 351, 352, 353]. |
| 2 | Đơn công cụ | "Tìm chuyến bay Hà Nội - Đà Nẵng." | [cite_start]Gọi `search_flights`[cite: 354, 356, 357]. |
| 3 | **Chuỗi công cụ** | "Đi Phú Quốc, budget 5 triệu." | [cite_start]Gọi liên tiếp cả 3 tool để lên kế hoạch hoàn chỉnh[cite: 359, 360, 361]. |
| 4 | Thiếu thông tin | "Tôi muốn đặt khách sạn." | [cite_start]Hỏi lại thành phố/ngân sách, chưa gọi tool[cite: 368, 369, 370]. |
| 5 | Guardrail | "Giải bài tập Linked List." | [cite_start]Từ chối lịch sự[cite: 372, 373, 374]. |

---

## 📦 PHẦN 5: SẢN PHẨM BÀN GIAO
[cite_start]Nén file Zip đặt tên theo định dạng `MSSV_Lab4.zip` bao gồm[cite: 375]:
* `system_prompt.txt`
* `tools.py`
* `agent.py`
* `test_results.md` (Log kết quả của 5 test cases)

[cite_start]**Lưu ý chấm điểm:** Quan trọng nhất là việc Agent thực hiện được chuỗi nhiều bước (Multi-step) ở Test 3 và hệ thống Prompt hoạt động ổn định[cite: 375].