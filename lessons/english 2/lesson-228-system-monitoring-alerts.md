# Bài 228: Giám sát hệ thống và cảnh báo (System Monitoring and Alerts)

## 1. Từ vựng

### Giám sát và chỉ số

| Tiếng Anh | Nghĩa |
|---|---|
| **monitoring** | giám sát |
| **dashboard** | bảng điều khiển theo dõi |
| **metric** | chỉ số đo lường |
| **threshold** | ngưỡng |
| **uptime** | thời gian hệ thống hoạt động liên tục |
| **downtime** | thời gian hệ thống ngừng hoạt động |
| **latency** | độ trễ |
| **throughput** | thông lượng |
| **CPU usage** | mức dùng CPU |
| **memory usage** | mức dùng bộ nhớ |
| **disk space** | dung lượng ổ đĩa |
| **bandwidth** | băng thông |
| **response time** | thời gian phản hồi |
| **error rate** | tỷ lệ lỗi |
| **baseline** | mức chuẩn, mức bình thường |
| **log** | nhật ký hệ thống |

### Cảnh báo và xử lý

| Tiếng Anh | Nghĩa |
|---|---|
| **alert** | cảnh báo |
| **notification** | thông báo |
| **to trigger an alert** | kích hoạt cảnh báo |
| **to acknowledge an alert** | xác nhận đã nhận cảnh báo |
| **to resolve** | xử lý xong, giải quyết |
| **false alarm / false positive** | báo động giả |
| **alert fatigue** | mệt mỏi vì quá nhiều cảnh báo |
| **on-call** | trực (sẵn sàng xử lý sự cố) |
| **on-call engineer** | kỹ sư trực |
| **escalation** | chuyển cấp xử lý |
| **severity** | mức độ nghiêm trọng |
| **critical / warning / info** | nghiêm trọng / cảnh báo / thông tin |
| **health check** | kiểm tra tình trạng hoạt động |
| **to spike** | tăng vọt |
| **to drop** | giảm mạnh |
| **to time out** | hết thời gian chờ |

### Công cụ và thuật ngữ

| Tiếng Anh | Nghĩa |
|---|---|
| **SLA (service level agreement)** | thỏa thuận mức dịch vụ |
| **status page** | trang thông báo tình trạng dịch vụ |
| **runbook** | tài liệu hướng dẫn xử lý sự cố |
| **root cause** | nguyên nhân gốc |
| **load balancer** | bộ cân bằng tải |
| **bottleneck** | điểm nghẽn |
| **memory leak** | rò rỉ bộ nhớ |
| **to scale up / out** | mở rộng (nâng cấu hình / thêm máy) |
| **to restart a service** | khởi động lại dịch vụ |
| **to keep an eye on** | để mắt theo dõi |

## 2. Mẫu câu

**Báo cáo tình trạng hệ thống**
- Everything is running normally. — Mọi thứ đang chạy bình thường.
- All services are up and running. — Tất cả dịch vụ đang hoạt động.
- The dashboard shows a spike in CPU usage. — Bảng theo dõi cho thấy CPU tăng vọt.
- Response time has increased by 30%. — Thời gian phản hồi đã tăng 30%.
- The error rate is above the normal level. — Tỷ lệ lỗi cao hơn mức bình thường.
- Memory usage is at 85% and still rising. — Mức dùng bộ nhớ là 85% và vẫn đang tăng.
- The server has been down since 2 a.m. — Máy chủ ngừng hoạt động từ 2 giờ sáng.
- Our uptime this month is 99.9%. — Thời gian hoạt động tháng này là 99,9%.
- Disk space is running low on the database server. — Ổ đĩa của máy chủ cơ sở dữ liệu sắp hết dung lượng.
- The health check is failing. — Kiểm tra tình trạng đang báo lỗi.

