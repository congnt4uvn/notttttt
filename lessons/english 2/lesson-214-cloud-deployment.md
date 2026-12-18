# Bài 214: Điện toán đám mây và triển khai phần mềm (Cloud Computing and Deployment)

## 1. Từ vựng

### Điện toán đám mây

| Tiếng Anh | Nghĩa |
|---|---|
| **cloud** | đám mây (hạ tầng trên mạng) |
| **server** | máy chủ |
| **virtual machine (VM)** | máy ảo |
| **container** | container (đóng gói ứng dụng) |
| **storage** | lưu trữ / dung lượng lưu trữ |
| **bandwidth** | băng thông |
| **database** | cơ sở dữ liệu |
| **region** | khu vực (trung tâm dữ liệu) |
| **cost / bill** | chi phí / hóa đơn |
| **to scale up / to scale down** | mở rộng / thu nhỏ quy mô |

### Triển khai (deployment)

| Tiếng Anh | Nghĩa |
|---|---|
| **environment** | môi trường (dev, staging, production) |
| **staging** | môi trường thử nghiệm trước khi phát hành |
| **production** | môi trường thật (người dùng đang dùng) |
| **to deploy** | triển khai |
| **release** | bản phát hành |
| **rollback** | quay lại phiên bản trước |
| **pipeline** | quy trình tự động (CI/CD) |
| **downtime** | thời gian hệ thống ngừng hoạt động |
| **migration** | di chuyển / chuyển đổi hệ thống |
| **configuration** | cấu hình |

### Giám sát và vận hành

| Tiếng Anh | Nghĩa |
|---|---|
| **to monitor** | giám sát |
| **log** | nhật ký hệ thống |
| **alert** | cảnh báo |
| **uptime** | thời gian hoạt động liên tục |
| **load / traffic** | tải / lưu lượng truy cập |
| **capacity** | sức chứa / năng lực xử lý |
| **to restart** | khởi động lại |
| **to maintain** | bảo trì |
| **to schedule** | lên lịch |
| **approval** | sự phê duyệt |

## 2. Mẫu câu

**Chuyển hệ thống lên đám mây**
- We're planning to move our servers to the cloud. — Chúng tôi dự định chuyển máy chủ lên đám mây.
- The migration will take about three weeks. — Việc di chuyển sẽ mất khoảng ba tuần.
- Which cloud provider is cheaper for our team? — Nhà cung cấp đám mây nào rẻ hơn cho nhóm ta?
- The cloud is more flexible than our old servers. — Đám mây linh hoạt hơn máy chủ cũ của ta.
- How much storage do we need? — Chúng ta cần bao nhiêu dung lượng lưu trữ?
- Our monthly bill is higher than we expected. — Hóa đơn hàng tháng cao hơn dự kiến.
- We can scale up when the traffic increases. — Ta có thể mở rộng khi lưu lượng tăng.
- Is our data stored in a safe region? — Dữ liệu của ta có được lưu ở khu vực an toàn không?

**Lên kế hoạch phát hành**
- We're deploying the new version tonight. — Tối nay chúng tôi triển khai phiên bản mới.
- The release is scheduled for Friday at 10 p.m. — Bản phát hành được lên lịch vào 10 giờ tối thứ Sáu.
- Has the staging test been completed? — Bài kiểm tra trên staging đã xong chưa?
- We need approval from the manager before we deploy. — Chúng tôi cần quản lý phê duyệt trước khi triển khai.
- There will be about 15 minutes of downtime. — Sẽ có khoảng 15 phút hệ thống ngừng hoạt động.
- Please inform the customers in advance. — Vui lòng thông báo trước cho khách hàng.
- Let's avoid deploying on Fridays. — Hãy tránh triển khai vào thứ Sáu.
- Who is on call this weekend? — Cuối tuần này ai trực?

**Trong lúc triển khai**
- The pipeline has started. — Quy trình tự động đã bắt đầu.
- The build is running. — Bản build đang chạy.
- The deployment to staging was successful. — Việc triển khai lên staging đã thành công.
- The tests failed on the last step. — Các bài kiểm tra bị lỗi ở bước cuối.
- Let's roll back to the previous version. — Hãy quay lại phiên bản trước.
- Can you check the logs, please? — Bạn kiểm tra nhật ký giúp được không?
- The server needs to be restarted. — Máy chủ cần được khởi động lại.
- Everything is back to normal now. — Mọi thứ đã trở lại bình thường.

