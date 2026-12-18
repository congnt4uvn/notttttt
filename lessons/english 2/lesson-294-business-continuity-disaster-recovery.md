# Bài 294: Duy trì hoạt động và khôi phục sau sự cố (Business Continuity & Disaster Recovery)

> Ở **Bài 293** bạn đã học về kiểm toán và tuân thủ. Bài này giúp bạn **lập kế hoạch dự phòng**, **diễn tập khôi phục**, **thông báo khi hệ thống gián đoạn** và **thảo luận giả định "nếu... thì..."** trong công việc IT và văn phòng.

## 1. Từ vựng

### Kế hoạch dự phòng (planning)

| Tiếng Anh | Nghĩa |
|---|---|
| **business continuity plan (BCP)** | kế hoạch duy trì hoạt động kinh doanh |
| **disaster recovery (DR)** | khôi phục sau thảm họa/sự cố lớn |
| **downtime** | thời gian hệ thống ngừng hoạt động |
| **outage** | sự cố gián đoạn dịch vụ |
| **RTO (recovery time objective)** | thời gian tối đa chấp nhận để khôi phục |
| **RPO (recovery point objective)** | lượng dữ liệu tối đa chấp nhận mất |
| **critical system** | hệ thống trọng yếu |
| **single point of failure** | điểm lỗi duy nhất (hỏng là cả hệ thống hỏng) |
| **impact analysis** | phân tích mức độ ảnh hưởng |
| **contingency plan** | phương án dự phòng |
| **priority** | thứ tự ưu tiên |
| **emergency contact** | người liên hệ khẩn cấp |

### Hạ tầng dự phòng (backup infrastructure)

| Tiếng Anh | Nghĩa |
|---|---|
| **backup site** | địa điểm dự phòng |
| **failover** | tự động chuyển sang hệ thống dự phòng |
| **redundancy** | sự dự phòng (có thêm thiết bị/hệ thống) |
| **standby server** | máy chủ chờ (dự phòng) |
| **replication** | sao chép dữ liệu liên tục |
| **restore** | khôi phục |
| **power failure** | mất điện |
| **generator** | máy phát điện |
| **UPS** | bộ lưu điện |
| **data center** | trung tâm dữ liệu |
| **region** | khu vực (của đám mây) |
| **drill / simulation** | buổi diễn tập / mô phỏng |

### Hành động (actions)

| Tiếng Anh | Nghĩa |
|---|---|
| **activate** | kích hoạt |
| **switch over** | chuyển sang |
| **recover** | phục hồi |
| **minimize** | giảm thiểu |
| **notify** | thông báo |
| **assess** | đánh giá |
| **prioritize** | ưu tiên |
| **test** | kiểm thử |
| **rehearse** | tập dượt |
| **bring back online** | đưa hoạt động trở lại |
| **work around** | làm tạm bằng cách khác |
| **keep ... running** | giữ cho ... tiếp tục chạy |

## 2. Mẫu câu

**Lập kế hoạch**
- Do we have a business continuity plan? — Chúng ta có kế hoạch duy trì hoạt động không?
- Which systems are the most critical? — Hệ thống nào là trọng yếu nhất?
- How long can the company work without this system? — Công ty có thể làm việc bao lâu khi thiếu hệ thống này?
- Our RTO for the payment system is two hours. — RTO của hệ thống thanh toán là hai giờ.
- We can only afford to lose 15 minutes of data. — Chúng ta chỉ chịu được mất 15 phút dữ liệu.
- This server is a single point of failure. — Máy chủ này là điểm lỗi duy nhất.
- We need a backup plan for the worst case. — Chúng ta cần phương án dự phòng cho trường hợp xấu nhất.
- Let's list the emergency contacts for each team. — Hãy liệt kê người liên hệ khẩn cấp của từng nhóm.
- The plan should be reviewed every six months. — Kế hoạch nên được xem lại mỗi sáu tháng.