**Nhận và phản hồi cảnh báo**
- I just got an alert about high latency. — Tôi vừa nhận cảnh báo về độ trễ cao.
- Who is on call tonight? — Tối nay ai trực?
- I'm on call this week. — Tuần này tôi trực.
- I'll acknowledge the alert. — Tôi sẽ xác nhận cảnh báo.
- Let me check the logs. — Để tôi kiểm tra nhật ký.
- It looks like a false alarm. — Có vẻ là báo động giả.
- This alert is critical. We need to act now. — Cảnh báo này nghiêm trọng. Chúng ta phải xử lý ngay.
- I'm looking into it right now. — Tôi đang xem xét việc này ngay bây giờ.
- Can you take the lead on this? — Anh/chị đứng ra xử lý việc này được không?
- I'll escalate it to the senior engineer. — Tôi sẽ chuyển lên kỹ sư cấp cao.

**Tìm nguyên nhân**
- What changed before the alert? — Có gì thay đổi trước khi có cảnh báo?
- Did anyone deploy a new version today? — Hôm nay có ai triển khai bản mới không?
- It seems to be a memory leak. — Có vẻ là rò rỉ bộ nhớ.
- The database is the bottleneck. — Cơ sở dữ liệu là điểm nghẽn.
- Traffic doubled in the last ten minutes. — Lưu lượng tăng gấp đôi trong 10 phút qua.
- Requests are timing out. — Các yêu cầu đang bị hết thời gian chờ.
- The load balancer isn't sending traffic to one node. — Bộ cân bằng tải không gửi lưu lượng đến một máy.
- I can't find anything unusual in the logs. — Tôi không tìm thấy gì bất thường trong nhật ký.
- The problem started right after the update. — Sự cố bắt đầu ngay sau bản cập nhật.
- We need to find the root cause. — Chúng ta cần tìm nguyên nhân gốc.

**Xử lý và khắc phục**
- Let's restart the service first. — Trước tiên hãy khởi động lại dịch vụ.
- I'll scale out to three servers. — Tôi sẽ mở rộng lên ba máy chủ.
- We should roll back the last change. — Chúng ta nên hoàn tác thay đổi gần nhất.
- Follow the runbook step by step. — Làm theo tài liệu hướng dẫn từng bước.
- I've cleared the old logs to free up space. — Tôi đã xóa nhật ký cũ để giải phóng dung lượng.
- The issue has been resolved. — Sự cố đã được xử lý xong.
- Service is back to normal. — Dịch vụ đã trở lại bình thường.
- Please keep an eye on it for the next hour. — Hãy theo dõi nó trong một giờ tới.
- I'll update the status page. — Tôi sẽ cập nhật trang tình trạng dịch vụ.
- We'll write a post-incident report tomorrow. — Ngày mai chúng ta sẽ viết báo cáo sau sự cố.

**Thông báo cho nhóm và khách hàng**
- We're aware of the issue and working on a fix. — Chúng tôi đã biết sự cố và đang khắc phục.
- Some users may experience slow loading. — Một số người dùng có thể thấy tải chậm.
- We apologize for the inconvenience. — Chúng tôi xin lỗi vì sự bất tiện.
- The next update will be at 3 p.m. — Cập nhật tiếp theo sẽ vào 3 giờ chiều.
- No data was lost. — Không có dữ liệu nào bị mất.
- The service has been fully restored. — Dịch vụ đã được khôi phục hoàn toàn.
- The outage lasted about 40 minutes. — Sự cố gián đoạn kéo dài khoảng 40 phút.
- I'll send a summary to the team by email. — Tôi sẽ gửi bản tóm tắt cho cả nhóm qua email.

**Cải thiện hệ thống giám sát**
- We get too many alerts at night. — Chúng ta nhận quá nhiều cảnh báo ban đêm.
- Let's adjust the threshold to 90%. — Hãy chỉnh ngưỡng lên 90%.
- We should only alert on critical issues. — Chúng ta chỉ nên cảnh báo khi có vấn đề nghiêm trọng.
- Can we add a dashboard for response time? — Ta thêm bảng theo dõi thời gian phản hồi được không?
- I'd rather get an email than a phone call for warnings. — Tôi thích nhận email hơn cuộc gọi với cảnh báo mức thường.
- It was the missing alert that caused the delay. — Chính việc thiếu cảnh báo đã gây ra sự chậm trễ.
- Not only did we miss the alert, but we also ignored the logs. — Chúng ta không chỉ bỏ lỡ cảnh báo mà còn bỏ qua nhật ký.
- The alert should go off when disk usage is over 80%. — Cảnh báo nên kêu khi ổ đĩa dùng trên 80%.

