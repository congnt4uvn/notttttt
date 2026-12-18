# Bài 255: Họp nhìn lại và phân tích sự cố (Retrospectives and Blameless Postmortems)

## 1. Từ vựng

### Họp nhìn lại (retrospective)

| Tiếng Anh | Nghĩa |
|---|---|
| **retrospective (retro)** | buổi họp nhìn lại sau mỗi sprint |
| **what went well** | điều đã làm tốt |
| **what didn't go well** | điều chưa tốt |
| **lessons learned** | bài học rút ra |
| **action item** | việc cần làm sau cuộc họp |
| **improvement** | sự cải thiện |
| **facilitator** | người điều phối buổi họp |
| **to reflect on** | suy ngẫm, nhìn lại |
| **to celebrate a win** | ăn mừng một thành quả |
| **to vote on** | bỏ phiếu chọn |
| **team morale** | tinh thần của nhóm |
| **recurring problem** | vấn đề lặp đi lặp lại |

### Phân tích sự cố (postmortem)

| Tiếng Anh | Nghĩa |
|---|---|
| **postmortem** | báo cáo phân tích sau sự cố |
| **blameless** | không đổ lỗi cho cá nhân |
| **timeline** | dòng thời gian diễn biến sự cố |
| **root cause** | nguyên nhân gốc |
| **contributing factor** | yếu tố góp phần |
| **impact** | tác động, ảnh hưởng |
| **outage / downtime** | thời gian hệ thống ngừng hoạt động |
| **detection time** | thời gian phát hiện |
| **resolution time** | thời gian khắc phục |
| **workaround** | giải pháp tạm thời |
| **safeguard** | biện pháp bảo vệ |
| **follow-up** | việc theo dõi tiếp sau đó |
| **to escalate** | báo cáo lên cấp cao hơn |
| **to prevent a recurrence** | ngăn sự cố tái diễn |
| **to take ownership** | nhận trách nhiệm xử lý |

## 2. Mẫu câu

**Mở đầu buổi họp nhìn lại**
- Let's start the retrospective. — Ta bắt đầu buổi họp nhìn lại nhé.
- The goal is to improve, not to blame anyone. — Mục tiêu là cải thiện, không phải đổ lỗi cho ai.
- Let's look back at the last two weeks. — Ta cùng nhìn lại hai tuần vừa qua.
- Please add your notes to the board. — Hãy thêm ghi chú của bạn lên bảng.
- We have thirty minutes, so let's stay focused. — Ta có ba mươi phút, nên hãy tập trung nhé.
- Let's begin with what went well. — Ta bắt đầu với những điều đã tốt.
- Everyone's opinion matters. — Ý kiến của ai cũng quan trọng.
- This is a safe space to speak honestly. — Đây là nơi an toàn để nói thật lòng.

**Nói về điều đã làm tốt**
- We delivered all the planned stories. — Ta đã hoàn thành tất cả các story dự kiến.
- The new test process saved us a lot of time. — Quy trình kiểm thử mới giúp ta tiết kiệm nhiều thời gian.
- I really appreciate how quickly the team helped me. — Tôi thật sự cảm kích vì nhóm đã giúp tôi rất nhanh.
- Thanks to the code reviews, we found bugs early. — Nhờ các buổi review code, ta tìm ra lỗi sớm.
- Our communication has improved a lot. — Việc giao tiếp của nhóm đã tốt lên nhiều.
- Great job on the release, everyone! — Làm tốt lắm về đợt phát hành, mọi người!
- The demo went better than we expected. — Buổi demo diễn ra tốt hơn ta mong đợi.
- Let's keep doing the daily stand-ups. — Ta hãy tiếp tục họp stand-up hằng ngày.

**Nói về điều chưa tốt**
- We underestimated the amount of work. — Ta đã đánh giá thấp khối lượng công việc.
- The requirements kept changing in the middle of the sprint. — Yêu cầu cứ thay đổi giữa sprint.
- We spent too much time in meetings. — Ta mất quá nhiều thời gian họp.
- Some tasks were blocked for several days. — Một số công việc bị chặn nhiều ngày.
- I was waiting for the test environment all week. — Tôi chờ môi trường kiểm thử cả tuần.
- The handover wasn't clear enough. — Việc bàn giao chưa đủ rõ ràng.
- We should have asked for help earlier. — Lẽ ra ta nên nhờ giúp đỡ sớm hơn.
- The same problem happened again. — Vấn đề cũ lại xảy ra lần nữa.

