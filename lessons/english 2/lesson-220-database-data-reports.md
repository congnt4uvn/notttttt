# Bài 220: Cơ sở dữ liệu và báo cáo số liệu (Databases and Data Reports)

## 1. Từ vựng

### Cơ sở dữ liệu

| Tiếng Anh | Nghĩa |
|---|---|
| **database** | cơ sở dữ liệu |
| **table / row / column** | bảng / hàng / cột |
| **record** | bản ghi |
| **field** | trường dữ liệu |
| **query** | truy vấn |
| **primary key** | khóa chính |
| **index** | chỉ mục (giúp tìm nhanh hơn) |
| **schema** | lược đồ, cấu trúc cơ sở dữ liệu |
| **backup / restore** | sao lưu / khôi phục |
| **duplicate** | bản trùng lặp |
| **to insert / update / delete** | thêm / cập nhật / xóa (dữ liệu) |
| **to migrate** | di chuyển (dữ liệu, hệ thống) |
| **to join (tables)** | liên kết (các bảng) |
| **to export / import** | xuất / nhập (dữ liệu) |

### Phân tích và báo cáo

| Tiếng Anh | Nghĩa |
|---|---|
| **dashboard** | bảng điều khiển hiển thị số liệu |
| **report** | báo cáo |
| **chart / graph** | biểu đồ |
| **trend** | xu hướng |
| **figure / statistic** | con số / số liệu thống kê |
| **average** | giá trị trung bình |
| **percentage** | tỷ lệ phần trăm |
| **total** | tổng cộng |
| **growth** | sự tăng trưởng |
| **peak** | đỉnh, mức cao nhất |
| **outlier** | giá trị bất thường |
| **to filter / sort** | lọc / sắp xếp |
| **to summarize** | tóm tắt |
| **to analyze** | phân tích |

### Từ chỉ sự thay đổi số liệu

| Tiếng Anh | Nghĩa |
|---|---|
| **to increase / rise / grow** | tăng |
| **to decrease / drop / fall** | giảm |
| **to remain stable** | giữ ổn định |
| **to fluctuate** | dao động |
| **to double / triple** | tăng gấp đôi / gấp ba |
| **sharply / dramatically** | mạnh, đột ngột |
| **steadily / gradually** | đều đặn / dần dần |
| **slightly** | nhẹ, chút ít |

## 2. Mẫu câu

**Làm việc với cơ sở dữ liệu**
- Where is the customer data stored? — Dữ liệu khách hàng được lưu ở đâu?
- Which table contains the order history? — Bảng nào chứa lịch sử đơn hàng?
- I need to write a query to find all the active users. — Tôi cần viết một truy vấn để tìm tất cả người dùng đang hoạt động.
- The query is running very slowly. — Truy vấn đang chạy rất chậm.
- We should add an index to speed it up. — Chúng ta nên thêm chỉ mục để tăng tốc.
- Could you give me read-only access to the database? — Bạn cấp cho tôi quyền chỉ đọc vào cơ sở dữ liệu được không?
- Please don't delete any records without a backup. — Vui lòng đừng xóa bản ghi nào khi chưa sao lưu.
- There are duplicate records in the customer table. — Có các bản ghi trùng lặp trong bảng khách hàng.
- The email field cannot be empty. — Trường email không được để trống.
- Every row needs a unique primary key. — Mỗi hàng cần có một khóa chính duy nhất.

**Sao lưu, khôi phục và di chuyển dữ liệu**
- The database is backed up every night at 2 a.m. — Cơ sở dữ liệu được sao lưu mỗi đêm lúc 2 giờ sáng.
- How long does it take to restore a backup? — Khôi phục một bản sao lưu mất bao lâu?
- We are going to migrate the data to a new server this weekend. — Chúng tôi sẽ di chuyển dữ liệu sang máy chủ mới vào cuối tuần này.
- Have you tested the migration script on a copy of the data? — Bạn đã chạy thử tập lệnh di chuyển trên bản sao của dữ liệu chưa?
- Some records were lost during the import. — Một số bản ghi bị mất trong lúc nhập.
- Please check that the old and new data match. — Vui lòng kiểm tra dữ liệu cũ và mới có khớp nhau không.
- Having backed up the data, we started the migration. — Sau khi sao lưu dữ liệu, chúng tôi bắt đầu di chuyển.
- Only the administrator can change the schema. — Chỉ quản trị viên mới được thay đổi cấu trúc cơ sở dữ liệu.
- Sensitive data must be encrypted. — Dữ liệu nhạy cảm phải được mã hóa.
- Let's schedule the maintenance for a time when few people are online. — Hãy lên lịch bảo trì vào lúc có ít người trực tuyến.

