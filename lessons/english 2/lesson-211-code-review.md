# Bài 211: Review code và Pull Request (Code Review and Pull Requests)

## 1. Từ vựng

### Quy trình Git và Pull Request

| Tiếng Anh | Nghĩa |
|---|---|
| **repository (repo)** | kho mã nguồn |
| **branch** | nhánh mã |
| **commit** | lần lưu thay đổi vào Git |
| **pull request (PR)** | yêu cầu hợp nhất code vào nhánh chính |
| **to merge** | hợp nhất |
| **merge conflict** | xung đột khi hợp nhất |
| **to push / to pull** | đẩy code lên / kéo code về |
| **to rebase** | đặt lại nền nhánh theo nhánh khác |
| **reviewer** | người review code |
| **author** | tác giả của thay đổi |
| **to approve** | chấp thuận |
| **to request changes** | yêu cầu chỉnh sửa |
| **to revert** | hoàn tác, quay về bản cũ |
| **hotfix** | bản vá khẩn cấp |

### Chất lượng code

| Tiếng Anh | Nghĩa |
|---|---|
| **readable / maintainable** | dễ đọc / dễ bảo trì |
| **clean code** | code sạch, gọn |
| **naming convention** | quy ước đặt tên |
| **to refactor** | tái cấu trúc code (không đổi chức năng) |
| **duplicate code** | code trùng lặp |
| **unit test** | kiểm thử đơn vị |
| **test coverage** | độ phủ kiểm thử |
| **edge case** | trường hợp biên, ít gặp |
| **performance** | hiệu năng |
| **security vulnerability** | lỗ hổng bảo mật |
| **technical debt** | "nợ kỹ thuật" (giải pháp tạm làm sau phải trả giá) |
| **nitpick (nit)** | góp ý nhỏ, chi li |
| **LGTM** | "Looks good to me" – tôi thấy ổn |

## 2. Mẫu câu

**Gửi PR và nhờ review**
- I've opened a pull request for the login fix. — Tôi đã mở PR cho bản sửa lỗi đăng nhập.
- Could you review my PR when you have time? — Bạn review PR của tôi khi rảnh được không?
- It's a small change, so it should be quick. — Thay đổi nhỏ nên sẽ nhanh thôi.
- I've linked the PR to the ticket. — Tôi đã gắn PR với phiếu công việc.
- Please take a look at the changes in `auth.js`. — Nhờ bạn xem các thay đổi trong `auth.js`.
- I'd like your feedback on the approach. — Tôi muốn nghe góp ý của bạn về cách tiếp cận.
- I've added tests for the new function. — Tôi đã thêm kiểm thử cho hàm mới.

**Góp ý lịch sự**
- Could you add a comment here? — Bạn thêm chú thích ở đây được không?
- Why don't we extract this into a function? — Sao ta không tách đoạn này thành một hàm?
- I'd suggest using a clearer variable name. — Tôi gợi ý dùng tên biến rõ hơn.
- It might be better to handle the error here. — Có lẽ nên xử lý lỗi ở đây thì tốt hơn.
- What happens if the list is empty? — Điều gì xảy ra nếu danh sách rỗng?
- I'm not sure this covers all the edge cases. — Tôi không chắc cách này bao phủ hết các trường hợp biên.
- This is a nit, but the indentation is off. — Chỉ là góp ý nhỏ thôi, nhưng thụt lề bị lệch.
- Nice work! This is much cleaner now. — Làm tốt lắm! Giờ gọn hơn nhiều.

**Phản hồi góp ý**
- Good catch! I'll fix it now. — Bạn phát hiện tốt! Tôi sửa ngay.
- Thanks for the feedback. I've updated the PR. — Cảm ơn góp ý. Tôi đã cập nhật PR.
- I see your point, but there's a reason for this. — Tôi hiểu ý bạn, nhưng việc này có lý do.
- Could you explain what you mean by "too complex"? — Bạn giải thích "quá phức tạp" nghĩa là sao?
- Let's discuss it on a call. — Ta trao đổi qua cuộc gọi nhé.
- I'll create a follow-up ticket for that. — Tôi sẽ tạo phiếu theo dõi cho việc đó.

**Duyệt, hợp nhất, sự cố**
- LGTM! Approved. — Tôi thấy ổn! Đã duyệt.
- I'm requesting changes because the tests are failing. — Tôi yêu cầu chỉnh sửa vì kiểm thử bị lỗi.
- There's a merge conflict in `config.yml`. — Có xung đột hợp nhất ở `config.yml`.
- Please rebase your branch before merging. — Hãy rebase nhánh trước khi hợp nhất.
- The PR has been merged into main. — PR đã được hợp nhất vào nhánh main.
- We had to revert the commit because it broke the build. — Chúng tôi phải hoàn tác commit vì nó làm hỏng bản build.
- Don't forget to delete the branch after merging. — Đừng quên xóa nhánh sau khi hợp nhất.

## 3. Ngữ pháp

### a. Đưa ra gợi ý và nhờ vả lịch sự

| Cấu trúc | Nghĩa | Ví dụ |
|---|---|---|
| **Could you + V?** | bạn có thể... không? (nhờ) | **Could you** check this line? |
| **Would you mind + V-ing?** | phiền bạn... được không? | **Would you mind** reviewing this today? |
| **Why don't we + V?** | sao ta không...? | **Why don't we** add a test? |
| **How about + V-ing?** | còn việc... thì sao? | **How about** splitting the PR? |
| **I suggest + V-ing / that we + V** | tôi gợi ý | I **suggest** using a constant. |
| **It might be better to + V** | có lẽ nên... thì hơn | It **might be better to** rename it. |
| **Let's + V** | chúng ta hãy | **Let's** merge it tomorrow. |

