# Bài 212: Xử lý sự cố hệ thống (Incident Response and Outages)

## 1. Từ vựng

### Sự cố và cảnh báo

| Tiếng Anh | Nghĩa |
|---|---|
| **incident** | sự cố |
| **outage / downtime** | sự cố ngưng hoạt động / thời gian ngưng |
| **to go down** | bị sập, ngưng hoạt động |
| **alert** | cảnh báo tự động |
| **monitoring** | giám sát hệ thống |
| **on-call** | trực sự cố (ngoài giờ) |
| **severity** | mức độ nghiêm trọng |
| **impact** | tác động, ảnh hưởng |
| **affected users** | người dùng bị ảnh hưởng |
| **status page** | trang thông báo tình trạng dịch vụ |
| **escalation** | báo cáo lên cấp cao hơn |

### Xử lý và khắc phục

| Tiếng Anh | Nghĩa |
|---|---|
| **to investigate** | điều tra |
| **root cause** | nguyên nhân gốc |
| **workaround** | giải pháp tạm thời |
| **to roll back** | quay về phiên bản trước |
| **to restart** | khởi động lại |
| **to restore** | khôi phục |
| **backup** | bản sao lưu |
| **to deploy** | triển khai |
| **to mitigate** | giảm thiểu tác động |
| **resolved** | đã được giải quyết |
| **post-mortem** | buổi/báo cáo rút kinh nghiệm sau sự cố |
| **SLA** | cam kết mức độ dịch vụ |
| **timeline** | dòng thời gian diễn biến |
| **action item** | việc cần làm tiếp theo |

## 2. Mẫu câu

**Phát hiện và báo sự cố**
- We're seeing an outage on the payment system. — Chúng tôi đang thấy sự cố ngưng hoạt động ở hệ thống thanh toán.
- The website went down at 9:15 this morning. — Trang web bị sập lúc 9:15 sáng nay.
- I got an alert that the server's CPU is at 100%. — Tôi nhận cảnh báo CPU máy chủ đã lên 100%.
- Customers are reporting that they can't log in. — Khách hàng báo rằng họ không đăng nhập được.
- Is anyone else seeing this problem? — Có ai khác cũng gặp lỗi này không?
- This is a high-severity incident. — Đây là sự cố mức độ nghiêm trọng cao.
- I'm declaring an incident. — Tôi tuyên bố có sự cố (kích hoạt quy trình sự cố).
- Who's on call today? — Hôm nay ai đang trực?

**Điều tra nguyên nhân**
- I'm looking into it now. — Tôi đang xem xét ngay.
- What changed recently? — Gần đây có gì thay đổi?
- We deployed a new version about an hour ago. — Chúng tôi đã triển khai bản mới khoảng một giờ trước.
- It must be a database problem. — Chắc chắn là vấn đề cơ sở dữ liệu.
- It might be caused by the network. — Có thể do mạng gây ra.
- It can't be the firewall; nothing changed there. — Không thể là tường lửa; ở đó không có gì thay đổi.
- Could you check the logs for errors? — Bạn kiểm tra log xem có lỗi không?
- I was checking the logs when the alert came in. — Tôi đang xem log thì cảnh báo đến.

**Khắc phục và cập nhật tình hình**
- Let's roll back to the previous version. — Ta hãy quay về phiên bản trước.
- I've restarted the service, but it hasn't helped. — Tôi đã khởi động lại dịch vụ nhưng không hiệu quả.
- We've found a workaround for now. — Tạm thời chúng tôi đã có giải pháp tạm.
- We've been working on it for two hours. — Chúng tôi đã xử lý việc này suốt hai giờ.
- The service is back up and running. — Dịch vụ đã hoạt động trở lại.
- The issue has been resolved. — Sự cố đã được giải quyết.
- We'll keep monitoring it for the next 24 hours. — Chúng tôi sẽ tiếp tục giám sát trong 24 giờ tới.
- I'll update the status page every 30 minutes. — Tôi sẽ cập nhật trang tình trạng mỗi 30 phút.