**Hạ tầng dự phòng**
- Our data is replicated to another region. — Dữ liệu của chúng ta được sao chép sang khu vực khác.
- If the main server fails, the standby server takes over. — Nếu máy chủ chính hỏng, máy chủ dự phòng sẽ tiếp quản.
- The failover should happen automatically. — Việc chuyển đổi dự phòng nên diễn ra tự động.
- The generator starts within ten seconds. — Máy phát điện khởi động trong vòng mười giây.
- The UPS keeps the servers running for 30 minutes. — Bộ lưu điện giữ máy chủ chạy 30 phút.
- We have two internet providers for redundancy. — Chúng tôi dùng hai nhà mạng để dự phòng.
- Is the backup site in a different city? — Địa điểm dự phòng có ở thành phố khác không?
- How long does it take to restore the database? — Khôi phục cơ sở dữ liệu mất bao lâu?

**Khi sự cố xảy ra**
- We are experiencing an outage right now. — Chúng ta đang gặp sự cố gián đoạn ngay lúc này.
- The data center lost power at 9:15. — Trung tâm dữ liệu mất điện lúc 9:15.
- Please activate the disaster recovery plan. — Hãy kích hoạt kế hoạch khôi phục sau sự cố.
- Switch over to the backup site immediately. — Chuyển ngay sang địa điểm dự phòng.
- Who is going to notify the customers? — Ai sẽ thông báo cho khách hàng?
- Let's focus on the critical systems first. — Hãy tập trung vào các hệ thống trọng yếu trước.
- In the meantime, please work offline. — Trong lúc đó, hãy làm việc ngoại tuyến.
- Email is back online, but the CRM is still down. — Email đã hoạt động lại, nhưng CRM vẫn đang hỏng.
- We expect to be fully recovered by 2 p.m. — Chúng tôi dự kiến khôi phục hoàn toàn trước 2 giờ chiều.

**Thông báo cho nhân viên và khách hàng**
- We are currently experiencing technical problems. — Hiện chúng tôi đang gặp sự cố kỹ thuật.
- Our team is working hard to fix the issue. — Nhóm của chúng tôi đang nỗ lực sửa lỗi.
- We apologize for any inconvenience. — Chúng tôi xin lỗi vì sự bất tiện này.
- Please do not restart your computer until we tell you. — Vui lòng đừng khởi động lại máy cho đến khi chúng tôi báo.
- You can still use the mobile app in the meantime. — Trong lúc này bạn vẫn dùng được ứng dụng di động.
- The service has been restored. — Dịch vụ đã được khôi phục.
- No customer data was lost. — Không có dữ liệu khách hàng nào bị mất.
- We will send a full report within 48 hours. — Chúng tôi sẽ gửi báo cáo đầy đủ trong vòng 48 giờ.

**Diễn tập và đánh giá**
- We are going to run a disaster recovery drill on Saturday. — Chúng ta sẽ diễn tập khôi phục sau sự cố vào thứ Bảy.
- The drill showed that the restore took too long. — Buổi diễn tập cho thấy việc khôi phục mất quá lâu.
- Everyone should know what to do in an emergency. — Ai cũng nên biết phải làm gì khi khẩn cấp.
- The instructions are not clear enough. — Hướng dẫn chưa đủ rõ.
- Let's update the plan based on the test results. — Hãy cập nhật kế hoạch dựa trên kết quả kiểm thử.
- We met our RTO this time. — Lần này chúng ta đạt RTO.
- What would happen if the cloud provider went down? — Chuyện gì sẽ xảy ra nếu nhà cung cấp đám mây ngừng hoạt động?
- If we had a second data center, we would recover faster. — Nếu có trung tâm dữ liệu thứ hai, chúng ta sẽ khôi phục nhanh hơn.

## 3. Ngữ pháp

### a. Câu điều kiện loại 2 (giả định không có thật ở hiện tại)