## 3. Ngữ pháp

### a. would rather / prefer / would prefer (thích hơn)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **would rather + V (bare) + than + V** | I'**d rather check** the logs **than restart** the server. | Tôi thà kiểm tra nhật ký còn hơn khởi động lại máy chủ. |
| **prefer + V-ing + to + V-ing** | She **prefers working** at night **to working** in the morning. | Cô ấy thích làm đêm hơn làm sáng. |
| **would prefer + to V** | I'**d prefer to get** alerts by email. | Tôi thích nhận cảnh báo qua email hơn. |
| **would rather + S + V (quá khứ)** | I'**d rather you called** me first. | Tôi muốn anh/chị gọi tôi trước. |

> Sau **would rather** dùng **động từ nguyên mẫu không to**: ✗ would rather to restart → ✓ would rather **restart**.
> Khi muốn người khác làm gì, dùng **would rather + S + quá khứ đơn** (nghĩa vẫn là hiện tại/tương lai).

### b. Not only ... but also / as well as (không những ... mà còn)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **Not only ... but also ...** | The server **not only** crashed **but also** lost data. | Máy chủ không những sập mà còn mất dữ liệu. |
| **Đảo ngữ: Not only + trợ động từ + S + V** | **Not only did** the CPU spike, **but** memory **also** ran out. | CPU không chỉ tăng vọt mà bộ nhớ cũng cạn. |
| **A as well as B** | The alert **as well as** the log shows the error. | Cả cảnh báo lẫn nhật ký đều cho thấy lỗi. |
| **both ... and ...** | **Both** the web server **and** the database are down. | Cả máy chủ web và cơ sở dữ liệu đều sập. |

> Khi **Not only** đứng đầu câu, phải **đảo trợ động từ**: Not only **did we miss** it... (✗ Not only we missed it...).
> Hai vế sau **not only ... but also** nên **song song** về cấu trúc (cùng là danh từ, cùng là động từ...).

### c. Câu chẻ (Cleft sentences): It is/was ... that ...

Dùng để **nhấn mạnh** một thông tin, thường là nguyên nhân hoặc người/việc chịu trách nhiệm.

| Câu thường | Câu chẻ (nhấn mạnh) |
|---|---|
| A bad update caused the outage. | **It was** a bad update **that** caused the outage. |
| Anna found the bug. | **It was** Anna **who** found the bug. |
| The alert failed at 2 a.m. | **It was** at 2 a.m. **that** the alert failed. |
| We need more monitoring. | **What** we need **is** more monitoring. |

> Nhấn mạnh người dùng **who** hoặc **that**; vật, thời gian, nơi chốn dùng **that**.
> Dạng **What + S + V + is/was ...** dùng để nhấn mạnh điều cần thiết: **What we need is** a better alert system.

### d. Diễn tả ngưỡng và giới hạn: above / below / over / under / up to / at least / at most

| Từ / cụm | Ví dụ | Nghĩa |
|---|---|---|
| **above / over / more than** | CPU is **above** 90%. | CPU trên 90%. |
| **below / under / less than** | Free space is **below** 10%. | Dung lượng trống dưới 10%. |
| **exceed + số** | Traffic **exceeded** 1,000 requests per second. | Lưu lượng vượt 1.000 yêu cầu mỗi giây. |
| **at least** | Keep **at least** 20% disk space free. | Giữ trống ít nhất 20% ổ đĩa. |
| **at most / no more than** | Response time should be **no more than** 2 seconds. | Thời gian phản hồi không quá 2 giây. |
| **up to** | The system can handle **up to** 5,000 users. | Hệ thống xử lý được tối đa 5.000 người dùng. |
| **between ... and ...** | CPU stayed **between** 40% **and** 60%. | CPU dao động từ 40% đến 60%. |
| **by / from ... to** | Latency rose **from** 200 ms **to** 800 ms **by** 3 a.m. | Độ trễ tăng từ 200 ms lên 800 ms vào lúc 3 giờ sáng. |

> **exceed** là ngoại động từ, **không** đi với giới từ: ✗ exceed **over** 90% → ✓ **exceed** 90%.
> **rise by 30%** = tăng thêm 30%; **rise to 30%** = tăng đến mức 30%.