**Thông báo cho khách hàng và quản lý**
- We're aware of the issue and are working on a fix. — Chúng tôi đã biết sự cố và đang xử lý.
- We apologize for the inconvenience. — Chúng tôi xin lỗi vì sự bất tiện này.
- Our estimated time to fix is one hour. — Thời gian khắc phục dự kiến là một giờ.
- The issue affected about 5% of our users. — Sự cố ảnh hưởng khoảng 5% người dùng.
- No data was lost. — Không có dữ liệu nào bị mất.
- I need to escalate this to the engineering manager. — Tôi cần báo cáo việc này lên quản lý kỹ thuật.

**Rút kinh nghiệm**
- Let's schedule a post-mortem for Friday. — Ta hãy lên lịch họp rút kinh nghiệm vào thứ Sáu.
- The root cause was a wrong configuration. — Nguyên nhân gốc là cấu hình sai.
- How can we prevent this from happening again? — Làm sao ta ngăn việc này tái diễn?
- We need better alerts so we can react faster. — Ta cần cảnh báo tốt hơn để phản ứng nhanh hơn.

## 3. Ngữ pháp

### a. Quá khứ tiếp diễn và quá khứ đơn (kể diễn biến sự cố)

| Thì | Cấu trúc | Dùng khi | Ví dụ |
|---|---|---|---|
| Quá khứ tiếp diễn | **was / were + V-ing** | hành động đang diễn ra thì có việc khác xen vào | I **was checking** the logs. |
| Quá khứ đơn | **V2 / V-ed** | hành động xen vào, hoặc đã xong | The alert **came** in. |

Hai thì thường đi cùng **when / while**:

- I **was deploying** the update **when** the server **crashed**. — Tôi đang triển khai bản cập nhật thì máy chủ sập.
- **While** we **were fixing** the bug, customers **sent** many complaints. — Trong lúc ta sửa lỗi, khách gửi nhiều khiếu nại.

> Việc **đang diễn ra (dài)** → quá khứ tiếp diễn; việc **xen vào (ngắn)** → quá khứ đơn.

### b. Động từ khuyết thiếu để suy đoán: must / might / can't

| Mức chắc chắn | Từ | Ví dụ | Nghĩa |
|---|---|---|---|
| Rất chắc (≈ 95%) | **must + V** | It **must be** a network issue. | Chắc chắn là lỗi mạng. |
| Có thể (≈ 50%) | **might / may / could + V** | It **might be** the database. | Có thể là cơ sở dữ liệu. |
| Chắc là không | **can't + V** | It **can't be** the server. | Không thể là máy chủ. |

> Muốn suy đoán việc **đang xảy ra**: modal + V (must **be**). Muốn suy đoán việc **đã xảy ra**: modal + **have + V3** (It **must have been** the update. — Chắc là do bản cập nhật.)

### c. Hiện tại hoàn thành tiếp diễn (nhấn mạnh quá trình kéo dài)

Cấu trúc: **have / has + been + V-ing**

| Ví dụ | Nghĩa |
|---|---|
| We **have been working** on it **for** two hours. | Chúng tôi đã xử lý việc này suốt hai giờ. |
| The server **has been crashing since** 9 a.m. | Máy chủ cứ bị sập từ 9 giờ sáng. |
| Users **have been complaining** all morning. | Người dùng phàn nàn cả buổi sáng. |

| So sánh | Ví dụ | Ý nghĩa |
|---|---|---|
| Hoàn thành (kết quả) | I **have fixed** the bug. | đã xong, nhấn mạnh kết quả |
| Hoàn thành tiếp diễn (quá trình) | I **have been fixing** the bug. | đã làm một thời gian, có thể chưa xong |

> **for** + khoảng thời gian (for two hours); **since** + mốc thời gian (since 9 a.m.).

### d. Từ chỉ trình tự thời gian

