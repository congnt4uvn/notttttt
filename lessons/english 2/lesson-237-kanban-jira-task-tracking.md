# Bài 237: Quản lý công việc bằng Kanban và Jira (Task Tracking with Kanban and Jira)

## 1. Từ vựng

### Bảng công việc và thẻ việc

| Tiếng Anh | Nghĩa |
|---|---|
| **board** | bảng công việc |
| **ticket / card** | thẻ việc, phiếu công việc |
| **backlog** | danh sách việc tồn đọng, chờ làm |
| **sprint** | chu kỳ làm việc ngắn (thường 1–2 tuần) |
| **epic** | nhóm công việc lớn |
| **user story** | yêu cầu viết từ góc nhìn người dùng |
| **sub-task** | việc con |
| **assignee** | người được giao việc |
| **reporter** | người tạo phiếu |
| **label / tag** | nhãn |
| **priority** | mức ưu tiên |
| **story points** | điểm ước lượng độ lớn của việc |

### Trạng thái và quy trình

| Tiếng Anh | Nghĩa |
|---|---|
| **To Do** | cần làm |
| **In Progress** | đang thực hiện |
| **In Review** | đang được xem xét |
| **Blocked** | bị chặn |
| **Done** | hoàn thành |
| **WIP limit** | giới hạn số việc đang làm cùng lúc |
| **swimlane** | làn (hàng ngang trên bảng) |
| **workflow** | quy trình làm việc |
| **definition of done** | tiêu chí để coi là hoàn thành |
| **acceptance criteria** | tiêu chí nghiệm thu |
| **velocity** | tốc độ làm việc của nhóm (điểm mỗi sprint) |
| **burndown chart** | biểu đồ tiến độ còn lại |

### Động từ thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **to create a ticket** | tạo phiếu |
| **to assign** | giao việc |
| **to pick up** | nhận việc, bắt đầu làm |
| **to move … to …** | chuyển (thẻ) sang (cột) |
| **to close** | đóng (phiếu) |
| **to reopen** | mở lại |
| **to estimate** | ước lượng |
| **to split** | tách nhỏ |
| **to groom / refine** | rà soát, làm rõ backlog |
| **to hand over** | bàn giao |
| **to unblock** | gỡ vướng |
| **to link** | liên kết (phiếu) |

## 2. Mẫu câu

**Tạo và mô tả phiếu**
- I'll create a ticket for this bug. — Tôi sẽ tạo phiếu cho lỗi này.
- Could you add more details to the description? — Bạn thêm chi tiết vào phần mô tả được không?
- Please add the acceptance criteria to the ticket. — Vui lòng thêm tiêu chí nghiệm thu vào phiếu.
- This ticket is too big. Let's split it into smaller sub-tasks. — Phiếu này quá lớn. Hãy tách thành các việc con nhỏ hơn.
- I've linked this ticket to the epic. — Tôi đã liên kết phiếu này với epic.
- Is there a duplicate of this ticket? — Có phiếu nào trùng với phiếu này không?
- Let's set the priority to high. — Hãy đặt mức ưu tiên là cao.
- Don't forget to add a label so that we can filter it later. — Đừng quên gắn nhãn để sau này lọc được.

**Giao việc và nhận việc**
- Who is this ticket assigned to? — Phiếu này giao cho ai?
- It hasn't been assigned yet. — Nó vẫn chưa được giao.
- I'll pick this one up. — Tôi sẽ nhận việc này.
- Can I assign this to you? — Tôi giao việc này cho bạn được không?
- I'm already working on two tickets. — Tôi đang làm hai phiếu rồi.
- Could you take over this task while I'm on leave? — Bạn có thể làm tiếp việc này khi tôi nghỉ phép không?
- I'll hand it over to Nam tomorrow. — Ngày mai tôi sẽ bàn giao nó cho Nam.
- We've reached the WIP limit, so let's finish something first. — Chúng ta đã chạm giới hạn WIP, nên hãy hoàn thành việc nào đó trước.