**Đề xuất cải thiện**
- What can we do differently next time? — Lần sau ta có thể làm khác đi thế nào?
- I suggest that we limit the work in progress. — Tôi đề xuất ta giới hạn số việc đang làm.
- Let's try pair programming for the difficult tasks. — Hãy thử lập trình cặp cho các việc khó.
- We need to write clearer acceptance criteria. — Ta cần viết tiêu chí nghiệm thu rõ ràng hơn.
- Who can take ownership of this action item? — Ai có thể nhận việc này?
- Let's review this action item at the next retro. — Hãy xem lại việc này ở buổi retro sau.
- If we had started testing earlier, we wouldn't have missed the deadline. — Nếu ta bắt đầu kiểm thử sớm hơn, ta đã không trễ hạn.
- I wish we had more time for planning. — Ước gì ta có nhiều thời gian hơn cho việc lập kế hoạch.

**Mở đầu báo cáo sự cố (postmortem)**
- This document describes the outage on May 3rd. — Tài liệu này mô tả sự cố ngừng hệ thống ngày 3 tháng 5.
- The system was down for forty minutes. — Hệ thống ngừng hoạt động bốn mươi phút.
- About 2,000 customers were affected. — Khoảng 2.000 khách hàng bị ảnh hưởng.
- The incident was detected by the monitoring tool at 9:05. — Sự cố được công cụ giám sát phát hiện lúc 9:05.
- The root cause was an expired security certificate. — Nguyên nhân gốc là chứng chỉ bảo mật đã hết hạn.
- No data was lost. — Không có dữ liệu nào bị mất.
- This postmortem is blameless. — Báo cáo này không đổ lỗi cho cá nhân.
- Here is the timeline of events. — Đây là dòng thời gian của các sự kiện.

**Mô tả diễn biến sự cố**
- At 9:00, the deployment started. — Lúc 9:00, việc triển khai bắt đầu.
- While the deployment was running, error rates went up. — Trong lúc triển khai đang chạy, tỷ lệ lỗi tăng lên.
- By the time we noticed, many users had already left. — Lúc ta nhận ra thì nhiều người dùng đã rời đi.
- The on-call engineer was paged at 9:10. — Kỹ sư trực được gọi lúc 9:10.
- She escalated the issue to the team lead. — Cô ấy báo sự cố lên trưởng nhóm.
- We rolled back the change at 9:35. — Ta đã quay lại bản cũ lúc 9:35.
- Service was fully restored at 9:45. — Dịch vụ được khôi phục hoàn toàn lúc 9:45.
- We applied a workaround until the real fix was ready. — Ta dùng giải pháp tạm cho đến khi bản sửa thật sẵn sàng.

**Tìm nguyên nhân gốc**
- Why did the alert not fire? — Tại sao cảnh báo không kêu?
- What was different this time? — Lần này có gì khác?
- The outage was caused by a configuration error. — Sự cố gây ra bởi một lỗi cấu hình.
- It happened because nobody had checked the expiry date. — Nó xảy ra vì không ai kiểm tra ngày hết hạn.
- A missing test contributed to the problem. — Việc thiếu một bài kiểm thử đã góp phần gây ra vấn đề.
- As a result of the change, the database ran out of space. — Do thay đổi đó, cơ sở dữ liệu hết dung lượng.
- We asked "why" five times to find the real cause. — Ta hỏi "tại sao" năm lần để tìm nguyên nhân thật.
- The problem wasn't a person; it was a gap in our process. — Vấn đề không nằm ở một người mà ở lỗ hổng trong quy trình.

**Biện pháp phòng ngừa**
- We will add an alert for certificate expiry. — Ta sẽ thêm cảnh báo cho việc chứng chỉ hết hạn.
- To prevent a recurrence, we're going to automate the renewal. — Để ngăn tái diễn, ta sẽ tự động hóa việc gia hạn.
- Every deployment must have a rollback plan. — Mỗi lần triển khai phải có kế hoạch quay lui.
- Anna will update the runbook by Friday. — Anna sẽ cập nhật sổ tay xử lý trước thứ Sáu.
- We'll run a drill every quarter. — Mỗi quý ta sẽ diễn tập một lần.
- The fix has been tested in staging. — Bản sửa đã được kiểm thử trên môi trường staging.
- We'll review the progress in two weeks. — Ta sẽ xem lại tiến độ sau hai tuần.
- Let's share the lessons learned with other teams. — Hãy chia sẻ bài học với các nhóm khác.