| Từ | Nghĩa | Ví dụ |
|---|---|---|
| **first / then / next** | đầu tiên / sau đó / tiếp theo | **First**, we restart the server. **Then**, we check the logs. |
| **after that** | sau đó | **After that**, we test the system. |
| **as soon as** | ngay khi | **As soon as** it's fixed, I'll tell you. |
| **by the time** | vào lúc (đã xong trước) | **By the time** I arrived, it was fixed. |
| **until** | cho đến khi | Don't restart it **until** I say so. |
| **finally** | cuối cùng | **Finally**, we update the status page. |

## 4. Hội thoại mẫu

> **Hoa (Support):** Hi Minh, I got an alert. Customers are reporting that they can't log in.
>
> **Minh (On-call Engineer):** Thanks, Hoa. I'm looking into it now. How long has this been happening?
>
> **Hoa:** It has been happening since 9:15. About 5% of users are affected so far.
>
> **Minh:** I see. What changed recently?
>
> **Hoa:** The developers deployed a new version about an hour ago.
>
> **Minh:** Then it must be related to that update. I was checking the logs when you called, and there are many database errors.
>
> **Hoa:** Could it be the database itself?
>
> **Minh:** It can't be the hardware, because the monitoring looks normal. Let's roll back to the previous version.
>
> **Hoa:** Good idea. Should I update the status page?
>
> **Minh:** Yes, please. Say that we're aware of the issue and are working on a fix. I'll let you know as soon as the service is back.
>
> **Hoa:** Okay. ... Minh, customers are saying it works again!
>
> **Minh:** Great. The issue has been resolved. No data was lost. Let's schedule a post-mortem for Friday to prevent this from happening again.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. root cause → **nguyên nhân gốc**
2. workaround → **giải pháp tạm thời**
3. to roll back → **quay về phiên bản trước**
4. on-call → **trực sự cố**
5. post-mortem → **buổi rút kinh nghiệm sau sự cố**

**Bài 2.** Chia động từ (quá khứ tiếp diễn hoặc quá khứ đơn):
1. I (deploy) ___ the update when the server (crash) ___. → **was deploying / crashed**
2. While we (fix) ___ the bug, the manager (call) ___. → **were fixing / called**
3. The alert (come) ___ in while I (have) ___ lunch. → **came / was having**
4. They (restart) ___ the service at 10 a.m. → **restarted**

**Bài 3.** Chọn must / might / can't:
1. The website is slow and the CPU is at 100%. It ___ be a server problem. (rất chắc) → **must**
2. I'm not sure, but it ___ be the network. → **might**
3. Nothing changed in the firewall, so it ___ be the firewall. → **can't**
4. The logs show a new error after the update. The update ___ have caused it. → **must**

**Bài 4.** Điền for hoặc since:
1. We have been working on it ___ two hours. → **for**
2. The server has been down ___ 9 a.m. → **since**
3. Users have been complaining ___ this morning. → **since**
4. I have been on call ___ three days. → **for**

**Bài 5.** Sắp xếp các bước thành đoạn văn có first / then / after that / finally:
1. restart the server 2. check the logs 3. test the system 4. update the status page
→ **First, we restart the server. Then, we check the logs. After that, we test the system. Finally, we update the status page.**

**Bài 6.** Viết thông báo sự cố ngắn (4–5 câu) cho khách hàng: nêu vấn đề, xin lỗi, thời gian dự kiến sửa, và hứa cập nhật tiếp.

→ **Mẫu:** We're aware that some users can't log in to the app. We apologize for the inconvenience. Our team has been working on the problem since 9:15 a.m. The estimated time to fix is one hour. We'll update this page every 30 minutes.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: an ninh mạng và mật khẩu, phỏng vấn lập trình viên, đàm phán hợp đồng, báo cáo doanh thu, thuyết trình kỹ thuật, quản lý dự án, hỗ trợ khách hàng qua chat, làm việc từ xa...)