**Yêu cầu và xử lý dữ liệu**
- Could you export the sales data to an Excel file? — Bạn xuất dữ liệu bán hàng ra tệp Excel được không?
- Can you filter the list by region? — Bạn lọc danh sách theo khu vực được không?
- Please sort the results from highest to lowest. — Vui lòng sắp xếp kết quả từ cao đến thấp.
- I'll clean the data before I build the report. — Tôi sẽ làm sạch dữ liệu trước khi lập báo cáo.
- Some values look strange; they might be outliers. — Một vài giá trị trông lạ; có thể đó là giá trị bất thường.
- The data is updated in real time. — Dữ liệu được cập nhật theo thời gian thực.
- The numbers in the two reports don't match. — Số liệu trong hai báo cáo không khớp nhau.
- Where did you get these figures from? — Bạn lấy các số liệu này từ đâu?
- Whatever data you need, just let me know. — Bạn cần dữ liệu gì, cứ nói với tôi.
- Whoever updates the file should write down the date. — Ai cập nhật tệp thì nên ghi lại ngày.

**Mô tả xu hướng và số liệu**
- Sales increased by 15% in the second quarter. — Doanh số tăng 15% trong quý hai.
- The number of users rose from 5,000 to 8,000. — Số người dùng tăng từ 5.000 lên 8.000.
- Website traffic dropped sharply in August. — Lượng truy cập website giảm mạnh vào tháng Tám.
- The error rate remained stable at 2%. — Tỷ lệ lỗi giữ ổn định ở mức 2%.
- Revenue has doubled since last year. — Doanh thu đã tăng gấp đôi so với năm ngoái.
- Response time fluctuated between 200 and 500 milliseconds. — Thời gian phản hồi dao động từ 200 đến 500 mili giây.
- The chart shows a steady growth over six months. — Biểu đồ cho thấy sự tăng trưởng đều đặn trong sáu tháng.
- Mobile users account for 60% of all visits. — Người dùng di động chiếm 60% tổng lượt truy cập.
- The peak was reached in December. — Mức cao nhất đạt được vào tháng Mười hai.
- On average, each customer places three orders per year. — Trung bình, mỗi khách hàng đặt ba đơn hàng mỗi năm.

**Trình bày và thảo luận báo cáo**
- Let me walk you through the dashboard. — Để tôi hướng dẫn bạn xem bảng điều khiển này.
- As you can see in this chart, costs went down. — Như bạn thấy trong biểu đồ này, chi phí đã giảm.
- The most important figure is the conversion rate. — Con số quan trọng nhất là tỷ lệ chuyển đổi.
- This is twice as high as last month. — Con số này cao gấp đôi tháng trước.
- That's much lower than we expected. — Con số đó thấp hơn nhiều so với chúng tôi mong đợi.
- What does this trend tell us? — Xu hướng này cho chúng ta biết điều gì?
- Based on the data, we should invest more in mobile. — Dựa trên dữ liệu, chúng ta nên đầu tư nhiều hơn vào di động.
- Having analyzed the results, I found two main problems. — Sau khi phân tích kết quả, tôi tìm ra hai vấn đề chính.
- However the numbers look, we need to double-check them. — Dù con số trông thế nào, chúng ta vẫn cần kiểm tra lại.
- I'll send the full report by Friday. — Tôi sẽ gửi báo cáo đầy đủ trước thứ Sáu.

## 3. Ngữ pháp