**Góp ý mà không đổ lỗi**
- Instead of "You broke it," say "The change caused an error." — Thay vì "Bạn làm hỏng nó", hãy nói "Thay đổi đó gây ra lỗi."
- Anyone could have made the same mistake. — Ai cũng có thể mắc lỗi tương tự.
- I think the process failed, not the person. — Tôi nghĩ quy trình đã thất bại, không phải con người.
- Thank you for being open about what happened. — Cảm ơn bạn đã cởi mở về những gì đã xảy ra.
- It would have helped if the documentation had been clearer. — Sẽ có ích nếu tài liệu rõ ràng hơn.
- I'd like to understand what you were thinking at that moment. — Tôi muốn hiểu lúc đó bạn đã nghĩ gì.
- Mistakes are a chance to learn. — Sai lầm là cơ hội để học hỏi.
- Let's focus on how to fix it. — Hãy tập trung vào cách khắc phục.

## 3. Ngữ pháp

### a. Quá khứ đơn và quá khứ tiếp diễn: kể diễn biến sự cố

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **Quá khứ đơn** (hành động xong, có thời điểm) | The server **crashed** at 9:00. | Máy chủ sập lúc 9:00. |
| **Quá khứ tiếp diễn** (đang diễn ra) | We **were deploying** the update. | Lúc đó ta đang triển khai bản cập nhật. |
| **while** + quá khứ tiếp diễn | **While** we **were testing**, the alert fired. | Trong lúc ta đang kiểm thử, cảnh báo kêu. |
| **when** + quá khứ đơn (cắt ngang) | We were testing **when** the server **crashed**. | Ta đang kiểm thử thì máy chủ sập. |
| Hai hành động song song | She **was fixing** the bug while I **was updating** the status page. | Cô ấy sửa lỗi trong khi tôi cập nhật trang trạng thái. |

> Dùng **quá khứ tiếp diễn** (was/were + V-ing) cho hành động *đang diễn ra làm nền*, và **quá khứ đơn** cho hành động *xảy ra cắt ngang*. Động từ chỉ trạng thái (know, have, want) thường không dùng tiếp diễn.

### b. Quá khứ hoàn thành (Past perfect): had + V3

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **had + V3** (xảy ra trước một mốc quá khứ khác) | The certificate **had expired** before we noticed. | Chứng chỉ đã hết hạn trước khi ta nhận ra. |
| **By the time** + quá khứ đơn, ... **had** + V3 | **By the time** we arrived, they **had** already **fixed** it. | Lúc ta đến, họ đã sửa xong rồi. |
| **hadn't + V3** | We **hadn't tested** the change. | Ta chưa kiểm thử thay đổi đó. |
| **after / before** + past perfect | **After** the engineer **had restarted** the server, it worked. | Sau khi kỹ sư khởi động lại máy chủ, nó chạy được. |
| **Had ... yet?** | **Had** anyone **checked** the logs **yet**? | Đã ai kiểm tra log chưa? |

> Khi kể hai việc theo thứ tự: việc **xảy ra trước** dùng **had + V3**, việc **xảy ra sau** dùng **quá khứ đơn**.

### c. should have / shouldn't have / could have + V3: nhận xét về điều đã qua

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **should have + V3** (lẽ ra nên làm) | We **should have tested** it first. | Lẽ ra ta nên kiểm thử trước. |
| **shouldn't have + V3** (lẽ ra không nên) | We **shouldn't have deployed** on Friday. | Lẽ ra ta không nên triển khai vào thứ Sáu. |
| **could have + V3** (đã có thể, nhưng không) | We **could have avoided** the outage. | Ta đã có thể tránh được sự cố. |
| **needn't have + V3** (không cần thiết đã làm) | You **needn't have worked** all night. | Bạn lẽ ra không cần làm cả đêm. |
| **would have + V3** | The alert **would have helped** us. | Cảnh báo lẽ ra đã giúp ta. |

> Trong postmortem không đổ lỗi, hãy dùng **we** thay vì **you**: *We should have added an alert* (thay vì *You should have added an alert*).

### d. I wish / If only + quá khứ hoàn thành: tiếc nuối chuyện đã qua

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **I wish** + had + V3 | **I wish** we **had written** more tests. | Ước gì ta đã viết nhiều bài kiểm thử hơn. |
| **If only** + had + V3 | **If only** we **had known** about the limit. | Giá mà ta biết về giới hạn đó. |
| **If** + had + V3, would have + V3 | **If** we **had backed up** the data, we **would have** recovered faster. | Nếu ta đã sao lưu, ta đã khôi phục nhanh hơn. |
| **I wish** + quá khứ đơn (hiện tại) | **I wish** we **had** more time. | Ước gì ta có nhiều thời gian hơn. |
| **I wish** + would (mong người khác đổi) | **I wish** the meetings **would** be shorter. | Ước gì các cuộc họp ngắn hơn. |

