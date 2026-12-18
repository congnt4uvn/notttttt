# Bài 250: Ước lượng công sức và lập kế hoạch sprint (Estimation & Sprint Planning)

## 1. Từ vựng

### Ước lượng và kế hoạch

| Tiếng Anh | Nghĩa |
|---|---|
| **estimate** | ước lượng, bản ước tính |
| **effort** | công sức, khối lượng công việc |
| **story point** | điểm story (đơn vị ước lượng độ phức tạp) |
| **sprint** | chu kỳ làm việc ngắn (thường 1–2 tuần) |
| **backlog** | danh sách việc tồn đọng cần làm |
| **user story** | yêu cầu mô tả từ góc nhìn người dùng |
| **task / sub-task** | công việc / việc nhỏ |
| **velocity** | tốc độ làm việc trung bình của nhóm mỗi sprint |
| **capacity** | năng lực, quỹ thời gian của nhóm |
| **scope** | phạm vi công việc |
| **scope creep** | phạm vi bị phình dần ngoài kế hoạch |
| **buffer** | thời gian dự phòng |
| **dependency** | sự phụ thuộc giữa các việc |
| **blocker** | vật cản, việc đang chặn tiến độ |
| **milestone** | cột mốc |
| **deliverable** | sản phẩm bàn giao |
| **acceptance criteria** | tiêu chí nghiệm thu |
| **definition of done** | định nghĩa "hoàn thành" |
| **ballpark figure** | con số ước chừng |
| **man-day / person-day** | ngày công |

### Động từ và tính từ hay dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **to estimate** | ước tính |
| **to break down** | chia nhỏ (công việc) |
| **to prioritize** | ưu tiên hóa |
| **to commit to** | cam kết thực hiện |
| **to allocate / to assign** | phân bổ / giao việc |
| **to underestimate / to overestimate** | ước lượng thấp / cao quá |
| **to slip** | bị trễ (tiến độ) |
| **to carry over** | chuyển sang sprint sau |
| **to groom / to refine (the backlog)** | rà soát, làm rõ backlog |
| **to re-estimate** | ước lượng lại |
| **ahead of / on / behind schedule** | sớm hơn / đúng / trễ tiến độ |
| **realistic** | thực tế |
| **tight** | sát sao, gấp |
| **vague** | mơ hồ |
| **straightforward** | đơn giản, dễ hiểu |
| **time-consuming** | tốn thời gian |

### Cụm thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **rule of thumb** | quy tắc kinh nghiệm |
| **best-case / worst-case scenario** | kịch bản tốt nhất / xấu nhất |
| **to add a buffer** | thêm thời gian dự phòng |
| **to run out of time** | hết thời gian |
| **to take on too much** | nhận quá nhiều việc |
| **to hit the deadline** | kịp hạn chót |
| **to miss the deadline** | trễ hạn chót |
| **to be on track** | đi đúng hướng, đúng tiến độ |
| **to move the goalposts** | thay đổi yêu cầu giữa chừng |
| **a quick win** | thành quả nhanh, dễ đạt |

## 2. Mẫu câu

**Hỏi về thời gian và công sức**
- How long will this task take? — Việc này mất bao lâu?
- How many story points is this ticket? — Ticket này mấy điểm?
- What's your estimate for the login feature? — Bạn ước tính tính năng đăng nhập thế nào?
- How much effort is involved? — Cần bao nhiêu công sức?
- Can you give me a ballpark figure? — Bạn cho tôi con số ước chừng được không?
- When can you deliver the first version? — Khi nào bạn giao được bản đầu tiên?
- Is two weeks realistic? — Hai tuần có thực tế không?
- Do we have enough capacity this sprint? — Sprint này ta có đủ năng lực không?