**Giám sát và báo cáo**
- We're getting an alert about high CPU usage. — Chúng tôi nhận cảnh báo về mức dùng CPU cao.
- The server load is much higher than usual. — Tải máy chủ cao hơn nhiều so với bình thường.
- Our uptime was 99.9% last month. — Thời gian hoạt động của ta tháng trước là 99,9%.
- The response time isn't as fast as it used to be. — Thời gian phản hồi không nhanh như trước kia.
- We should add more capacity before the sale. — Ta nên bổ sung thêm năng lực xử lý trước đợt giảm giá.
- You're checking the dashboard, aren't you? — Bạn đang xem bảng điều khiển phải không?
- I'll send you the deployment report by 5 p.m. — Tôi sẽ gửi báo cáo triển khai cho bạn trước 5 giờ chiều.
- Is there anything else we should monitor? — Còn gì khác ta nên giám sát không?

## 3. Ngữ pháp

### a. So sánh (Comparisons)

| Dạng | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| So sánh hơn (từ ngắn) | **adj-er + than** | This server is **faster than** that one. | Máy chủ này nhanh hơn máy kia. |
| So sánh hơn (từ dài) | **more + adj + than** | The cloud is **more flexible than** our old system. | Đám mây linh hoạt hơn hệ thống cũ. |
| So sánh nhất | **the + adj-est / the most + adj** | It's **the cheapest** plan. / It's **the most popular** tool. | Đây là gói rẻ nhất. / Là công cụ phổ biến nhất. |
| So sánh bằng | **as + adj + as** | This plan is **as good as** the old one. | Gói này tốt bằng gói cũ. |
| So sánh không bằng | **not as + adj + as** | It's **not as expensive as** I thought. | Nó không đắt như tôi nghĩ. |
| Càng... càng... | **the + so sánh hơn, the + so sánh hơn** | **The more** users we have, **the higher** the cost is. | Càng nhiều người dùng, chi phí càng cao. |

> Bất quy tắc: **good → better → the best**; **bad → worse → the worst**.
> Có thể nhấn mạnh bằng **much / a lot / slightly**: The new server is **much faster**.

### b. Diễn tả tương lai: will / be going to / thì hiện tại tiếp diễn / bị động tương lai

| Cấu trúc | Dùng khi | Ví dụ | Nghĩa |
|---|---|---|---|
| **will + V** | quyết định tại chỗ, dự đoán, hứa | I'**ll check** the logs now. | Tôi sẽ xem nhật ký ngay. |
| **be going to + V** | dự định đã có từ trước | We'**re going to migrate** to the cloud. | Chúng tôi sẽ chuyển lên đám mây. |
| **be + V-ing** | lịch hẹn đã sắp xếp | We'**re deploying** at 10 p.m. | Chúng tôi triển khai lúc 10 giờ tối. |
| **will be + V3/ed** | bị động tương lai | The server **will be restarted** tonight. | Máy chủ sẽ được khởi động lại tối nay. |

> Câu hỏi tương lai: **Will the website be down?** / **Are you going to roll back?**
> Với lịch cố định, dùng hiện tại đơn: The meeting **starts** at 9 a.m.

### c. used to / be used to / get used to

| Cấu trúc | Nghĩa | Ví dụ |
|---|---|---|
| **used to + V** | đã từng (bây giờ không còn) | We **used to use** physical servers. — Trước đây ta dùng máy chủ vật lý. |
| **be used to + V-ing** | quen với | I'**m used to working** with the cloud. — Tôi quen làm việc với đám mây. |
| **get used to + V-ing** | dần dần quen | You'll **get used to using** the new tool. — Bạn sẽ dần quen với công cụ mới. |

> Phủ định và nghi vấn của **used to**: **didn't use to** / **Did you use to...?**
> Sau **be used to / get used to** luôn là **V-ing** hoặc danh từ.

### d. Câu hỏi đuôi (Tag questions) để xác nhận thông tin

Quy tắc: câu **khẳng định** → đuôi **phủ định**; câu **phủ định** → đuôi **khẳng định**.

