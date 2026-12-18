# Bài 208: Báo cáo lỗi phần mềm (Bug Reports)

## 1. Từ vựng

### Lỗi và môi trường

| Tiếng Anh | Nghĩa |
|---|---|
| **bug / defect** | lỗi phần mềm |
| **issue / ticket** | vấn đề / phiếu yêu cầu (trên hệ thống theo dõi) |
| **crash** | bị sập, treo đột ngột |
| **error message** | thông báo lỗi |
| **steps to reproduce** | các bước tái hiện lỗi |
| **expected result** | kết quả mong đợi |
| **actual result** | kết quả thực tế |
| **screenshot / log file** | ảnh chụp màn hình / tệp nhật ký |
| **environment** | môi trường (hệ điều hành, trình duyệt, phiên bản) |
| **severity / priority** | mức độ nghiêm trọng / mức độ ưu tiên |
| **workaround** | cách xử lý tạm thời |
| **regression** | lỗi cũ tái xuất hiện sau khi cập nhật |

### Quy trình xử lý

| Tiếng Anh | Nghĩa |
|---|---|
| **to report** | báo cáo |
| **to reproduce** | tái hiện (lỗi) |
| **to assign** | giao việc, phân công |
| **to investigate** | điều tra, tìm hiểu nguyên nhân |
| **to fix / to patch** | sửa / vá lỗi |
| **to deploy / to release** | triển khai / phát hành |
| **to verify** | kiểm tra xác nhận |
| **to reopen / to close** | mở lại / đóng phiếu |
| **to escalate** | chuyển lên cấp cao hơn |
| **root cause** | nguyên nhân gốc |
| **hotfix** | bản vá khẩn cấp |
| **QA (Quality Assurance)** | bộ phận kiểm thử chất lượng |

## 2. Mẫu câu

**Báo cáo lỗi**
- I'd like to report a bug in the login page. — Tôi muốn báo một lỗi ở trang đăng nhập.
- The app crashes every time I click "Save". — Ứng dụng sập mỗi lần tôi bấm "Save".
- I'm getting an error message that says "Access denied". — Tôi nhận được thông báo lỗi "Access denied".
- It only happens on Safari. — Lỗi chỉ xảy ra trên Safari.
- It worked fine until the latest update. — Nó vẫn chạy tốt cho đến bản cập nhật mới nhất.
- I've attached a screenshot and the log file. — Tôi đã đính kèm ảnh chụp màn hình và tệp log.
- The expected result is a confirmation email, but nothing is sent. — Kết quả mong đợi là email xác nhận, nhưng không có gì được gửi.
- This bug is blocking our release. — Lỗi này đang chặn việc phát hành của chúng ta.

**Tái hiện và điều tra**
- Can you tell me the steps to reproduce it? — Bạn cho tôi biết các bước tái hiện lỗi được không?
- I can't reproduce it on my machine. — Tôi không tái hiện được lỗi trên máy tôi.
- Which version and browser are you using? — Bạn đang dùng phiên bản và trình duyệt nào?
- Does it happen every time or only sometimes? — Lỗi xảy ra mọi lúc hay thỉnh thoảng thôi?
- Could you clear the cache and try again? — Bạn xóa bộ nhớ đệm rồi thử lại được không?
- Let me check the logs. — Để tôi kiểm tra log.
- I'll look into it right away. — Tôi sẽ xem xét ngay.
- It seems to be a problem with the database connection. — Có vẻ là vấn đề về kết nối cơ sở dữ liệu.
- We've found the root cause. — Chúng tôi đã tìm ra nguyên nhân gốc.