**Cập nhật tiến độ**
- I've just moved the ticket to In Review. — Tôi vừa chuyển phiếu sang In Review.
- It's still in progress. — Nó vẫn đang thực hiện.
- I haven't started it yet. — Tôi chưa bắt đầu việc đó.
- It's almost done. I only need to write the tests. — Gần xong rồi. Tôi chỉ cần viết kiểm thử.
- It's supposed to be finished by Friday. — Nó dự kiến xong trước thứ Sáu.
- I'm about to close this ticket. — Tôi sắp đóng phiếu này.
- The task is 80% complete. — Công việc đã hoàn thành 80%.
- I've updated the status, so please check the board. — Tôi đã cập nhật trạng thái, nên hãy xem bảng nhé.

**Báo vướng mắc**
- This ticket is blocked by the API change. — Phiếu này bị chặn bởi thay đổi API.
- I'm stuck because I don't have access to the server. — Tôi bị kẹt vì không có quyền truy cập máy chủ.
- I need an answer from the client before I can continue. — Tôi cần khách hàng trả lời trước khi tiếp tục.
- Who can help me unblock this? — Ai có thể giúp tôi gỡ vướng việc này?
- The ticket got blocked after the requirements changed. — Phiếu bị chặn sau khi yêu cầu thay đổi.
- It's taking longer than expected. — Nó mất nhiều thời gian hơn dự kiến.
- I've flagged it as blocked on the board. — Tôi đã đánh dấu nó là bị chặn trên bảng.
- Let's discuss it after the stand-up. — Hãy bàn việc này sau buổi họp đứng.

**Họp sprint và rà soát**
- Let's plan the next sprint. — Hãy lên kế hoạch cho sprint tiếp theo.
- How many story points is this task? — Việc này bao nhiêu điểm?
- That's too large for one sprint. — Việc đó quá lớn cho một sprint.
- Our velocity is about 30 points per sprint. — Tốc độ của nhóm khoảng 30 điểm mỗi sprint.
- Three tickets didn't get finished, so they were moved to the next sprint. — Ba phiếu chưa xong nên được chuyển sang sprint sau.
- Let's reopen it because the bug is still there. — Hãy mở lại vì lỗi vẫn còn.
- What went well, and what could be improved? — Điều gì tốt và điều gì cần cải thiện?
- Let's refine the backlog before the next planning meeting. — Hãy làm rõ backlog trước buổi lập kế hoạch tới.

## 3. Ngữ pháp

### a. Be supposed to / be due to / be about to / be going to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **be supposed to + V** | The fix **is supposed to** be ready today. | Bản sửa lẽ ra / dự kiến xong hôm nay. |
| **be due + date** / **be due to + V** | The report **is due** on Friday. | Báo cáo đến hạn vào thứ Sáu. |
| **be about to + V** | I'**m about to** close the ticket. | Tôi sắp đóng phiếu. |
| **be meant to + V** | This board **is meant to** show our progress. | Bảng này nhằm cho thấy tiến độ. |
| **be expected to + V** | Developers **are expected to** update tickets daily. | Lập trình viên được kỳ vọng cập nhật phiếu mỗi ngày. |

> **be supposed to** có thể chỉ kế hoạch dự kiến hoặc điều đáng lẽ phải xảy ra: He **was supposed to** finish yesterday (đáng lẽ đã xong hôm qua, nhưng chưa).

### b. Already / yet / still / just (với hiện tại hoàn thành)

| Từ | Ví dụ | Nghĩa |
|---|---|---|
| **already** (trong câu khẳng định) | I'**ve already** assigned it. | Tôi đã giao rồi. |
| **yet** (cuối câu phủ định / nghi vấn) | Have you finished it **yet**? / Not **yet**. | Bạn xong chưa? / Chưa. |
| **still** (trước động từ chính, nhấn mạnh chưa xong) | The ticket **is still** open. | Phiếu vẫn còn mở. |
| **just** | I'**ve just** updated the board. | Tôi vừa cập nhật bảng. |
| **haven't … yet / still haven't** | I **still haven't** received a reply. | Tôi vẫn chưa nhận được phản hồi. |

> **still haven't** = vẫn chưa (thể hiện sốt ruột hơn **haven't … yet**).