### a. Mô tả xu hướng: động từ và trạng từ

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **S + V + by + số/%** (tăng/giảm một lượng) | Sales **rose by** 10%. | Doanh số tăng 10%. |
| **S + V + from ... to ...** (từ ... lên/xuống ...) | Users **grew from** 1,000 **to** 3,000. | Người dùng tăng từ 1.000 lên 3.000. |
| **S + V + adverb** | Costs **dropped sharply**. | Chi phí giảm mạnh. |
| **There was a/an + adj + N + in + N** | **There was a slight decrease in** errors. | Có sự giảm nhẹ về số lỗi. |
| **S + remain / stay + adj** | The rate **remained stable**. | Tỷ lệ giữ ổn định. |
| **S + account for + %** (chiếm) | Mobile **accounts for** 60%. | Di động chiếm 60%. |

> Chú ý: **by** chỉ mức thay đổi, **to** chỉ con số cuối. ✗ Sales rose to 10% (nếu muốn nói tăng thêm 10%) → ✓ Sales rose **by** 10%.

### b. So sánh bằng và gấp bội (as ... as, twice as ... as)

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **as + adj + as** (bằng) | This server is **as fast as** the old one. | Máy chủ này nhanh bằng máy chủ cũ. |
| **not as + adj + as** (kém hơn) | The new report is **not as long as** the old one. | Báo cáo mới không dài bằng báo cáo cũ. |
| **twice / three times as + adj + as** | Traffic is **twice as high as** last year. | Lượng truy cập cao gấp đôi năm ngoái. |
| **N + times + so sánh hơn + than** | It is **three times bigger than** before. | Nó lớn gấp ba trước đây. |
| **the same + N + as** | The new table has **the same structure as** the old one. | Bảng mới có cấu trúc giống bảng cũ. |
| **a lot / far / slightly + so sánh hơn** | Costs are **slightly lower** than expected. | Chi phí thấp hơn dự kiến một chút. |

### c. Whatever / whenever / wherever / whoever / however

Dùng để nói "bất kể ... (gì / khi nào / ở đâu / ai / thế nào)".

| Từ | Ví dụ | Nghĩa |
|---|---|---|
| **whatever** (bất cứ điều gì) | You can use **whatever** tool you like. | Bạn có thể dùng bất cứ công cụ nào bạn thích. |
| **whenever** (bất cứ khi nào) | Call me **whenever** the database is down. | Hãy gọi tôi bất cứ khi nào cơ sở dữ liệu ngừng hoạt động. |
| **wherever** (bất cứ nơi đâu) | **Wherever** you store the file, make a backup. | Dù bạn lưu tệp ở đâu, hãy sao lưu. |
| **whoever** (bất cứ ai) | **Whoever** finds the error should report it. | Ai tìm thấy lỗi thì nên báo cáo. |
| **however + adj/adv** (dù ... đến đâu) | **However large** the file is, the system can handle it. | Dù tệp lớn đến đâu, hệ thống vẫn xử lý được. |

> Chú ý: **however** đầu câu có dấu phẩy ("However, ...") nghĩa là "tuy nhiên"; **however + adj** nghĩa là "dù ... đến đâu".

### d. Rút gọn mệnh đề bằng Having + V3/ed

Dùng khi hành động thứ nhất xảy ra **trước** hành động thứ hai và cùng một chủ ngữ.

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **Having + V3/ed, S + V** | **Having exported** the data, I cleaned it. | Sau khi xuất dữ liệu, tôi làm sạch nó. |
| **Having been + V3/ed, S + V** (bị động) | **Having been backed up**, the data was safe. | Sau khi được sao lưu, dữ liệu an toàn. |
| **Not having + V3/ed, S + V** | **Not having checked** the schema, he made a mistake. | Vì chưa kiểm tra cấu trúc, anh ấy đã mắc lỗi. |
| **After / Before + V-ing** (cách đơn giản hơn) | **After analyzing** the data, we wrote the report. | Sau khi phân tích dữ liệu, chúng tôi viết báo cáo. |