**Cập nhật tiến độ**
- The ticket has been assigned to Ben. — Phiếu đã được giao cho Ben.
- The bug is being fixed at the moment. — Lỗi đang được sửa vào lúc này.
- A patch will be released tomorrow morning. — Một bản vá sẽ được phát hành sáng mai.
- The fix has been deployed to the test server. — Bản sửa đã được triển khai lên máy chủ thử nghiệm.
- Could QA verify the fix, please? — Bộ phận QA kiểm tra bản sửa giúp được không?
- The issue was marked as high priority. — Vấn đề được đánh dấu ưu tiên cao.
- If the problem comes back, please reopen the ticket. — Nếu lỗi quay lại, hãy mở lại phiếu.
- In the meantime, you can use this workaround. — Trong lúc chờ, bạn có thể dùng cách xử lý tạm này.
- I'm closing this ticket as resolved. — Tôi đóng phiếu này vì đã giải quyết xong.

## 3. Ngữ pháp

### a. Câu bị động (Passive voice): be + V3/ed

Dùng khi **việc được làm** quan trọng hơn **người làm** — rất phổ biến khi báo cáo tiến độ.

| Thì | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Hiện tại đơn | **am/is/are + V3** | Bugs **are reported** by users. | Lỗi được người dùng báo cáo. |
| Quá khứ đơn | **was/were + V3** | The server **was restarted** at 9 a.m. | Máy chủ được khởi động lại lúc 9 giờ. |
| Hiện tại hoàn thành | **has/have been + V3** | The issue **has been fixed**. | Vấn đề đã được sửa. |
| Hiện tại tiếp diễn | **is/are being + V3** | The code **is being tested**. | Mã đang được kiểm thử. |
| Tương lai | **will be + V3** | The patch **will be released** soon. | Bản vá sẽ sớm được phát hành. |
| Khuyết thiếu | **can/must/should be + V3** | This bug **must be fixed** today. | Lỗi này phải được sửa hôm nay. |

> Thêm **by + người** chỉ khi cần: *The bug was found **by the QA team**.* Còn lại thường bỏ đi.
>
> Chú ý động từ bất quy tắc: *write → written, break → broken, run → run, send → sent, find → found*.

### b. Câu điều kiện loại 0 và loại 1: If / When / Unless / As soon as

| Loại | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Loại 0 (sự thật, quy trình) | **If/When** + hiện tại đơn, hiện tại đơn | **If** you click "Save", the app **crashes**. | Nếu bạn bấm "Save", ứng dụng sập. |
| Loại 1 (khả năng ở tương lai) | **If** + hiện tại đơn, **will** + V | **If** you send the log, we **will** find the cause. | Nếu bạn gửi log, chúng tôi sẽ tìm ra nguyên nhân. |
| **Unless** (= if ... not) | **Unless** + hiện tại đơn, **will** + V | **Unless** we fix it today, we **will** miss the deadline. | Trừ khi sửa hôm nay, chúng ta sẽ trễ hạn. |
| **As soon as** | **As soon as** + hiện tại đơn, **will** + V | **As soon as** the patch is ready, I **will** let you know. | Ngay khi bản vá xong, tôi sẽ báo bạn. |

> Sau **if / unless / when / as soon as** **không dùng will**: *If it **works**, ...* (không nói *If it will work*).
>
> **Unless** đã mang nghĩa phủ định, không dùng thêm *not*: *Unless you restart, it won't work.*

### c. Mệnh đề quan hệ: who / which / that

| Từ nối | Thay cho | Ví dụ | Nghĩa |
|---|---|---|---|
| **who** | người | The developer **who wrote this code** is on leave. | Lập trình viên viết mã này đang nghỉ phép. |
| **which / that** | vật, sự việc | This is the bug **that crashes the app**. | Đây là lỗi làm ứng dụng sập. |
| **which** (bổ sung ý, có dấu phẩy) | cả mệnh đề | The test failed, **which** delayed the release. | Bài kiểm thử thất bại, điều này làm trễ việc phát hành. |
| **where** | nơi chốn / hệ thống | This is the server **where** the error occurs. | Đây là máy chủ nơi lỗi xảy ra. |

> Có thể bỏ **that** khi nó là tân ngữ: *The error (that) I saw was strange.*

### d. Mô tả nguyên nhân và kết quả: because / so / due to / as a result

