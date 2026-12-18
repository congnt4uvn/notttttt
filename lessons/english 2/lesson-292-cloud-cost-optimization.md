# Bài 292: Tối ưu chi phí đám mây (Cloud Cost Optimization)

> Ở **Bài 291** bạn đã học về quy trình và phê duyệt. Bài này giúp bạn **đọc và giải thích hóa đơn đám mây**, **đề xuất cách tiết kiệm chi phí**, **so sánh các phương án** và **thuyết phục quản lý/tài chính** trong công việc IT.

## 1. Từ vựng

### Chi phí (costs)

| Tiếng Anh | Nghĩa |
|---|---|
| **cost** | chi phí |
| **bill / invoice** | hóa đơn |
| **monthly spend** | chi tiêu hằng tháng |
| **budget** | ngân sách |
| **forecast** | dự báo |
| **cost breakdown** | bảng phân tích chi phí |
| **overspend** | chi vượt mức |
| **saving** | khoản tiết kiệm |
| **unexpected charge** | khoản phí bất ngờ |
| **pay-as-you-go** | trả theo mức dùng |
| **discount** | giảm giá |
| **billing alert** | cảnh báo hóa đơn |

### Tài nguyên (resources)

| Tiếng Anh | Nghĩa |
|---|---|
| **instance** | máy ảo, phiên bản máy chủ |
| **storage** | dung lượng lưu trữ |
| **bandwidth** | băng thông |
| **idle resource** | tài nguyên nhàn rỗi |
| **unused** | không được dùng |
| **oversized** | cấu hình quá lớn so với nhu cầu |
| **right-size** | điều chỉnh cấu hình cho vừa nhu cầu |
| **auto-scaling** | tự động co giãn |
| **reserved instance** | gói đặt trước (giá rẻ hơn, cam kết lâu dài) |
| **tag** | nhãn gắn cho tài nguyên |
| **shut down** | tắt |
| **delete** | xóa |

### Hành động (actions)

| Tiếng Anh | Nghĩa |
|---|---|
| **reduce / cut** | giảm, cắt giảm |
| **optimize** | tối ưu |
| **monitor** | theo dõi |
| **track** | theo dõi, truy vết |
| **review** | rà soát |
| **allocate** | phân bổ |
| **commit to** | cam kết sử dụng |
| **migrate** | chuyển đổi, di dời |
| **compare** | so sánh |
| **justify** | giải trình, chứng minh là hợp lý |
| **trade-off** | sự đánh đổi |
| **return on investment (ROI)** | lợi tức đầu tư |

## 2. Mẫu câu

**Nói về hóa đơn**
- Our cloud bill went up this month. — Hóa đơn đám mây của chúng ta tăng trong tháng này.
- Can you send me the cost breakdown? — Bạn gửi tôi bảng phân tích chi phí được không?
- Which service costs the most? — Dịch vụ nào tốn nhiều nhất?
- We spent $12,000 last month. — Tháng trước chúng ta đã chi 12.000 đô.
- There is an unexpected charge on the invoice. — Có một khoản phí bất ngờ trên hóa đơn.
- We went over budget by 15 percent. — Chúng ta vượt ngân sách 15 phần trăm.
- Our monthly spend is much higher than we forecast. — Chi tiêu hằng tháng cao hơn nhiều so với dự báo.
- Who is paying for this account? — Ai đang trả tiền cho tài khoản này?

**Tìm lãng phí**
- Let's look for idle resources. — Hãy tìm các tài nguyên nhàn rỗi.
- This server has been running for months, but nobody uses it. — Máy chủ này chạy mấy tháng rồi mà không ai dùng.
- Some instances are oversized for our needs. — Một số máy ảo quá lớn so với nhu cầu của chúng ta.
- The CPU usage is only 5 percent. — Mức dùng CPU chỉ có 5 phần trăm.
- We are paying for storage we don't need. — Chúng ta đang trả tiền cho dung lượng không cần.
- Old snapshots are taking up a lot of space. — Các bản sao lưu cũ đang chiếm nhiều dung lượng.
- Resources without tags are hard to track. — Tài nguyên không có nhãn rất khó truy vết.
- Why is the test environment running at night? — Sao môi trường thử nghiệm vẫn chạy vào ban đêm?