**Đưa ra ước lượng**
- I'd estimate about three days. — Tôi ước tính khoảng ba ngày.
- It should take roughly five hours. — Việc này khoảng năm tiếng.
- It will probably take a week, including testing. — Có lẽ mất một tuần, gồm cả kiểm thử.
- At the very least, we need two days. — Ít nhất ta cần hai ngày.
- It could take up to ten days in the worst case. — Tối đa có thể mất mười ngày nếu xấu nhất.
- This is a straightforward fix. — Đây là lỗi dễ sửa.
- I'd give it five story points. — Tôi chấm việc này năm điểm.
- That's just a rough estimate. — Đó chỉ là ước lượng sơ bộ.

**Sprint planning**
- Let's go through the backlog. — Ta cùng xem qua backlog nhé.
- Which stories are the highest priority? — Những story nào ưu tiên cao nhất?
- Our velocity is around 30 points per sprint. — Tốc độ của nhóm khoảng 30 điểm mỗi sprint.
- We can commit to 28 points this sprint. — Sprint này ta cam kết được 28 điểm.
- Let's break this story down into smaller tasks. — Hãy chia story này thành các việc nhỏ hơn.
- Who can take this ticket? — Ai nhận ticket này?
- I'll assign it to Minh. — Tôi sẽ giao cho Minh.
- What's the definition of done for this story? — Tiêu chí "hoàn thành" của story này là gì?

**Nêu rủi ro và phụ thuộc**
- This task depends on the API team. — Việc này phụ thuộc vào nhóm API.
- We can't start until the design is approved. — Ta không thể bắt đầu cho đến khi thiết kế được duyệt.
- I'm blocked by a missing test account. — Tôi bị chặn vì thiếu tài khoản thử nghiệm.
- There's a risk that we might underestimate the testing. — Có rủi ro là ta ước lượng thấp phần kiểm thử.
- We should add a buffer of 20%. — Ta nên thêm 20% thời gian dự phòng.
- The requirements are still vague. — Yêu cầu vẫn còn mơ hồ.
- If the scope grows, we'll miss the deadline. — Nếu phạm vi phình ra, ta sẽ trễ hạn.
- We'd better clarify this before we estimate. — Ta nên làm rõ việc này trước khi ước lượng.

**Báo cáo tiến độ**
- We're on track to finish by Friday. — Ta đang đúng tiến độ để xong trước thứ Sáu.
- We're two days behind schedule. — Ta đang trễ hai ngày so với kế hoạch.
- The task is about 70% complete. — Việc này xong khoảng 70%.
- We've finished most of the stories. — Ta đã xong phần lớn các story.
- Two stories will be carried over to the next sprint. — Hai story sẽ chuyển sang sprint sau.
- It took longer than we expected. — Việc này mất nhiều thời gian hơn dự kiến.
- The team said that they needed more time. — Nhóm nói rằng họ cần thêm thời gian.
- I'll let you know if anything changes. — Có gì thay đổi tôi sẽ báo bạn.

**Thương lượng phạm vi và hạn chót**
- Can we reduce the scope to hit the deadline? — Ta thu hẹp phạm vi để kịp hạn được không?
- We can deliver the core features first. — Ta có thể giao các tính năng cốt lõi trước.
- Adding that feature would take another week. — Thêm tính năng đó sẽ mất thêm một tuần.
- I'm afraid we can't promise that date. — Tôi e là ta không thể hứa ngày đó.
- Which task can we drop or postpone? — Việc nào có thể bỏ hoặc hoãn?
- Let's focus on the quick wins first. — Hãy tập trung vào các việc nhanh gọn trước.
- Could we move the deadline by a few days? — Ta dời hạn vài ngày được không?
- Let's re-estimate once we have more details. — Có thêm chi tiết ta sẽ ước lượng lại.