| Từ nối | Ví dụ | Nghĩa |
|---|---|---|
| **because** + mệnh đề | It crashed **because** the memory was full. | Nó sập vì bộ nhớ đầy. |
| **because of / due to** + danh từ | It crashed **due to** a memory leak. | Nó sập do rò rỉ bộ nhớ. |
| **so** + mệnh đề | The file was missing, **so** the app failed. | Thiếu tệp nên ứng dụng lỗi. |
| **As a result,** | **As a result,** users couldn't log in. | Kết quả là người dùng không đăng nhập được. |

## 4. Hội thoại mẫu

> **Mai (Support):** Hi Ben, I'd like to report a bug. The app crashes every time a user clicks "Export".
>
> **Ben (Developer):** Thanks, Mai. Can you tell me the steps to reproduce it?
>
> **Mai:** Sure. Open the report page, choose "Last month", and click "Export". If the file is larger than 10 MB, the app crashes.
>
> **Ben:** Does it happen every time?
>
> **Mai:** Only with large files. It worked fine until the latest update. I've attached a screenshot and the log file.
>
> **Ben:** Got it. Which browser are you using?
>
> **Mai:** Chrome, version 120. Our customers who use Firefox have the same problem.
>
> **Ben:** Okay, I'll look into it right away. Unless it's a server issue, I should find the cause quickly.
>
> **Mai:** Thank you. This bug is blocking our monthly reports, so it was marked as high priority.
>
> **Ben:** I see. Let me check the logs... I've found the root cause. It crashed due to a memory leak in the export function.
>
> **Mai:** How long will it take to fix?
>
> **Ben:** A hotfix is being prepared now. As soon as it's tested, it will be deployed. Could QA verify it this afternoon?
>
> **Mai:** Of course. In the meantime, I'll tell customers to export smaller files as a workaround.
>
> **Ben:** Perfect. If the problem comes back, please reopen the ticket.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. workaround → **cách xử lý tạm thời**
2. root cause → **nguyên nhân gốc**
3. steps to reproduce → **các bước tái hiện lỗi**
4. to escalate → **chuyển lên cấp cao hơn**
5. hotfix → **bản vá khẩn cấp**

**Bài 2.** Chuyển sang câu bị động:
1. The team fixed the bug. → **The bug was fixed (by the team).**
2. They have deployed the patch. → **The patch has been deployed.**
3. QA is testing the new version. → **The new version is being tested (by QA).**
4. We will release the update tomorrow. → **The update will be released tomorrow.**

**Bài 3.** Chia động từ trong ngoặc (câu điều kiện):
1. If you (click) ___ this button, the page freezes. → **click**
2. If you send the log, we (find) ___ the cause. → **will find**
3. Unless we (fix) ___ it today, we will miss the deadline. → **fix**
4. As soon as the patch is ready, I (tell) ___ you. → **will tell**

**Bài 4.** Điền who / which / that / where:
1. The engineer ___ fixed the bug is Ben. → **who / that**
2. This is the test server ___ the error appears. → **where**
3. The update failed, ___ upset many users. → **which**
4. The error ___ I saw yesterday is gone. → **that / which (hoặc bỏ trống)**

**Bài 5.** Điền because / because of / due to / so / as a result:
1. The app crashed ___ a memory leak. → **because of / due to**
2. The file was missing, ___ the program failed. → **so**
3. The server was down. ___, nobody could log in. → **As a result**
4. It failed ___ the database was full. → **because**

**Bài 6.** Viết 4–5 câu báo cáo một lỗi phần mềm (lỗi gì, khi nào xảy ra, bạn dùng trình duyệt nào, kết quả mong đợi), dùng ít nhất 2 cấu trúc ở mục 3a–3d.

→ **Mẫu:** I'd like to report a bug on the payment page. If I click "Pay", the page freezes. It only happens on Chrome, which I updated yesterday. The expected result is a confirmation message, but an error was shown. I've attached a screenshot.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: viết email công việc, quản lý dự án, an ninh mạng, phỏng vấn lập trình viên, đàm phán hợp đồng, báo cáo doanh thu, code review, họp Agile/Scrum...)
