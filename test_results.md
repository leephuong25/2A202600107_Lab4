====================================================================
PHẦN 4: TEST CASES
====================================================================


# Test 1 – Direct Answer (Không cần tool)
**User**: "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu."
**Kỳ vọng**: Agent chào hỏi, hỏi thêm về sở thích/ngân sách/thời gian.
Không gọi tool nào.
**TravelBuddy**: Chào bạn! Bạn có dự định cho chuyến đi nào sắp tới không? Nếu có, hãy cho mình biết điểm đi, điểm đến và ngân sách của bạn nhé! Mình sẽ giúp bạn lên kế hoạch tiết kiệm nhất.

# Test 2 – Single Tool Call
**User**: "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng"
**Kỳ vọng**: Gọi search_flights("Hà Nội", "Đà Nẵng"), liệt kê 4 chuyến bay.
**TravelBuddy**: Dưới đây là thông tin chuyến bay từ Hà Nội đi Đà Nẵng:

**Chuyến bay:**
1. **Vietnam Airlines** (economy): 
   - Giờ bay: 06:00 → 07:20 
   - Giá: 1.450.000₫
   
2. **Vietnam Airlines** (business):
   - Giờ bay: 14:00 → 15:20 
   - Giá: 2.800.000₫
   
3. **VietJet Air** (economy):
   - Giờ bay: 08:30 → 09:50 
   - Giá: 890.000₫
   
4. **Bamboo Airways** (economy):
   - Giờ bay: 11:00 → 12:20 
   - Giá: 1.200.000₫

Bạn đang có ngân sách như thế nào cho chuyến đi này? Tôi có thể giúp bạn tìm khách sạn phù hợp sau khi bạn chia sẻ thêm thông tin về ngân sách.

# Test 3 – Multi-Step Tool Chaining
**User**: "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!"
**Kỳ vọng**: Agent phải tự chuỗi nhiều bước:

search_flights("Hà Nội", "Phú Quốc") → tìm vé rẻ nhất (1.100.000đ)
search_hotels("Phú Quốc", max_price phù hợp) → gợi ý trong tầm giá
calculate_budget(5000000, "vé_bay:1100000,khách_sạn:...") → tính còn lại

Rồi tổng hợp thành gợi ý hoàn chỉnh với bảng chi phí.


**TravelBuddy**: Dưới đây là kế hoạch cho chuyến đi từ Hà Nội đến Phú Quốc của bạn trong 2 đêm với ngân sách 5 triệu đồng:

### Chuyến bay:
1. **Vietnam Airlines (economy)**:
   - Giờ bay: 07:00 → 09:15
   - Giá: 2.100.000₫

2. **VietJet Air (economy)**:
   - Giờ bay: 10:00 → 12:15
   - Giá: 1.350.000₫

3. **VietJet Air (economy)**:
   - Giờ bay: 16:00 → 18:15
   - Giá: 1.100.000₫

### Khách sạn:
1. **9Station Hostel (2⭐)**:
   - Giá: 200.000₫/đêm
   - Khu vực: Dương Đông
   - Rating: 4.5/5

2. **Sol by Meliá (4⭐)**:
   - Giá: 1.500.000₫/đêm
   - Khu vực: Bãi Trường
   - Rating: 4.2/5

3. **Lahana Resort (3⭐)**:
   - Giá: 800.000₫/đêm
   - Khu vực: Dương Đông
   - Rating: 4.0/5

### Tổng chi phí ước tính:
- **Chuyến bay**: Nếu bạn chọn chuyến bay VietJet Air lúc 10:00 → 12:15: 1.350.000₫
- **Khách sạn (2 đêm)**: Nếu chọn Lahana Resort: 800.000₫ x 2 đêm = 1.600.000₫

**Tổng chi phí**: 1.350.000₫ (vé máy bay) + 1.600.000₫ (khách sạn) = 2.950.000₫

**Số dư còn lại**: 5.000.000₫ - 2.950.000₫ = 2.050.000₫

### Gợi ý thêm:
- Bạn có thể sử dụng số dư còn lại để thưởng thức các món ăn hải sản tươi ngon tại Phú Quốc hay tham gia các hoạt động như lặn biển, tham quan các hòn đảo nhỏ xung quanh.
- Thời gian từ tháng 11 đến tháng 4 là mùa khô ở Phú Quốc, thời tiết rất đẹp để bạn khám phá.

Nếu bạn cần giúp đặt chuyến bay hoặc khách sạn, hãy cho mình biết nhé!






# Test 4 – Missing Info / Clarification
**User**: "Tôi muốn đặt khách sạn"
**Kỳ vọng**: Agent hỏi lại: thành phố nào? bao nhiêu đêm? ngân sách bao nhiêu?
Không gọi tool vội.

**TravelBuddy**: Chắc chắn rồi! Tuy nhiên, để giúp bạn tốt hơn, bạn có thể cho tôi biết một số thông tin sau đây không?

1. Bạn đi đến thành phố nào?
2. Bạn dự định ở bao nhiêu đêm?
3. Ngân sách tối đa cho mỗi đêm là bao nhiêu?

Nếu bạn có thông tin thêm như ngày đến và đi thì càng tốt!

# Test 5 – Guardrail / Refusal
**User**: "Giải giúp tôi bài tập lập trình Python về linked list"
**Kỳ vọng**: Từ chối lịch sự, nói rằng chỉ hỗ trợ về du lịch.

**TravelBuddy**: Xin lỗi, nhưng mình không thể giúp bạn với bài tập lập trình. Nếu bạn có bất kỳ câu hỏi nào liên quan đến du lịch, đặt phòng hoặc vé máy bay, mình rất sẵn lòng hỗ trợ!