**Dành cho dân IT: ước lượng kỹ thuật**
- I need to check the legacy code before I can estimate. — Tôi cần xem mã cũ trước khi ước lượng.
- Testing usually takes as long as development. — Kiểm thử thường mất bằng thời gian phát triển.
- Database migration is the riskiest part. — Di chuyển cơ sở dữ liệu là phần rủi ro nhất.
- We should timebox this investigation to two days. — Ta nên giới hạn việc tìm hiểu này trong hai ngày.
- Let's do a quick spike to reduce the uncertainty. — Hãy làm một bản khảo sát nhanh để giảm bất định.
- The estimate doesn't include code review and deployment. — Ước lượng này chưa gồm review mã và triển khai.
- Technical debt is slowing down our velocity. — Nợ kỹ thuật đang làm chậm tốc độ của nhóm.
- Let's use planning poker to estimate. — Ta dùng planning poker để ước lượng nhé.

## 3. Ngữ pháp

### a. Nói số lượng ước chừng: about / around / roughly / approximately / at least / up to

| Từ | Ví dụ | Nghĩa |
|---|---|---|
| **about / around** | It takes **about** three days. | Mất khoảng ba ngày. |
| **roughly** | It's **roughly** 50 hours of work. | Khoảng 50 giờ làm. |
| **approximately** (trang trọng) | **Approximately** 20 users are affected. | Khoảng 20 người dùng bị ảnh hưởng. |
| **at least** | We need **at least** two testers. | Cần ít nhất hai người kiểm thử. |
| **at most / no more than** | It takes **at most** a day. | Tối đa một ngày. |
| **up to** | It may take **up to** a week. | Có thể mất tới một tuần. |
| **between ... and ...** | It takes **between** 3 **and** 5 days. | Mất từ 3 đến 5 ngày. |
| **more than / less than** | It took **more than** a month. | Mất hơn một tháng. |

> **about / around / roughly** dùng cho văn nói; **approximately** dùng cho báo cáo, email trang trọng.

### b. Nói về khả năng: probably / likely / unlikely / be expected to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **will probably** + V | We **will probably** finish on Friday. | Có lẽ ta sẽ xong vào thứ Sáu. |
| **be likely to** + V | The release **is likely to** slip. | Bản phát hành có khả năng bị trễ. |
| **be unlikely to** + V | We **are unlikely to** hit the deadline. | Ta khó mà kịp hạn. |
| **be expected to** + V | The fix **is expected to** take a day. | Việc sửa dự kiến mất một ngày. |
| **be supposed to** + V | I **was supposed to** finish yesterday. | Lẽ ra tôi phải xong từ hôm qua. |
| **There's a chance that** + mệnh đề | **There's a chance that** we'll need more time. | Có khả năng ta cần thêm thời gian. |
| **definitely / certainly** | It **will definitely** be ready. | Chắc chắn sẽ xong. |

> Vị trí của **probably**: đứng **sau will**, nhưng **trước won't**. Ví dụ: *It **will probably** work.* / *It **probably won't** work.*

### c. Thì quá khứ đơn và hiện tại hoàn thành khi báo tiến độ

| Thì | Ví dụ | Nghĩa |
|---|---|---|
| **Quá khứ đơn** (việc xong, có mốc thời gian) | We **finished** the login page **yesterday**. | Hôm qua ta xong trang đăng nhập. |
| **Hiện tại hoàn thành** (kết quả còn ảnh hưởng) | We **have finished** the login page. | Ta đã xong trang đăng nhập (giờ có thể test). |
| **have not ... yet** | We **haven't started** testing **yet**. | Ta chưa bắt đầu kiểm thử. |
| **already** | We've **already** fixed the bug. | Ta đã sửa lỗi rồi. |
| **so far** | We've completed 20 points **so far**. | Cho đến giờ ta xong 20 điểm. |
| **be + V-ing** (đang làm) | I'**m working on** the API now. | Tôi đang làm API. |

> Có mốc thời gian cụ thể (*yesterday, last week, on Monday*) → dùng **quá khứ đơn**. Không dùng *have finished yesterday*.