**Đề xuất tiết kiệm**
- We should shut down the test servers at night. — Chúng ta nên tắt các máy chủ thử nghiệm vào ban đêm.
- We could right-size these instances. — Chúng ta có thể điều chỉnh các máy ảo này cho vừa nhu cầu.
- Why don't we use auto-scaling instead of running extra servers all the time? — Sao chúng ta không dùng auto-scaling thay vì chạy thêm máy chủ liên tục?
- I suggest moving old data to cheaper storage. — Tôi đề xuất chuyển dữ liệu cũ sang nơi lưu trữ rẻ hơn.
- It would be better to buy reserved instances. — Sẽ tốt hơn nếu mua gói đặt trước.
- We had better set up a billing alert. — Tốt hơn hết chúng ta nên cài cảnh báo hóa đơn.
- Let's delete the files we no longer need. — Hãy xóa những tệp chúng ta không còn cần nữa.
- This change could save us about $2,000 a month. — Thay đổi này có thể giúp tiết kiệm khoảng 2.000 đô mỗi tháng.

**So sánh phương án**
- Option A is cheaper than option B. — Phương án A rẻ hơn phương án B.
- Reserved instances are not as flexible as pay-as-you-go. — Gói đặt trước không linh hoạt bằng trả theo mức dùng.
- The more we use, the more we pay. — Chúng ta dùng càng nhiều thì trả càng nhiều.
- The cheapest option is not always the best one. — Phương án rẻ nhất không phải lúc nào cũng tốt nhất.
- What is the trade-off? — Sự đánh đổi là gì?
- The new plan costs less, but it has fewer features. — Gói mới rẻ hơn nhưng ít tính năng hơn.
- Compared to last year, our costs are 20 percent lower. — So với năm ngoái, chi phí của chúng ta thấp hơn 20 phần trăm.
- Rather than buying more servers, let's optimize the code. — Thay vì mua thêm máy chủ, hãy tối ưu mã nguồn.

**Thuyết phục và giải trình**
- Let me explain why we need this budget. — Để tôi giải thích vì sao chúng ta cần khoản ngân sách này.
- The investment will pay for itself in six months. — Khoản đầu tư sẽ tự hoàn vốn trong sáu tháng.
- As long as we monitor usage, we can avoid overspending. — Miễn là chúng ta theo dõi mức dùng, chúng ta có thể tránh chi vượt.
- I'll send a monthly cost report to the finance team. — Tôi sẽ gửi báo cáo chi phí hằng tháng cho phòng tài chính.
- Could you approve this change by Friday? — Bạn duyệt thay đổi này trước thứ Sáu được không?
- Each team is responsible for its own cloud costs. — Mỗi nhóm chịu trách nhiệm về chi phí đám mây của mình.
- The risk is low, and the savings are significant. — Rủi ro thấp mà khoản tiết kiệm lại đáng kể.
- We'll review the results again next quarter. — Chúng tôi sẽ xem lại kết quả vào quý sau.

## 3. Ngữ pháp

### a. Đưa ra đề xuất (should / could / had better / why don't we)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **should + V** (nên) | We **should** delete unused servers. | Chúng ta nên xóa các máy chủ không dùng. |
| **could + V** (có thể, gợi ý nhẹ) | We **could** move the files to cheaper storage. | Chúng ta có thể chuyển tệp sang nơi lưu trữ rẻ hơn. |
| **had better + V** (tốt hơn hết nên, khẩn cấp) | We **had better** set up an alert. | Tốt hơn hết chúng ta nên cài cảnh báo. |
| **Why don't we + V?** | **Why don't we** review the bill together? | Sao chúng ta không cùng xem hóa đơn? |
| **I suggest + V-ing** | I **suggest using** reserved instances. | Tôi đề xuất dùng gói đặt trước. |
| **It would be better to + V** | It **would be better to** wait. | Sẽ tốt hơn nếu chờ. |