| Câu | Đuôi | Nghĩa |
|---|---|---|
| The tests passed, | **didn't they?** | Các bài kiểm tra đã đạt, đúng không? |
| You're deploying tonight, | **aren't you?** | Bạn triển khai tối nay, phải không? |
| We can roll back, | **can't we?** | Ta có thể quay lại bản cũ, đúng không? |
| The server isn't down, | **is it?** | Máy chủ không sập, đúng không? |
| You haven't restarted it, | **have you?** | Bạn chưa khởi động lại nó, đúng không? |
| Let's start now, | **shall we?** | Bắt đầu thôi, nhé? |

> Giọng **đi xuống** ở cuối câu = chắc chắn, chỉ xác nhận. Giọng **đi lên** = thật sự hỏi.
> Với **I am**, đuôi là **aren't I?** (I'm late, **aren't I?**).

## 4. Hội thoại mẫu

> **Hoa (DevOps Engineer):** Hi Nam, we're deploying the new version tonight, aren't we?
>
> **Nam (Project Manager):** Yes, it's scheduled for 10 p.m. Has the staging test been completed?
>
> **Hoa:** Yes. All tests passed, and the response time is much better than before.
>
> **Nam:** Great. Will there be any downtime?
>
> **Hoa:** About 15 minutes. The database will be updated first, then the servers will be restarted.
>
> **Nam:** Okay. Please inform the customers in advance. And we're ready to roll back if something goes wrong, aren't we?
>
> **Hoa:** Of course. The previous version is saved, so we can go back in less than five minutes.
>
> **Nam:** Good. By the way, how's the cloud migration going? I used to worry about the cost.
>
> **Hoa:** It's going well. The cloud is more flexible than our old servers, but the bill is slightly higher than we expected. The more traffic we get, the more we pay.
>
> **Nam:** I see. Can you send me a cost report by Monday?
>
> **Hoa:** Sure, I'll send it to you by 9 a.m. I'll also set up an alert, so we'll know if the load gets too high.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. rollback → **quay lại phiên bản trước**
2. downtime → **thời gian hệ thống ngừng hoạt động**
3. pipeline → **quy trình tự động (CI/CD)**
4. staging → **môi trường thử nghiệm trước khi phát hành**
5. uptime → **thời gian hoạt động liên tục**

**Bài 2.** Điền dạng so sánh đúng của từ trong ngoặc:
1. The cloud is (flexible) ___ than our old server. → **more flexible**
2. This plan is (cheap) ___ of all. → **the cheapest**
3. The new laptop is (good) ___ than the old one. → **better**
4. The (many) ___ users we have, the (high) ___ the cost is. → **more / higher**

**Bài 3.** Chọn will / be going to / hiện tại tiếp diễn:
1. A: The server is down. B: I (will check / am going to check) ___ it now. → **will check**
2. We (are deploying / will deploy) ___ at 10 p.m. tonight; it's already in the schedule. → **are deploying**
3. The database ___ (update) tonight. (bị động tương lai) → **will be updated**
4. We have planned it for months: we ___ (move) to the cloud next year. → **are going to move**

**Bài 4.** Điền used to / be used to / get used to (dạng đúng):
1. We ___ use physical servers, but now we use the cloud. → **used to**
2. I ___ work with many tools, so it's not a problem. (quen) → **am used to working**
3. It takes time to ___ the new system. → **get used to using**
4. She didn't ___ work at night, but now she's on call every week. → **use to**

**Bài 5.** Thêm câu hỏi đuôi:
1. The tests passed, ___? → **didn't they**
2. You're deploying tonight, ___? → **aren't you**
3. We can roll back, ___? → **can't we**
4. The server isn't down, ___? → **is it**

**Bài 6.** Viết 4–5 câu thông báo kế hoạch triển khai bản mới cho đồng nghiệp (dùng will be + V3, be going to, so sánh, một câu hỏi đuôi).

→ **Mẫu:** We're going to deploy the new version on Thursday at 10 p.m. The servers will be restarted, so there will be about 15 minutes of downtime. The new version is faster than the old one. The previous version will be saved, so we can roll back quickly. Everyone will be ready, won't they?

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: phỏng vấn lập trình viên, đàm phán hợp đồng, báo cáo doanh thu, thuyết trình kỹ thuật, quản lý dự án, hỗ trợ khách hàng qua chat, làm việc từ xa, quản lý cơ sở dữ liệu...)