> **I wish** + quá khứ đơn nói về *hiện tại*; **I wish** + had + V3 nói về *quá khứ*.

### e. Nguyên nhân gốc và yếu tố góp phần

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **be caused by** + danh từ | The outage **was caused by** a bad update. | Sự cố gây ra bởi một bản cập nhật lỗi. |
| **result from** + danh từ | The delay **resulted from** unclear requirements. | Sự chậm trễ bắt nguồn từ yêu cầu không rõ. |
| **due to / because of / owing to** + danh từ | **Due to** a typo, the job failed. | Do một lỗi đánh máy, công việc thất bại. |
| **thanks to** (nguyên nhân tốt) | **Thanks to** the alert, we reacted fast. | Nhờ cảnh báo, ta phản ứng nhanh. |
| **as a result of** | **As a result of** the change, traffic dropped. | Do thay đổi đó, lưu lượng giảm. |
| **contribute to** | Fatigue **contributed to** the mistake. | Sự mệt mỏi góp phần gây ra lỗi. |
| **that's why** | The test was missing. **That's why** we didn't catch it. | Bài kiểm thử bị thiếu. Đó là lý do ta không phát hiện. |

> **because** + mệnh đề; **because of / due to** + danh từ hoặc V-ing. **thanks to** chỉ dùng khi nguyên nhân mang lại kết quả *tốt*.

### f. Bị động trong báo cáo sự cố

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **was / were + V3** (quá khứ) | The issue **was detected** at 9:05. | Sự cố được phát hiện lúc 9:05. |
| **has / have been + V3** | The bug **has been fixed**. | Lỗi đã được sửa. |
| **will be + V3** | The runbook **will be updated**. | Sổ tay sẽ được cập nhật. |
| **had been + V3** | The alert **had been turned off**. | Cảnh báo đã bị tắt từ trước. |
| **was being + V3** | The server **was being restarted**. | Máy chủ lúc đó đang được khởi động lại. |
| **by + người** (khi cần nêu) | The fix **was approved by** the CTO. | Bản sửa được CTO duyệt. |

> Bị động giúp báo cáo **khách quan, không đổ lỗi**: *The wrong file was uploaded* thay vì *Tom uploaded the wrong file*.

### g. Số liệu về thời gian và mức ảnh hưởng

| Mẫu câu | Ví dụ | Nghĩa |
|---|---|---|
| **for** + khoảng thời gian | The site was down **for** 40 minutes. | Trang web ngừng 40 phút. |
| **from ... to ...** | The outage lasted **from** 9:00 **to** 9:40. | Sự cố kéo dài từ 9:00 đến 9:40. |
| **at** + giờ | The alert fired **at** 9:05. | Cảnh báo kêu lúc 9:05. |
| **It took ... to** + V | **It took** 30 minutes **to** find the cause. | Mất 30 phút để tìm nguyên nhân. |
| **about / roughly / nearly** | **Nearly** 5% of orders failed. | Gần 5% đơn hàng thất bại. |
| **affect** + người / hệ thống | The error **affected** 2,000 users. | Lỗi ảnh hưởng 2.000 người dùng. |

## 4. Hội thoại mẫu

**Họp nhìn lại cuối sprint:**

> **Hoa (Facilitator):** Welcome, everyone. Let's start with what went well.
>
> **Tom (Developer):** Thanks to the code reviews, we found most bugs early.
>
> **Mai (Tester):** I agree. Also, the demo went better than we expected.
>
> **Hoa:** Great. Now, what didn't go well?
>
> **Tom:** The requirements kept changing, so we underestimated the work.
>
> **Mai:** And I was waiting for the test environment for two days.
>
> **Hoa:** What can we do differently next time?
>
> **Tom:** I suggest that we freeze the requirements after the planning meeting.
>
> **Hoa:** Good idea. Mai, can you take ownership of the environment issue?
>
> **Mai:** Sure. I'll talk to the IT team today.

**Phân tích sự cố ngừng hệ thống:**

> **Ken (Manager):** Let's go through the timeline. When did the outage start?
>
> **Lan (On-call Engineer):** It started at 9:00. I was paged at 9:05, and I escalated it at 9:10.
>
> **Ken:** What was the root cause?
>
> **Lan:** A security certificate had expired. Nobody had checked the expiry date.
>
> **Ken:** Why didn't the monitoring tool warn us?
>
> **Lan:** There was no alert for it. We should have added one earlier.
>
> **Ken:** I wish we had caught it sooner. How long was the system down?
>
> **Lan:** For about forty minutes, and around 2,000 users were affected.