### c. Get + V3 (diễn tả sự thay đổi trạng thái)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **get blocked** | The ticket **got blocked** yesterday. | Phiếu bị chặn hôm qua. |
| **get assigned** | I **got assigned** to the login task. | Tôi được giao việc đăng nhập. |
| **get delayed** | Our release **got delayed**. | Bản phát hành bị trễ. |
| **get done / get finished** | Let's **get** this **done** today. | Hãy làm xong việc này hôm nay. |
| **get + O + V3** | I need to **get** this ticket **reviewed**. | Tôi cần nhờ người xem xét phiếu này. |

> **get + V3** nói về sự việc xảy ra (thân mật, linh hoạt); **be + V3** trang trọng hơn trong báo cáo.

### d. Too / enough / so … that / such … that

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **too + adj + (for sb) + to V** | It's **too big to** finish in one sprint. | Nó quá lớn để xong trong một sprint. |
| **adj + enough + to V** | The description is **clear enough to** start. | Mô tả đủ rõ để bắt đầu. |
| **enough + N** | We don't have **enough time**. | Chúng ta không đủ thời gian. |
| **so + adj + that** | The task was **so complex that** we split it. | Việc phức tạp đến mức chúng tôi phải tách ra. |
| **such + a/an + adj + N + that** | It was **such a big task that** it took a week. | Đó là việc lớn đến mức mất một tuần. |

### e. Phrasal verbs trong quản lý công việc

| Cụm động từ | Ví dụ | Nghĩa |
|---|---|---|
| **pick up** | I'll **pick up** this ticket. | Tôi sẽ nhận phiếu này. |
| **take over** | Can you **take over** my tasks? | Bạn đảm nhận việc của tôi được không? |
| **move on to** | Let's **move on to** the next task. | Hãy chuyển sang việc tiếp theo. |
| **follow up on** | I'll **follow up on** the client's reply. | Tôi sẽ theo dõi phản hồi của khách. |
| **sign off on** | The manager **signed off on** the plan. | Quản lý đã chốt (phê duyệt) kế hoạch. |
| **carry over** | Two tickets were **carried over** to the next sprint. | Hai phiếu được chuyển sang sprint sau. |
| **run into** | We **ran into** a problem. | Chúng tôi gặp phải một vấn đề. |
| **come up** | A new issue **came up**. | Một vấn đề mới phát sinh. |

### f. Cấu trúc đưa ra đề xuất: Why don't we / How about / Shall we

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **Why don't we + V?** | **Why don't we** split the epic? | Sao ta không tách epic nhỉ? |
| **How about + V-ing?** | **How about** limiting WIP to three? | Giới hạn WIP còn ba thì sao? |
| **Shall we + V?** | **Shall we** start the planning? | Ta bắt đầu lập kế hoạch nhé? |
| **Let's + V** | **Let's** review the backlog. | Hãy rà soát backlog. |
| **I suggest + V-ing / that + S + V** | I suggest **moving** it to next sprint. | Tôi đề nghị chuyển nó sang sprint sau. |

## 4. Hội thoại mẫu

**Họp đứng hằng ngày bên bảng Kanban:**

> **Hoa (Scrum Master):** Good morning, everyone. Let's go through the board. Nam, what's the status of the login ticket?
>
> **Nam:** It's still in progress. I'm supposed to finish it today, but it got blocked after the API changed.
>
> **Hoa:** Who can help unblock it?
>
> **Linh:** I'll check with the backend team after the stand-up.
>
> **Hoa:** Great. Linh, have you finished the search feature yet?
>
> **Linh:** Not yet. I've just moved it to In Review, so I need someone to review it.
>
> **Nam:** I'll pick it up this afternoon.

**Lập kế hoạch sprint:**

> **Mr. Long (Product Owner):** This story is high priority. How many points is it?
>
> **Tuan:** I'd say eight, but it's too big to finish in one sprint.
>
> **Hoa:** Why don't we split it into two sub-tasks?
>
> **Tuan:** Good idea. The first one is clear enough to start tomorrow.
>
> **Mr. Long:** Please add the acceptance criteria to the ticket.
>
> **Tuan:** Sure. I'll update the description today.
>
> **Hoa:** Our velocity is about 30 points, so let's not add more than that.