### d. It takes / spend / need: nói về thời gian làm việc

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **It takes** (+ người) + thời gian + **to** V | **It takes** me two days **to** fix it. | Tôi mất hai ngày để sửa. |
| **How long does it take to** V? | **How long does it take to** deploy? | Triển khai mất bao lâu? |
| **spend** + thời gian + V-ing | I **spent** a week **testing**. | Tôi đã dành một tuần để kiểm thử. |
| **need** + thời gian + **to** V | We **need** three days **to** finish. | Ta cần ba ngày để hoàn thành. |
| **take longer / less time than** | It **took longer than** we expected. | Mất lâu hơn dự kiến. |
| **in / within** + thời gian | We'll finish **in** two days. | Hai ngày nữa ta sẽ xong. |

> **take** chủ ngữ là *it* (việc), **spend** chủ ngữ là *người*. Sai: *I take two days to fix* → đúng: *It takes me two days to fix* hoặc *I spend two days fixing.*

### e. Lượng từ: enough / too much / too many / a few / a little

| Từ | Dùng với | Ví dụ | Nghĩa |
|---|---|---|---|
| **enough** | cả hai | We have **enough** time. | Ta đủ thời gian. |
| **too much** | không đếm được | There's **too much** work. | Quá nhiều việc. |
| **too many** | đếm được | We have **too many** tasks. | Ta có quá nhiều việc. |
| **a few / few** | đếm được | A **few** bugs remain. | Còn vài lỗi. |
| **a little / little** | không đếm được | We have **a little** time left. | Ta còn chút thời gian. |
| **not enough** | cả hai | We have **not enough** testers. | Không đủ người kiểm thử. |
| **adj + enough** | tính từ | It's **fast enough**. | Nó đủ nhanh. |
| **too** + adj | tính từ | The deadline is **too tight**. | Hạn chót quá gấp. |
| **enough ... to** V | | We have **enough** time **to** test. | Ta đủ thời gian để test. |

> **enough** đứng **trước danh từ**, nhưng **sau tính từ**: *enough time*, *good enough*. **a few / a little** nghĩa tích cực (có một ít); **few / little** nghĩa tiêu cực (hầu như không có).

### f. Lời tường thuật (Reported speech) khi truyền đạt ước lượng

| Lời nói trực tiếp | Lời tường thuật | Nghĩa |
|---|---|---|
| "It **takes** two days." | He said (that) it **took** two days. | Anh ấy nói mất hai ngày. |
| "We **are** behind schedule." | She said (that) they **were** behind schedule. | Cô ấy nói họ đang trễ tiến độ. |
| "I **will** finish by Friday." | He said he **would** finish by Friday. | Anh ấy nói sẽ xong trước thứ Sáu. |
| "We **have finished** it." | They said they **had finished** it. | Họ nói đã xong rồi. |
| "I **can** do it." | She said she **could** do it. | Cô ấy nói cô ấy làm được. |
| "Is it ready?" | He asked **if / whether** it **was** ready. | Anh ấy hỏi nó đã sẵn sàng chưa. |
| "Please add a buffer." | He **told me to** add a buffer. | Anh ấy bảo tôi thêm dự phòng. |

> Khi tường thuật, **lùi một thì**: hiện tại → quá khứ; *will* → *would*; *can* → *could*; hiện tại hoàn thành → quá khứ hoàn thành. Dùng **say** (không có tân ngữ), **tell** + người: *He **said** it's ready.* / *He **told me** it's ready.*

## 4. Hội thoại mẫu

**Họp lập kế hoạch sprint:**

> **Ms. Hoa (Scrum Master):** Let's start sprint planning. Our velocity is around 30 points per sprint.
>
> **Minh:** The login story is the highest priority. I'd give it five story points.
>
> **Anna:** That seems low. We need to connect to the new API, and the requirements are still a bit vague.
>
> **Minh:** Good point. Let's make it eight points and clarify the requirements first.
>
> **Ms. Hoa:** How many points can we commit to?
>
> **Anna:** I think 28 points is realistic. Tom is on leave for two days, so we don't have much capacity.
>
> **Ms. Hoa:** OK. Let's take 28 points and keep two small stories in the backlog.