> Sau **suggest** dùng **V-ing**, không dùng *to + V*: ✗ *I suggest to use...* → ✓ *I suggest using...*
>
> Phủ định: **shouldn't**, **had better not** (*We had better not ignore this.*).

### b. So sánh hơn và so sánh nhất

| Loại | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| **Tính từ ngắn** | adj + **-er** + **than** | This plan is **cheaper than** that one. | Gói này rẻ hơn gói kia. |
| **Tính từ dài** | **more** + adj + **than** | This tool is **more expensive than** the old one. | Công cụ này đắt hơn công cụ cũ. |
| **Bằng nhau** | **as** + adj + **as** | Storage is **as important as** speed. | Lưu trữ quan trọng bằng tốc độ. |
| **Không bằng** | **not as** + adj + **as** | It is **not as fast as** the new one. | Nó không nhanh bằng cái mới. |
| **Nhất (ngắn)** | **the** + adj-**est** | This is **the cheapest** option. | Đây là phương án rẻ nhất. |
| **Nhất (dài)** | **the most** + adj | It is **the most reliable** option. | Đây là phương án đáng tin cậy nhất. |
| **Càng... càng...** | **The** + so sánh hơn, **the** + so sánh hơn | **The more** we use, **the more** we pay. | Dùng càng nhiều, trả càng nhiều. |

> Bất quy tắc: good → **better** → **the best**; bad → **worse** → **the worst**.
>
> Nhấn mạnh: **much / a lot / slightly + so sánh hơn** (*much cheaper*, *slightly slower*).

### c. Nói về số lượng, phần trăm và mức thay đổi

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **by + số** (mức chênh lệch) | Costs went up **by 15 percent**. | Chi phí tăng 15 phần trăm. |
| **from ... to ...** | The bill rose **from $8,000 to $12,000**. | Hóa đơn tăng từ 8.000 lên 12.000 đô. |
| **to + số** (đạt mức) | We cut costs **to $5,000**. | Chúng tôi giảm chi phí xuống còn 5.000 đô. |
| **per month / a month** | It costs $300 **per month**. | Nó tốn 300 đô mỗi tháng. |
| **about / around / nearly / over** | We saved **nearly** $2,000. | Chúng tôi tiết kiệm gần 2.000 đô. |
| **fewer / less** | **Fewer** servers, **less** cost. | Ít máy chủ hơn, chi phí thấp hơn. |

> **fewer** + danh từ đếm được (*fewer servers*); **less** + danh từ không đếm được (*less money, less storage*).

### d. instead of / rather than / as long as

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **instead of + V-ing / N** | We use auto-scaling **instead of** adding servers. | Chúng tôi dùng auto-scaling thay vì thêm máy chủ. |
| **rather than + V** | I'd **rather** wait **than** pay more. | Tôi thà chờ còn hơn trả thêm. |
| **as long as + mệnh đề** (miễn là) | **As long as** usage stays low, the cost is fine. | Miễn là mức dùng vẫn thấp thì chi phí ổn. |
| **provided that** (trang trọng) | We'll approve it **provided that** you send a report. | Chúng tôi sẽ duyệt miễn là bạn gửi báo cáo. |

## 4. Hội thoại mẫu

**Hóa đơn tăng bất ngờ:**

> **Finance:** Hi Minh, our cloud bill went up by 30 percent this month. Do you know why?
>
> **Minh:** Let me check the cost breakdown. Ah, the storage cost is much higher than last month.
>
> **Finance:** Why is that?
>
> **Minh:** The team created many test databases and forgot to delete them.
>
> **Finance:** Could you clean them up?
>
> **Minh:** Sure. I'll delete them today and send you the new numbers on Friday.

**Tìm tài nguyên nhàn rỗi:**

> **Lan:** Look at this report. The CPU usage of this server is only 5 percent.
>
> **Tom:** It's oversized. We should right-size it.
>
> **Lan:** Who is using it?
>
> **Tom:** Nobody, I think. It has no tag, so it's hard to know the owner.
>
> **Lan:** Why don't we ask in the team chat before we shut it down?
>
> **Tom:** Good idea. If nobody replies by Monday, I'll turn it off.

**So sánh gói đặt trước và trả theo mức dùng:**