> Góp ý trong công việc nên nói mềm: dùng **could, might, maybe, I'd suggest** thay vì ra lệnh ("Change this!").

### b. Câu điều kiện loại 1 (khả năng có thật)

Cấu trúc: **If + hiện tại đơn, will + V**

| Ví dụ | Nghĩa |
|---|---|
| If the tests **pass**, I **will merge** the PR. | Nếu kiểm thử đạt, tôi sẽ hợp nhất PR. |
| If you **don't fix** this, the app **will crash**. | Nếu bạn không sửa, ứng dụng sẽ bị sập. |
| If there **is** a conflict, **please tell** me. | Nếu có xung đột, hãy báo tôi. |
| **Unless** the tests pass, we **can't** release. | Trừ khi kiểm thử đạt, ta không thể phát hành. |

> **unless** = **if ... not**. Sau **if / unless** dùng hiện tại đơn, **không** dùng will.

### c. Câu bị động (Passive voice) trong quy trình

Cấu trúc: **be + quá khứ phân từ (V3)** — dùng khi quan tâm *việc được làm*, không quan tâm *ai làm*.

| Thì | Ví dụ | Nghĩa |
|---|---|---|
| Hiện tại đơn | Every PR **is reviewed** by two people. | Mỗi PR được hai người review. |
| Quá khứ đơn | The bug **was fixed** yesterday. | Lỗi đã được sửa hôm qua. |
| Hiện tại hoàn thành | The PR **has been merged**. | PR đã được hợp nhất. |
| Tương lai | The update **will be released** on Friday. | Bản cập nhật sẽ được phát hành thứ Sáu. |
| Động từ khuyết thiếu | The code **should be tested**. | Code nên được kiểm thử. |

> Có thể thêm người thực hiện bằng **by**: The PR was approved **by Lan**.

### d. Sửa lỗi bằng "so / because / although / however"

| Từ nối | Nghĩa | Ví dụ |
|---|---|---|
| **because** | bởi vì | I rejected it **because** it had no tests. |
| **so** | nên | It had no tests, **so** I rejected it. |
| **although** | mặc dù | **Although** it works, it's hard to read. |
| **however** | tuy nhiên | It works. **However**, it's slow. |
| **but** | nhưng | Good idea, **but** it's too risky. |

## 4. Hội thoại mẫu

> **Nam (Developer):** Hi Lan, I've opened a pull request for the login fix. Could you review it when you have time?
>
> **Lan (Senior Developer):** Sure. Is it a big change?
>
> **Nam:** No, it's quite small. I've also added unit tests for the new function.
>
> **Lan:** Great. Okay, I've had a look. The logic looks good, but I have a few comments.
>
> **Nam:** Of course. What do you think?
>
> **Lan:** First, I'd suggest using a clearer variable name here. "x" doesn't tell us anything.
>
> **Nam:** Good catch! I'll rename it to "userToken".
>
> **Lan:** Also, what happens if the password is empty? I'm not sure this covers all the edge cases.
>
> **Nam:** You're right. I'll add a check and one more test.
>
> **Lan:** Thanks. Oh, and there's a merge conflict in the config file. Please rebase your branch.
>
> **Nam:** Okay. If the tests pass, can I merge it today?
>
> **Lan:** Yes. Once everything is fixed, I'll approve it. Nice work, by the way!

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. merge conflict → **xung đột khi hợp nhất**
2. to revert → **hoàn tác, quay về bản cũ**
3. edge case → **trường hợp biên, ít gặp**
4. to refactor → **tái cấu trúc code**
5. LGTM → **tôi thấy ổn (Looks good to me)**

**Bài 2.** Chia động từ đúng trong câu điều kiện loại 1:
1. If the build (fail) ___, we (not release) ___ today. → **fails / won't release**
2. If you (push) ___ the code now, I (review) ___ it after lunch. → **push / will review**
3. We (be) ___ late unless we (start) ___ now. → **will be / start**
4. If there (be) ___ any bugs, please (tell) ___ me. → **are / tell**

**Bài 3.** Viết lại thành câu bị động:
1. Two people review every PR. → **Every PR is reviewed by two people.**
2. Lan fixed the bug yesterday. → **The bug was fixed by Lan yesterday.**
3. They have merged the branch. → **The branch has been merged.**
4. We will release the update on Friday. → **The update will be released on Friday.**

**Bài 4.** Chọn từ nối đúng (because / so / although / however):
1. I rejected the PR ___ it had no tests. → **because**
2. The code works, ___ it is hard to read. → **however (hoặc: but)**
3. ___ the idea is good, it's too risky. → **Although**
4. The build failed, ___ we reverted the commit. → **so**

**Bài 5.** Viết lại câu ra lệnh thành lời góp ý lịch sự:
1. Change this variable name. → **Could you change this variable name? / I'd suggest using a clearer variable name.**
2. Add a test. → **Why don't we add a test? / Would you mind adding a test?**
3. Fix the indentation. → **It might be better to fix the indentation.**

**Bài 6.** Viết bình luận review (4–5 câu) cho một PR: khen một điểm tốt, góp ý hai điểm cần sửa, và nêu điều kiện để bạn duyệt.

→ **Mẫu:** Nice work! The new function is much cleaner than before. I'd suggest adding a comment to explain the logic here. Also, what happens if the list is empty? I'm not sure this covers all the edge cases. If you add a test for that, I'll approve the PR.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: an ninh mạng, phỏng vấn lập trình viên, đàm phán hợp đồng, báo cáo doanh thu, thuyết trình kỹ thuật, quản lý dự án, hỗ trợ khách hàng qua chat, xử lý sự cố hệ thống...)