> Chủ ngữ của hai vế phải giống nhau. ✗ Having finished the query, the report was ready. → ✓ Having finished the query, **I** sent the report.

## 4. Hội thoại mẫu

> **Mai (Data Analyst):** Hi Hung, do you have a minute? I'm checking the monthly sales dashboard and something looks strange.
>
> **Hung (Database Administrator):** Sure. What's the problem?
>
> **Mai:** Sales dropped sharply in March, but the numbers in the finance report are twice as high as ours.
>
> **Hung:** Hmm. Have you checked whether there are duplicate records in the orders table?
>
> **Mai:** Not yet. Having exported the data to Excel, I only sorted it by date. Could you run a query for me?
>
> **Hung:** Of course. Whatever data you need, just tell me which columns to include.
>
> **Mai:** Thanks. I need the order ID, the customer name and the total amount. Please filter it by March only.
>
> **Hung:** Done. Oh, I can see the problem. Some orders were imported twice during the last migration.
>
> **Mai:** That explains it! Can you delete the duplicates?
>
> **Hung:** I'll do it after making a backup. We should never delete records without one.
>
> **Mai:** Agreed. Once it's fixed, I'll update the dashboard and send the report to the manager by Friday.
>
> **Hung:** Good. I'll also add a rule so that every order has a unique primary key. Whenever you notice something strange, please tell me right away.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. primary key → **khóa chính**
2. outlier → **giá trị bất thường**
3. to migrate → **di chuyển (dữ liệu, hệ thống)**
4. dashboard → **bảng điều khiển hiển thị số liệu**
5. to fluctuate → **dao động**

**Bài 2.** Điền giới từ đúng (by / from / to / for / in):
1. Sales increased ___ 20% last quarter. → **by**
2. The number of users rose ___ 2,000 to 5,000. → **from**
3. The number of users rose from 2,000 ___ 5,000. → **to**
4. There was a sharp drop ___ website traffic. → **in**
5. Mobile users account ___ 60% of visits. → **for**

**Bài 3.** Chọn từ đúng (whatever / whenever / wherever / whoever / however):
1. ___ finds the bug should tell the team. → **Whoever**
2. Call me ___ you need help with the database. → **whenever**
3. You can choose ___ format you prefer. → **whatever**
4. ___ difficult the query is, we must finish it today. → **However**
5. ___ you save the file, make a backup. → **Wherever**

**Bài 4.** Viết lại câu bằng Having + V3/ed:
1. After I exported the data, I cleaned it. → **Having exported the data, I cleaned it.**
2. After she analyzed the results, she wrote the report. → **Having analyzed the results, she wrote the report.**
3. Because he didn't back up the files, he lost the data. (dùng Not having) → **Not having backed up the files, he lost the data.**
4. After the data was backed up, it was moved to the new server. → **Having been backed up, the data was moved to the new server.**

**Bài 5.** Viết lại câu bằng so sánh (as ... as / twice as ... as):
1. Last year traffic was 5,000. This year it is 10,000. → **Traffic this year is twice as high as last year.**
2. The old server is fast. The new server is also fast. → **The new server is as fast as the old one.**
3. The new report is short. The old report is long. → **The new report is not as long as the old one.**
4. Last month we had 100 errors. This month we have 300. → **We have three times as many errors this month as last month.**

**Bài 6.** Viết 4–5 câu mô tả biểu đồ doanh số (dùng ít nhất một động từ chỉ xu hướng với by hoặc from ... to ..., một cấu trúc as ... as hoặc twice as ... as, và một câu có Having + V3).

→ **Mẫu:** Sales rose steadily from 200 units in January to 500 units in June. In June, sales were more than twice as high as in January. There was a slight drop in July, but the figures remained stable in August. Having analyzed the data, I think the growth was caused by the new advertising campaign.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: onboarding nhân viên mới, đánh giá hiệu suất nhân viên, lập kế hoạch dự án, đàm phán hợp đồng, thuyết trình demo sản phẩm, hỗ trợ khách hàng qua chat, quản lý ngân sách, tuyển dụng nhân sự...)