**Bàn giao công việc trước kỳ nghỉ phép:**

> **Mai:** Hi Duc, I'm going on leave tomorrow. Could you take over two of my tickets?
>
> **Duc:** Sure. Which ones?
>
> **Mai:** The report export and the password reset bug. I've already linked them to the epic.
>
> **Duc:** Are they assigned to me yet?
>
> **Mai:** Not yet. I'm about to do it now. The export is almost done. You only need to write the tests.
>
> **Duc:** Got it. I'll follow up on the client's reply, too.
>
> **Mai:** Thank you so much. I'll hand over all the details in the ticket comments.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối cụm tiếng Anh với nghĩa tiếng Việt:
1. backlog → **danh sách việc tồn đọng**
2. assignee → **người được giao việc**
3. acceptance criteria → **tiêu chí nghiệm thu**
4. WIP limit → **giới hạn số việc đang làm cùng lúc**
5. to hand over → **bàn giao**
6. burndown chart → **biểu đồ tiến độ còn lại**

**Bài 2.** Điền **supposed to / due / about to / expected to**:
1. The report is ___ on Friday. → **due**
2. I'm ___ close this ticket. → **about to**
3. The fix was ___ be ready yesterday, but it isn't. → **supposed to**
4. Developers are ___ update their tickets daily. → **expected to**

**Bài 3.** Điền **already / yet / still / just**:
1. I've ___ assigned the ticket to Nam. (đã làm rồi) → **already**
2. Have you finished the task ___? → **yet**
3. The bug is ___ open. (vẫn chưa đóng) → **still**
4. I've ___ moved the card to Done. (vừa mới) → **just**

**Bài 4.** Điền **too / enough / so / such**:
1. The task is ___ big to finish today. → **too**
2. The description is clear ___ to start. → **enough**
3. The ticket was ___ complex that we split it. → **so**
4. It was ___ a large epic that it took two sprints. → **such**

**Bài 5.** Viết lại câu với **get + V3**:
1. The release was delayed. → **The release got delayed.**
2. Someone assigned me to the login task. → **I got assigned to the login task.**
3. I need someone to review this ticket. → **I need to get this ticket reviewed.**
4. The ticket was blocked yesterday. → **The ticket got blocked yesterday.**

**Bài 6.** Điền phrasal verb (**pick up / take over / carry over / run into**):
1. I'll ___ this ticket now. → **pick up**
2. Can you ___ my tasks while I'm away? → **take over**
3. Two tickets were ___ to the next sprint. → **carried over**
4. We ___ a problem with the database. → **ran into**

**Bài 7.** Sắp xếp thành câu đúng:
1. we / why / split / epic / the / don't → **Why don't we split the epic?**
2. still / haven't / I / a reply / received → **I still haven't received a reply.**
3. too / sprint / big / it's / for / one → **It's too big for one sprint.**
4. is / supposed / by / finished / Friday / to be / it → **It is supposed to be finished by Friday.**

**Bài 8.** Viết tự do:
1. Viết 3 câu cập nhật trạng thái cho một phiếu việc (dùng **just / still / yet**).

→ **Mẫu:** I've just moved the ticket to In Review. The tests are still running. I haven't received any feedback yet.

2. Viết 3 câu báo một phiếu bị chặn và nhờ giúp đỡ.

→ **Mẫu:** The ticket got blocked because I don't have access to the server. I can't continue until I get access. Could someone help me unblock it?

3. Viết 3–4 câu bàn giao công việc cho đồng nghiệp trước khi nghỉ phép.

→ **Mẫu:** Hi Duc, I'm going on leave tomorrow. Could you take over the report ticket? It's almost done. You only need to write the tests. I'll add all the details in the comments.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: thuyết trình demo sản phẩm, đi công tác và hội nghị, viết CV và thư xin việc, xử lý xung đột trong nhóm, đào tạo người dùng, quản lý hợp đồng với nhà cung cấp, bảo mật dữ liệu và quyền riêng tư, làm việc với nhà cung cấp dịch vụ...)