## 4. Hội thoại mẫu

> **Mai (on-call):** Hi Jack, I just got a critical alert. The response time of the payment service is above five seconds.
>
> **Jack:** That's not normal. What changed before the alert?
>
> **Mai:** Nothing in the logs. But traffic doubled in the last ten minutes, and CPU usage is at 95%.
>
> **Jack:** I'd rather scale out than restart the service. Restarting could cause more downtime.
>
> **Mai:** Agreed. I'll add two more servers now. Should I update the status page?
>
> **Jack:** Yes, please. Tell customers we're aware of the issue and working on a fix.
>
> **Mai:** Done. The servers are up. Response time is dropping, now at 1.8 seconds.
>
> **Jack:** Great. Please keep an eye on it for the next hour.
>
> **Mai:** Will do. It was the marketing campaign that caused the traffic spike, wasn't it?
>
> **Jack:** I think so. What we need is an alert for sudden traffic increases. Let's discuss it in tomorrow's meeting.
>
> **Mai:** Sure. I'll write a short incident report tonight.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối cụm tiếng Anh với nghĩa tiếng Việt:
1. threshold → **ngưỡng**
2. false alarm → **báo động giả**
3. on-call engineer → **kỹ sư trực**
4. bottleneck → **điểm nghẽn**
5. root cause → **nguyên nhân gốc**
6. to scale out → **mở rộng thêm máy**

**Bài 2.** Điền would rather / prefer / would prefer với dạng đúng của động từ:
1. I'd rather ___ (check) the logs than ___ (restart) the server. → **check / restart**
2. She prefers ___ (get) alerts by email to ___ (get) phone calls. → **getting / getting**
3. I'd prefer ___ (work) on the day shift. → **to work**
4. I'd rather you ___ (call) me before changing the settings. → **called**

**Bài 3.** Viết lại câu với **Not only ... but also**:
1. The server crashed. It lost data. → **The server not only crashed but also lost data.**
2. We missed the alert. We ignored the logs. (đảo ngữ) → **Not only did we miss the alert, but we also ignored the logs.**
3. CPU spiked. Memory ran out. (đảo ngữ) → **Not only did CPU spike, but memory also ran out.**
4. The dashboard is slow. It is hard to read. → **The dashboard is not only slow but also hard to read.**

**Bài 4.** Viết lại thành câu chẻ để nhấn mạnh phần gạch chân (phần in đậm):
1. **A memory leak** caused the crash. → **It was a memory leak that caused the crash.**
2. **Linh** restarted the service. → **It was Linh who restarted the service.**
3. The alert went off **at midnight**. → **It was at midnight that the alert went off.**
4. We need **better documentation**. (What ...) → **What we need is better documentation.**

**Bài 5.** Chọn đáp án đúng:
1. Traffic (exceeded / exceeded over) 1,000 requests per second. → **exceeded**
2. Keep (at most / at least) 20% disk space free. → **at least**
3. Latency rose (by / to) 800 ms, from 200 ms. → **to**
4. Response time should be (no more than / at least) 2 seconds. → **no more than**
5. Free space is (above / below) 10%, so we must clean up. → **below**

**Bài 6.** Viết tự do:
1. Viết 3–4 câu báo cáo cho quản lý: tên dịch vụ gặp sự cố, chỉ số bất thường, bạn đã làm gì, tình trạng hiện tại.

→ **Mẫu:** The login service was slow this morning. Response time rose from 1 second to 6 seconds, and CPU usage exceeded 95%. I scaled out to three servers. The service is now back to normal, and I'm keeping an eye on it.

2. Viết 2–3 câu đề xuất giảm số cảnh báo ban đêm (dùng would rather hoặc what we need is).

→ **Mẫu:** We get too many alerts at night. I'd rather receive warnings by email than by phone. What we need is a higher threshold for non-critical alerts.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: viết biên bản họp, thiết kế API và tích hợp hệ thống, hỗ trợ khách hàng qua chat/ticket, quản lý ngân sách dự án, thuyết trình demo sản phẩm, quản lý thay đổi và phê duyệt, đi công tác và hội nghị, sao lưu và khôi phục dữ liệu...)