Dùng khi **tưởng tượng, giả định** hoặc nói về tình huống ít khả năng xảy ra.

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **If + quá khứ đơn, would + V** | If the server **failed**, we **would lose** all orders. | Nếu máy chủ hỏng, chúng ta sẽ mất hết đơn hàng. |
| **If + were, would + V** (mọi ngôi) | If I **were** you, I **would test** the backup. | Nếu tôi là bạn, tôi sẽ kiểm thử bản sao lưu. |
| **could / might thay would** | If we had more budget, we **could** build a backup site. | Nếu có thêm ngân sách, chúng ta có thể xây địa điểm dự phòng. |
| **What would happen if + quá khứ?** | **What would happen if** the power went out? | Chuyện gì xảy ra nếu mất điện? |
| **Would + S + V ...?** | **Would** the system recover automatically? | Hệ thống có tự phục hồi không? |

> Loại 1 (Bài 293): có thể xảy ra thật — *If it fails, we **will** switch over.*
>
> Loại 2: giả định, ít khả thi — *If it **failed**, we **would** switch over.*
>
> Không dùng **would** trong mệnh đề **if**: ✗ *If we would have...* → ✓ *If we had...*

### b. Mệnh đề thời gian: when / as soon as / before / after / while / until

| Từ nối | Ví dụ | Nghĩa |
|---|---|---|
| **when** | **When** the power fails, the UPS starts. | Khi mất điện, bộ lưu điện khởi động. |
| **as soon as** (ngay khi) | Call me **as soon as** the system is back. | Gọi tôi ngay khi hệ thống hoạt động lại. |
| **before** | Save your work **before** the server shuts down. | Hãy lưu việc trước khi máy chủ tắt. |
| **after** | **After** we restore the data, we will test it. | Sau khi khôi phục dữ liệu, chúng tôi sẽ kiểm thử. |
| **while** (trong khi) | Please work offline **while** we fix the issue. | Hãy làm việc ngoại tuyến trong khi chúng tôi sửa lỗi. |
| **until** (cho đến khi) | Don't restart **until** we tell you. | Đừng khởi động lại cho đến khi chúng tôi báo. |

> Nói về tương lai, mệnh đề thời gian dùng **hiện tại đơn**: ✗ *as soon as it will be ready* → ✓ *as soon as it is ready*.

### c. In case / in case of / if

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **in case + mệnh đề** (phòng khi) | Keep a copy **in case** the server fails. | Hãy giữ bản sao phòng khi máy chủ hỏng. |
| **in case of + danh từ** | Use this number **in case of** an emergency. | Dùng số này khi có khẩn cấp. |
| **if + mệnh đề** (nếu xảy ra, mới làm) | **If** the server fails, call the IT team. | Nếu máy chủ hỏng, hãy gọi nhóm IT. |

> **in case** = làm trước để phòng ngừa; **if** = làm sau khi việc đó xảy ra.

### d. Thì hiện tại hoàn thành tiếp diễn khi báo cáo sự cố (have/has been + V-ing)

| Ví dụ | Nghĩa |
|---|---|
| We **have been working** on the issue since 9 a.m. | Chúng tôi đã xử lý sự cố từ 9 giờ sáng. |
| The site **has been running** slowly all morning. | Trang web chạy chậm suốt buổi sáng. |
| How long **has** the CRM **been down**? | CRM hỏng được bao lâu rồi? |

> Dùng **since + mốc thời gian** hoặc **for + khoảng thời gian**: *since 9 a.m.*, *for two hours*.

## 4. Hội thoại mẫu

**Xây dựng kế hoạch:**

> **Manager:** Do we have a disaster recovery plan for the payment system?
>
> **Minh:** Yes, but it hasn't been updated for a year.
>
> **Manager:** What is our RTO?
>
> **Minh:** Two hours. But if the main server failed today, I think it would take four hours.
>
> **Manager:** That's too long. What would help?
>
> **Minh:** If we had a standby server, we could switch over in ten minutes.

**Mất điện tại trung tâm dữ liệu:**

> **Hà:** The data center lost power at 9:15. We are in an outage.
>
> **Tom:** Did the UPS start?
>
> **Hà:** Yes, but it only lasts 30 minutes. The generator hasn't started yet.
>
> **Tom:** Let's activate the disaster recovery plan. Please switch over to the backup site.
>
> **Hà:** Understood. I'll notify the support team as soon as the switch is done.