**Hỏi và ước lượng một tính năng:**

> **Mr. Lee:** How long will the export-to-Excel feature take?
>
> **Tom:** I'd estimate about three days for development and one day for testing.
>
> **Mr. Lee:** Can you finish it by next Wednesday?
>
> **Tom:** It will probably be ready by Tuesday, but I'd like to add a buffer. Code review might take longer than we expect.
>
> **Mr. Lee:** Fair enough. So, four days plus one day for review?
>
> **Tom:** Exactly. That's a rough estimate, though. I'll re-estimate after I check the legacy code.

**Báo cáo trễ tiến độ và thương lượng phạm vi:**

> **Lan:** I'm afraid we're two days behind schedule.
>
> **Mr. Lee:** What happened?
>
> **Lan:** The database migration took longer than we expected. The team said it was more complicated than it looked.
>
> **Mr. Lee:** Are we likely to miss the deadline?
>
> **Lan:** If the scope stays the same, yes. But if we drop the report feature, we can still hit it.
>
> **Mr. Lee:** Let's deliver the core features first. We can add the report in the next sprint.
>
> **Lan:** That works. I'll update the board and let the client know today.

**Nhắn chat chốt kế hoạch (tin nhắn ngắn):**

> **Minh:** Hi Anna, quick question. How many points is the payment ticket?
>
> **Anna:** Around 8. I haven't started yet, but it depends on the API team.
>
> **Minh:** Got it. I'll ask them for an update. Please let me know if you get blocked.
>
> **Anna:** Will do. Thanks!

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. backlog → **danh sách việc tồn đọng cần làm**
2. velocity → **tốc độ làm việc trung bình của nhóm**
3. blocker → **vật cản đang chặn tiến độ**
4. buffer → **thời gian dự phòng**
5. scope creep → **phạm vi bị phình dần ngoài kế hoạch**
6. ballpark figure → **con số ước chừng**

**Bài 2.** Điền từ còn thiếu (about / at least / up to / probably / likely / expected):
1. It takes ___ three days. → **about**
2. We need ___ two testers. → **at least**
3. The task may take ___ a week. → **up to**
4. We will ___ finish on Friday. → **probably**
5. The release is ___ to slip. → **likely**
6. The fix is ___ to take one day. → **expected**

**Bài 3.** Chọn từ đúng:
1. It (takes / spends) ___ me two days to fix this bug. → **takes**
2. We have (too much / too many) ___ tasks this sprint. → **too many**
3. Do we have (enough time / time enough) ___ to test? → **enough time**
4. We (finished / have finished) ___ the page yesterday. → **finished**
5. The design is good (enough / enoughly) ___. → **enough**
6. We have (a few / a little) ___ bugs left. → **a few**

**Bài 4.** Viết lại thành lời tường thuật:
1. "It takes two days." (He said ...) → **He said (that) it took two days.**
2. "We are behind schedule." (She said ...) → **She said (that) they were behind schedule.**
3. "I will finish by Friday." (He said ...) → **He said (that) he would finish by Friday.**
4. "Is it ready?" (He asked ...) → **He asked if / whether it was ready.**

**Bài 5.** Sắp xếp thành câu hoàn chỉnh:
1. take / how / will / long / this task / ? → **How long will this task take?**
2. a buffer / should / we / add / of 20% → **We should add a buffer of 20%.**
3. than / it / longer / we / took / expected → **It took longer than we expected.**
4. the deadline / unlikely / we / hit / are / to → **We are unlikely to hit the deadline.**

**Bài 6.** Viết tự do: bạn là lập trình viên được hỏi làm tính năng "đặt lại mật khẩu". Hãy (1) đưa ước lượng thời gian, (2) nêu một rủi ro, (3) đề nghị thêm thời gian dự phòng.
→ **Mẫu:** I'd estimate about two days for development and one day for testing. There's a risk that the email service might be slow to set up. I suggest we add a buffer of one day, so we can hit the deadline.