> **Hà:** Should we buy reserved instances?
>
> **Đức:** They are cheaper than pay-as-you-go, but they are not as flexible.
>
> **Hà:** What is the trade-off?
>
> **Đức:** We have to commit for one year. The longer the commitment, the bigger the discount.
>
> **Hà:** Our usage is stable, so I think it's worth it.
>
> **Đức:** I agree. As long as the usage stays the same, we'll save about $2,000 a month.

**Thuyết phục quản lý:**

> **Anna:** I'd like to propose a small change to our servers.
>
> **Manager:** Go ahead.
>
> **Anna:** We run extra servers all day. I suggest using auto-scaling instead.
>
> **Manager:** How much can we save?
>
> **Anna:** Around 25 percent. The risk is low, and the investment will pay for itself in two months.
>
> **Manager:** OK. Please send me a short report, and I'll approve it.

**Cài cảnh báo hóa đơn:**

> **Nam:** We went over budget again last month.
>
> **Linh:** We had better set up a billing alert.
>
> **Nam:** What should the limit be?
>
> **Linh:** Let's set it at 80 percent of the monthly budget.
>
> **Nam:** Who will receive the alert?
>
> **Linh:** Me and the team leads. Each team is responsible for its own costs.

**Báo cáo kết quả sau một quý:**

> **Hoa:** Here is the cost report for this quarter.
>
> **Manager:** How are the numbers?
>
> **Hoa:** Compared to last quarter, we cut costs from $12,000 to $9,000 a month.
>
> **Manager:** That's great. What was the most effective change?
>
> **Hoa:** Shutting down the test servers at night. It saved more than moving the data.
>
> **Manager:** Excellent. Let's review it again next quarter.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. idle resource → **tài nguyên nhàn rỗi**
2. right-size → **điều chỉnh cấu hình cho vừa nhu cầu**
3. forecast → **dự báo**
4. pay-as-you-go → **trả theo mức dùng**
5. trade-off → **sự đánh đổi**
6. billing alert → **cảnh báo hóa đơn**

**Bài 2.** Chọn **should**, **could**, **had better** hoặc **Why don't we** (có thể có nhiều đáp án đúng, chọn hợp nhất):
1. We ___ set up an alert right now, or the bill will keep growing. (khẩn cấp) → **had better**
2. ___ review the bill together? → **Why don't we**
3. We ___ delete the old snapshots. (nên) → **should**
4. We ___ move the data to cheaper storage. (gợi ý nhẹ) → **could**

**Bài 3.** Viết dạng so sánh đúng của từ trong ngoặc:
1. This plan is ___ than that one. (cheap) → **cheaper**
2. The new tool is ___ than the old one. (expensive) → **more expensive**
3. This is the ___ option of all. (good) → **best**
4. The ___ we use, the ___ we pay. (more / more) → **more / more**

**Bài 4.** Điền **by**, **from**, **to** hoặc **per**:
1. Costs went up ___ 15 percent. → **by**
2. The bill rose ___ $8,000 ___ $12,000. → **from / to**
3. The license costs $300 ___ month. → **per**
4. We cut the monthly spend ___ $5,000. → **to**

**Bài 5.** Viết lại câu bằng từ trong ngoặc:
1. Let's use auto-scaling. We won't add more servers. (instead of) → **Let's use auto-scaling instead of adding more servers.**
2. We will save money if we keep monitoring usage. (as long as) → **We will save money as long as we keep monitoring usage.**
3. I think we should use reserved instances. (suggest) → **I suggest using reserved instances.**

**Bài 6.** Viết tự do: Em viết email 4-5 câu gửi quản lý, đề xuất một cách giảm chi phí đám mây. Nêu vấn đề, đề xuất (dùng **should** hoặc **I suggest**), số tiền tiết kiệm được và hạn chót cần duyệt.
→ **Mẫu:** Hi Ms. Hoa, our cloud bill went up by 20 percent last month because the test servers run all night. I suggest shutting them down after 8 p.m. instead of leaving them on. This change could save us about $1,500 a month. The risk is low, and I will monitor the results every week. Could you approve it by Friday? Thank you!