**Nói chuyện không đổ lỗi:**

> **Sara (Team Lead):** Minh, thank you for being open about what happened.
>
> **Minh (Junior Developer):** I'm sorry. I deployed the wrong file.
>
> **Sara:** Please don't blame yourself. Anyone could have made the same mistake.
>
> **Minh:** I wish I had double-checked it.
>
> **Sara:** The real problem is that we didn't have a review step. That's the gap in our process.
>
> **Minh:** So what will we change?
>
> **Sara:** We'll add a checklist, and every deployment will be approved by a second person.
>
> **Minh:** That makes sense. I'd like to write the checklist.

**Theo dõi việc sau sự cố:**

> **Dung (Developer):** The certificate renewal has been automated, and the alert has been added.
>
> **Ken (Manager):** Has it been tested in staging?
>
> **Dung:** Yes, it was tested yesterday, and it worked fine.
>
> **Ken:** Good. What else do we need to prevent a recurrence?
>
> **Dung:** Anna will update the runbook by Friday, and we'll run a drill every quarter.
>
> **Ken:** Perfect. Let's share the lessons learned with the other teams.
>
> **Dung:** I'll send the summary after lunch.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. root cause → **nguyên nhân gốc**
2. blameless → **không đổ lỗi cho cá nhân**
3. workaround → **giải pháp tạm thời**
4. lessons learned → **bài học rút ra**
5. outage → **thời gian hệ thống ngừng hoạt động**
6. to take ownership → **nhận trách nhiệm xử lý**

**Bài 2.** Chọn quá khứ đơn hoặc quá khứ tiếp diễn:
1. We ___ the update when the server crashed. (deploy) → **were deploying**
2. The alert ___ at 9:05. (fire) → **fired**
3. While she ___ the logs, I called the vendor. (check) → **was checking**
4. The engineer ___ the change at 9:35. (roll back) → **rolled back**
5. The users ___ errors when we noticed the problem. (see) → **were seeing**
6. He ___ the server, and then the site came back. (restart) → **restarted**

**Bài 3.** Chia động từ ở quá khứ hoàn thành hoặc quá khứ đơn:
1. The certificate ___ before we noticed. (expire) → **had expired**
2. By the time we arrived, they ___ it. (already / fix) → **had already fixed**
3. We ___ the change before the incident. (not / test) → **hadn't tested**
4. After she ___ the server, it worked. (restart) → **had restarted**
5. When I opened the file, someone ___ it. (already / delete) → **had already deleted**
6. Before the outage, the alert ___ off. (turn) → **had been turned**

**Bài 4.** Điền should have / shouldn't have / could have / I wish:
1. We ___ tested it first. (lẽ ra nên) → **should have**
2. We ___ deployed on Friday evening. (lẽ ra không nên) → **shouldn't have**
3. We ___ avoided the outage with a simple alert. (đã có thể) → **could have**
4. ___ we had written more tests. (ước gì) → **I wish**
5. If we had backed up the data, we ___ recovered faster. (đã có thể) → **would have**
6. ___ we had known about the limit! (giá mà) → **If only**

**Bài 5.** Chọn từ đúng:
1. The outage was ___ a bad update. (caused by / because) → **caused by**
2. ___ a typo, the job failed. (Due to / Because) → **Due to**
3. ___ the alert, we reacted quickly. (Thanks to / Because) → **Thanks to**
4. We didn't test it. ___ we missed the bug. (That's why / Because of) → **That's why**
5. The issue ___ detected at 9:05. (was / were) → **was**
6. The site was down ___ 40 minutes. (for / since) → **for**

**Bài 6.** Viết tự do: tuần trước, trang web của công ty ngừng hoạt động 30 phút vì một lỗi cấu hình. Hãy viết 4-5 câu cho báo cáo postmortem: (1) mô tả tác động, (2) nêu nguyên nhân gốc bằng câu bị động, (3) nói điều lẽ ra nên làm với *should have*, (4) đưa ra biện pháp phòng ngừa với *will*.
→ **Mẫu:** The website was down for 30 minutes, and about 500 users were affected. The outage was caused by a configuration error. We should have tested the change in staging first. To prevent a recurrence, a review step will be added to every deployment, and Tom will update the checklist by Friday.