**Thông báo cho nhân viên:**

> **Lan:** Hello, everyone. We are currently experiencing technical problems with the CRM.
>
> **Nam:** How long has it been down?
>
> **Lan:** For about an hour. The IT team is working hard to fix it.
>
> **Nam:** What should we do in the meantime?
>
> **Lan:** Please work offline and write down customer requests. Don't restart your computer until we tell you.

**Chuyển sang địa điểm dự phòng:**

> **Tom:** The failover should happen automatically. Did it work?
>
> **Hà:** Email is back online, but the CRM is still down.
>
> **Tom:** Let's focus on the critical systems first.
>
> **Hà:** OK. We expect to be fully recovered by 2 p.m.
>
> **Tom:** Good. Please tell me as soon as the CRM is back.

**Diễn tập khôi phục:**

> **Anna:** We are going to run a recovery drill on Saturday. Everyone should know what to do.
>
> **Minh:** What will we test?
>
> **Anna:** We will restore the database from the backup and measure the time.
>
> **Minh:** Last time it took too long. If we had better instructions, we would be faster.
>
> **Anna:** Good point. Please update the document before the drill.

**Báo cáo sau sự cố cho khách hàng:**

> **Customer:** Is my data safe? What happened this morning?
>
> **Support:** We apologize for any inconvenience. A power failure caused the outage.
>
> **Customer:** Was any data lost?
>
> **Support:** No customer data was lost. The service has been restored.
>
> **Customer:** Will it happen again?
>
> **Support:** We will send a full report within 48 hours, and we are adding more redundancy.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. downtime → **thời gian hệ thống ngừng hoạt động**
2. failover → **tự động chuyển sang hệ thống dự phòng**
3. single point of failure → **điểm lỗi duy nhất**
4. drill → **buổi diễn tập**
5. replication → **sao chép dữ liệu liên tục**
6. contingency plan → **phương án dự phòng**

**Bài 2.** Chia động từ trong ngoặc (câu điều kiện loại 2):
1. If the server (fail) ___, we (lose) ___ all the orders. → **failed / would lose**
2. If we (have) ___ a second data center, we (recover) ___ faster. → **had / would recover**
3. What (happen) ___ if the cloud provider (go) ___ down? → **would happen / went**
4. If I (be) ___ you, I (test) ___ the backup today. → **were / would test**

**Bài 3.** Chọn **when**, **as soon as**, **before**, **while** hoặc **until**:
1. Save your work ___ the server shuts down. → **before**
2. Please work offline ___ we fix the issue. → **while**
3. Don't restart your computer ___ we tell you. → **until**
4. Call me ___ the system is back online. → **as soon as**

**Bài 4.** Chọn **in case**, **in case of** hoặc **if**:
1. Keep a copy of the files ___ the server fails. → **in case**
2. Use this phone number ___ an emergency. → **in case of**
3. ___ the server fails, call the IT team immediately. → **If**
4. Take an umbrella ___ it rains. → **in case**

**Bài 5.** Điền **for** hoặc **since**:
1. We have been working on the issue ___ 9 a.m. → **since**
2. The site has been slow ___ two hours. → **for**
3. The CRM has been down ___ this morning. → **since**
4. How long has the VPN been offline? — ___ about 30 minutes. → **For**

**Bài 6.** Viết tự do: Em viết thông báo 4-5 câu gửi nhân viên về sự cố mất điện: nêu vấn đề, việc cần làm trong lúc chờ và thời gian dự kiến khắc phục. Dùng ít nhất một mệnh đề thời gian và một câu có **have/has been + V-ing**.
→ **Mẫu:** Dear all, we are currently experiencing a power failure at the data center. The IT team has been working on the issue since 9 a.m. Please work offline while we fix it, and don't restart your computer until we tell you. We expect all systems to be back online by 2 p.m. We apologize for any inconvenience.
