# Bài 273: Nợ kỹ thuật và tái cấu trúc mã nguồn (Technical Debt and Refactoring)

> Ở **Bài 272** bạn đã học thu thập phản hồi khách hàng và trao đổi lộ trình sản phẩm. Bài này giúp bạn nói và viết về **nợ kỹ thuật (technical debt)**, **tái cấu trúc mã nguồn (refactoring)**, thuyết phục quản lý dành thời gian dọn dẹp code, và làm việc với **hệ thống cũ (legacy system)** bằng tiếng Anh.

## 1. Từ vựng

### Nợ kỹ thuật và code kém chất lượng (technical debt and code quality)

| Tiếng Anh | Nghĩa |
|---|---|
| **technical debt** | nợ kỹ thuật (hậu quả của việc làm nhanh, làm tạm) |
| **legacy code / legacy system** | code / hệ thống cũ |
| **quick fix / hack** | cách sửa nhanh, tạm bợ |
| **spaghetti code** | code rối như mớ bòng bong |
| **code smell** | dấu hiệu code có vấn đề |
| **duplicated code** | code bị lặp |
| **hard-coded** | viết cứng trong code |
| **dead code** | code không còn được dùng |
| **maintainability** | khả năng bảo trì |
| **readability** | độ dễ đọc |
| **bottleneck** | điểm nghẽn |
| **single point of failure** | điểm lỗi duy nhất (hỏng là cả hệ thống hỏng) |
| **dependency** | thư viện / phần phụ thuộc |
| **outdated / deprecated** | lỗi thời / sắp bị loại bỏ |
| **fragile / brittle** | dễ vỡ (sửa chỗ này hỏng chỗ kia) |

### Tái cấu trúc và cải thiện (refactoring and improving)

| Tiếng Anh | Nghĩa |
|---|---|
| **refactoring** | tái cấu trúc code (không đổi chức năng) |
| **rewrite** | viết lại |
| **clean-up** | dọn dẹp |
| **code cleanup** | dọn dẹp code |
| **modularize** | chia thành các mô-đun |
| **simplify** | đơn giản hóa |
| **rename** | đổi tên |
| **extract (a function)** | tách ra (một hàm) |
| **unit test coverage** | độ bao phủ của unit test |
| **regression** | lỗi hồi quy (tính năng cũ bị hỏng do thay đổi mới) |
| **backward compatible** | tương thích ngược |
| **incremental** | từng bước nhỏ |
| **big-bang rewrite** | viết lại toàn bộ một lần |
| **migration** | di chuyển / chuyển đổi hệ thống |
| **coding standard** | chuẩn viết code |

### Quản lý và thuyết phục (managing and persuading)

| Tiếng Anh | Nghĩa |
|---|---|
| **cost of delay** | chi phí của việc trì hoãn |
| **return on investment (ROI)** | lợi tức đầu tư |
| **business case** | luận điểm kinh doanh (lý do đáng đầu tư) |
| **velocity** | tốc độ làm việc của nhóm |
| **time-consuming** | tốn thời gian |
| **risky** | rủi ro |
| **worth it** | đáng giá |
| **buy-in** | sự đồng thuận, ủng hộ |
| **tech debt budget** | quỹ thời gian dành cho nợ kỹ thuật |
| **boy scout rule** | quy tắc "để lại code sạch hơn lúc bạn tìm thấy" |
| **to pay off (debt)** | trả (nợ) |
| **to pile up** | chồng chất |
| **to slow down** | làm chậm lại |
| **to get out of hand** | vượt tầm kiểm soát |
| **to keep the lights on** | giữ cho hệ thống chạy ổn định |

## 2. Mẫu câu

**Mô tả code và hệ thống cũ**
- This module was written ten years ago, and nobody understands it anymore. — Mô-đun này được viết cách đây mười năm và không ai còn hiểu nó nữa.
- The code is hard to read and even harder to change. — Code khó đọc và còn khó sửa hơn.
- There are three copies of the same function in different files. — Có ba bản sao của cùng một hàm ở các file khác nhau.
- The database password is hard-coded in the source file. — Mật khẩu cơ sở dữ liệu bị viết cứng trong file nguồn.
- Every time we fix one bug, two new ones appear. — Mỗi lần sửa một lỗi thì lại xuất hiện hai lỗi mới.
- This library is deprecated, and it no longer receives security updates. — Thư viện này đã bị loại bỏ dần và không còn nhận bản vá bảo mật.
- Our legacy system runs on a server that is out of support. — Hệ thống cũ của chúng tôi chạy trên máy chủ đã hết hỗ trợ.
- The whole billing process depends on one script that only John understands. — Toàn bộ quy trình thanh toán phụ thuộc vào một script mà chỉ John hiểu.

**Nói về tác động của nợ kỹ thuật**
- Technical debt is slowing down our team. — Nợ kỹ thuật đang làm chậm nhóm chúng ta.
- New features take twice as long as they used to. — Các tính năng mới tốn thời gian gấp đôi so với trước.
- We spend about 30% of our time fixing old problems. — Chúng ta dành khoảng 30% thời gian để sửa các vấn đề cũ.
- If we ignore this, it will only get worse. — Nếu bỏ qua, mọi thứ sẽ chỉ tệ hơn.
- The longer we wait, the more expensive it becomes. — Chờ càng lâu thì càng tốn kém.
- Onboarding new developers takes weeks because the code is so confusing. — Đưa lập trình viên mới vào việc mất nhiều tuần vì code quá khó hiểu.
- We took a shortcut to meet the deadline, and now we're paying for it. — Chúng ta đã đi đường tắt để kịp hạn chót, và giờ đang phải trả giá.

**Đề xuất tái cấu trúc**
- I'd like to propose a refactoring of the payment module. — Tôi muốn đề xuất tái cấu trúc mô-đun thanh toán.
- We should clean up this code before adding new features. — Chúng ta nên dọn code này trước khi thêm tính năng mới.
- Let's break the work into small, safe steps. — Hãy chia công việc thành các bước nhỏ, an toàn.
- I suggest we extract this logic into a separate function. — Tôi đề nghị tách logic này thành một hàm riêng.
- We could write tests first, and then refactor with confidence. — Chúng ta có thể viết test trước rồi tái cấu trúc một cách tự tin.
- It might be worth rewriting this part from scratch. — Có thể đáng để viết lại phần này từ đầu.
- Rather than rewriting everything, let's improve it step by step. — Thay vì viết lại tất cả, hãy cải thiện từng bước.
- Let's follow the boy scout rule: leave the code cleaner than we found it. — Hãy theo quy tắc hướng đạo sinh: để lại code sạch hơn lúc ta nhận.

**Thuyết phục quản lý dành thời gian**
- I'd like to ask for two days this sprint to reduce technical debt. — Tôi muốn xin hai ngày trong sprint này để giảm nợ kỹ thuật.
- This investment will pay off within three months. — Khoản đầu tư này sẽ có lãi trong ba tháng.
- Fixing this now will save us about ten hours a week. — Sửa ngay bây giờ sẽ giúp chúng ta tiết kiệm khoảng mười giờ mỗi tuần.
- If we don't fix it, we risk a major outage. — Nếu không sửa, chúng ta có nguy cơ gặp sự cố ngừng hệ thống lớn.
- I understand the deadline is tight, but this will help us deliver faster later. — Tôi hiểu hạn chót gấp, nhưng việc này sẽ giúp chúng ta giao nhanh hơn sau này.
- Can we reserve 20% of each sprint for technical debt? — Chúng ta có thể dành 20% mỗi sprint cho nợ kỹ thuật không?
- Think of it like maintaining a car: skipping the service saves money today, but costs more tomorrow. — Hãy nghĩ như bảo dưỡng xe: bỏ qua bảo dưỡng tiết kiệm tiền hôm nay nhưng tốn hơn ngày mai.

**Thảo luận rủi ro và phương án**
- A full rewrite is too risky for a system this size. — Viết lại toàn bộ quá rủi ro với hệ thống cỡ này.
- What's the worst that could happen if we change this? — Điều tồi tệ nhất có thể xảy ra nếu thay đổi cái này là gì?
- Do we have enough tests to catch regressions? — Chúng ta có đủ test để bắt các lỗi hồi quy không?
- We need to keep the old API working while we migrate. — Chúng ta cần giữ API cũ hoạt động trong lúc chuyển đổi.
- Let's use a feature flag so we can roll back quickly. — Hãy dùng feature flag để có thể quay lui nhanh.
- We can't afford to take the system offline during business hours. — Chúng ta không thể để hệ thống ngừng hoạt động trong giờ làm việc.
- Which parts cause the most pain? Let's start there. — Phần nào gây khó khăn nhất? Hãy bắt đầu từ đó.

**Trong code review và khi làm việc hằng ngày**
- Could you rename this variable? The name isn't clear. — Bạn có thể đổi tên biến này không? Tên chưa rõ nghĩa.
- This function does too many things. Can we split it? — Hàm này làm quá nhiều việc. Chúng ta có thể tách nó không?
- Please remove the dead code in this file. — Vui lòng xóa code không dùng trong file này.
- I added a TODO comment, and I'll create a ticket for it. — Tôi đã thêm chú thích TODO và sẽ tạo ticket cho nó.
- Let's log this as technical debt in the backlog. — Hãy ghi việc này là nợ kỹ thuật trong backlog.
- The refactoring didn't change any behavior; all tests still pass. — Việc tái cấu trúc không thay đổi hành vi nào; tất cả test vẫn đạt.

**Báo cáo kết quả**
- We reduced the code size by 25%. — Chúng tôi đã giảm kích thước code 25%.
- Build time went down from 12 minutes to 4 minutes. — Thời gian build giảm từ 12 phút xuống 4 phút.
- Test coverage has increased from 30% to 70%. — Độ bao phủ test đã tăng từ 30% lên 70%.
- Since the cleanup, we've had far fewer production bugs. — Từ sau đợt dọn dẹp, chúng ta có ít lỗi trên môi trường thật hơn hẳn.
- The new structure makes it much easier to add features. — Cấu trúc mới giúp thêm tính năng dễ hơn nhiều.

## 3. Ngữ pháp

### a. Thể sai khiến: have / get + vật + V3 (nhờ người khác làm)

Dùng khi **ai đó làm việc đó cho mình** (hoặc cho hệ thống), không phải tự mình làm.

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have + vật + V3** | We **had** the code **reviewed** by a senior developer. | Chúng tôi nhờ một lập trình viên cấp cao xem lại code. |
| **get + vật + V3** (thân mật hơn) | I need to **get** this bug **fixed** today. | Tôi cần làm cho lỗi này được sửa trong hôm nay. |
| **have + người + V nguyên mẫu** | The manager **had** the team **write** more tests. | Quản lý yêu cầu nhóm viết thêm test. |
| **get + người + to V** | I'll **get** Nam **to look** at it. | Tôi sẽ nhờ Nam xem giúp. |

> Nghĩa thứ hai: sự việc **không may** xảy ra với mình — *We **had** our server **hacked** last year.* (Server của chúng tôi bị tấn công năm ngoái.)

### b. Động từ + tân ngữ + to V: ask / allow / require / encourage / enable / force / remind

| Động từ | Ví dụ | Nghĩa |
|---|---|---|
| **ask** | Our manager **asked us to reduce** the debt. | Quản lý yêu cầu chúng tôi giảm nợ kỹ thuật. |
| **allow** | The new design **allows us to add** features faster. | Thiết kế mới cho phép chúng ta thêm tính năng nhanh hơn. |
| **require** | The upgrade **requires us to update** all the plugins. | Bản nâng cấp đòi hỏi chúng ta cập nhật mọi plugin. |
| **encourage** | We **encourage everyone to write** tests. | Chúng tôi khuyến khích mọi người viết test. |
| **enable** | Automation **enables the team to deploy** daily. | Tự động hóa giúp nhóm triển khai hằng ngày. |
| **force** | The old library **forced us to stay** on version 3. | Thư viện cũ buộc chúng tôi phải ở lại phiên bản 3. |
| **remind** | Please **remind me to create** a ticket. | Hãy nhắc tôi tạo ticket. |

> **Cấu trúc:** động từ + **tân ngữ** (us / the team / me) + **to + V nguyên mẫu**. Không nói *asked to us reduce*.
> Lưu ý: **let** và **make** đi với V **không có to**: *Let me check. / This makes the code easier to read.*

### c. Đề xuất mềm mỏng (hedging): might / could / seem / probably / a bit

Khi **góp ý với đồng nghiệp hoặc cấp trên**, tiếng Anh thường dùng từ làm **nhẹ** ý kiến để lịch sự, không áp đặt.

| Cách nói trực tiếp | Cách nói mềm | Nghĩa |
|---|---|---|
| This code is bad. | This code **seems a bit** hard to maintain. | Code này có vẻ hơi khó bảo trì. |
| You must rewrite it. | **You might want to** rewrite it. | Có lẽ bạn nên cân nhắc viết lại. |
| That's wrong. | **I'm not sure that's** the best approach. | Tôi không chắc đó là cách tốt nhất. |
| We need to change it. | **I think we could** change it. | Tôi nghĩ chúng ta có thể thay đổi nó. |
| It will fail. | It **may** fail under heavy load. | Nó có thể lỗi khi tải nặng. |
| Don't do that. | **Would it be better to** do it this way? | Làm theo cách này có tốt hơn không? |
| It's slow. | It **tends to** be slow at peak hours. | Nó thường chậm vào giờ cao điểm. |

> Dùng **seem / appear / tend to / probably / a bit / somewhat / I wonder if** để nói nhẹ nhàng.
> Dùng **might want to / could consider / how about + V-ing** khi đề xuất.

### d. Be worth + V-ing, be better off + V-ing, can't afford to + V

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **It's worth + V-ing** | It's **worth refactoring** this module. | Việc tái cấu trúc mô-đun này là đáng làm. |
| **It's not worth + V-ing** | It's **not worth rewriting** the old report tool. | Viết lại công cụ báo cáo cũ không đáng. |
| **be better off + V-ing** | We'd **be better off using** a standard library. | Chúng ta sẽ tốt hơn nếu dùng thư viện chuẩn. |
| **can't afford to + V** | We **can't afford to ignore** security updates. | Chúng ta không thể bỏ qua các bản cập nhật bảo mật. |
| **It's no use + V-ing** | **It's no use patching** it again. | Vá thêm lần nữa cũng vô ích. |
| **There's no point (in) + V-ing** | **There's no point in adding** features to a broken system. | Thêm tính năng vào hệ thống đang hỏng là vô nghĩa. |
| **avoid / keep / postpone + V-ing** | Let's **avoid adding** more hacks. | Hãy tránh thêm các cách sửa tạm. |

### e. Đại từ chỉ định và phân biệt: the former / the latter / each / both / either / neither / the rest

| Từ | Cách dùng | Ví dụ | Nghĩa |
|---|---|---|---|
| **the former / the latter** | cái trước / cái sau (trong hai thứ) | We can rewrite or refactor. **The former** is risky; **the latter** is safer. | Ta có thể viết lại hoặc tái cấu trúc. Cái trước rủi ro, cái sau an toàn hơn. |
| **each** | từng cái một | **Each** module has its own tests. | Mỗi mô-đun có test riêng. |
| **both** | cả hai | **Both** options are possible. | Cả hai phương án đều khả thi. |
| **either** | một trong hai | We can use **either** approach. | Ta có thể dùng một trong hai cách. |
| **neither** | không cái nào trong hai | **Neither** solution is perfect. | Không giải pháp nào hoàn hảo. |
| **the rest (of)** | phần còn lại | Let's fix this part first, and leave **the rest** for later. | Hãy sửa phần này trước và để phần còn lại cho sau. |
| **another / other** | một cái khác / những cái khác | There is **another** problem. / There are **other** options. | Còn một vấn đề nữa. / Còn các lựa chọn khác. |

> **Neither** đi với động từ **số ít** và không dùng thêm *not*: *Neither option **is** ideal.*

### f. Thì hiện tại hoàn thành và quá khứ đơn khi báo cáo tiến độ

| Thì | Dùng khi | Ví dụ | Nghĩa |
|---|---|---|---|
| **Present perfect** (has/have + V3) | kết quả còn liên quan hiện tại, chưa nêu thời điểm | We **have removed** all dead code. | Chúng tôi đã xóa hết code không dùng. |
| **Present perfect + since / for** | kéo dài đến nay | Coverage **has improved since** March. | Độ bao phủ cải thiện kể từ tháng Ba. |
| **Past simple** | hành động xong, có mốc thời gian rõ | We **migrated** the database **last week**. | Chúng tôi đã chuyển cơ sở dữ liệu tuần trước. |
| **Present perfect + yet / already** | hỏi / báo đã làm chưa | **Have** you **updated** the library **yet**? — Yes, I've **already** done it. | Bạn cập nhật thư viện chưa? — Rồi, tôi làm xong rồi. |

> Có mốc thời gian cụ thể (*yesterday, last week, in 2023*) → dùng **quá khứ đơn**, không dùng hiện tại hoàn thành.

### g. Cụm động từ (phrasal verbs) hay dùng về nợ kỹ thuật

| Cụm động từ | Nghĩa | Ví dụ |
|---|---|---|
| **clean up** | dọn dẹp | Let's **clean up** the old scripts. |
| **break down** | chia nhỏ / hỏng | We need to **break down** the task into steps. |
| **pile up** | chồng chất | Bugs **pile up** when nobody has time to fix them. |
| **pay off** | mang lại kết quả tốt | The cleanup will **pay off** next quarter. |
| **get rid of** | loại bỏ | We should **get rid of** the dead code. |
| **phase out** | loại bỏ dần | We're **phasing out** the old API. |
| **roll back** | quay lui phiên bản cũ | We **rolled back** the change after the error. |
| **hold up** | làm chậm trễ | Legacy code is **holding up** our releases. |
| **start over** | làm lại từ đầu | We decided to **start over** with a new design. |
| **fall behind** | bị tụt lại | If we don't upgrade, we'll **fall behind** our competitors. |
| **put off** | trì hoãn | We can't **put off** this upgrade any longer. |
| **come up with** | nghĩ ra | Can you **come up with** a safer plan? |

## 4. Hội thoại mẫu

**Thuyết phục quản lý dành thời gian cho nợ kỹ thuật:**

> **Hung (Developer):** Do you have a few minutes? I'd like to talk about the billing module.
>
> **Mai (Project Manager):** Sure. What's the problem?
>
> **Hung:** The code is very hard to maintain. Every time we fix one bug, two new ones appear.
>
> **Mai:** Really? How much is it slowing us down?
>
> **Hung:** New features in that module take twice as long as they used to. We spend about 30% of our time fixing old problems.
>
> **Mai:** That's a lot. What do you suggest?
>
> **Hung:** I'd like to ask for two days this sprint to refactor it step by step. It will pay off within three months.
>
> **Mai:** I understand, but the deadline for the new report feature is tight.
>
> **Hung:** I know. How about reserving 20% of each sprint for technical debt? That way we won't fall behind.
>
> **Mai:** That sounds reasonable. Please send me a short business case, and I'll get the director to approve it.
>
> **Hung:** Will do. I'll include the numbers by tomorrow.

**Nên viết lại hay tái cấu trúc?**

> **Tuan (Tech Lead):** We have two options for the old reporting tool: rewrite it or refactor it.
>
> **Lan (Developer):** Honestly, I think a full rewrite might be worth it. The code is like spaghetti.
>
> **Tuan:** I'm not sure it's the best approach. A big-bang rewrite is risky, and the system is used every day.
>
> **Lan:** That's true. And we don't have many tests.
>
> **Tuan:** Exactly. Rather than rewriting everything, we could write tests first and then clean it up piece by piece.
>
> **Lan:** Which part should we start with?
>
> **Tuan:** The one that causes the most bugs: the export function. Let's leave the rest for later.
>
> **Lan:** Okay. Should we use a feature flag so we can roll back quickly?
>
> **Tuan:** Good idea. I'll ask Nam to set it up.

**Góp ý trong code review:**

> **Phuong (Reviewer):** Thanks for the pull request. Overall it looks good, but I have a few comments.
>
> **Khoa (Author):** Sure, go ahead.
>
> **Phuong:** This function seems a bit long. Could we split it into two smaller functions?
>
> **Khoa:** Yes, that makes sense. I'll extract the validation part.
>
> **Phuong:** Also, you might want to rename the variable `x`. It isn't clear.
>
> **Khoa:** Good point. What about `customerList`?
>
> **Phuong:** Perfect. And there's some dead code at the bottom. Could you remove it?
>
> **Khoa:** Of course. I'll also add a test, so we can be sure the behavior doesn't change.
>
> **Phuong:** Great. Let me know when it's ready, and I'll approve it.

**Báo cáo kết quả sau đợt dọn dẹp:**

> **Director:** Can you update me on the cleanup project?
>
> **Hung:** Yes. We have removed about 25% of the old code, and test coverage has increased from 30% to 70%.
>
> **Director:** Has it made any difference?
>
> **Hung:** Definitely. Build time went down from 12 minutes to 4 minutes, and we've had far fewer production bugs since March.
>
> **Director:** That's impressive. Are you planning to continue?
>
> **Hung:** Yes. We'd like to keep 20% of each sprint for technical debt. Neither the team nor the customers can afford to ignore it again.
>
> **Director:** I agree. Please prepare a plan for the next quarter.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. technical debt → **nợ kỹ thuật**
2. dead code → **code không còn được dùng**
3. backward compatible → **tương thích ngược**
4. bottleneck → **điểm nghẽn**
5. buy-in → **sự đồng thuận, ủng hộ**
6. regression → **lỗi hồi quy (tính năng cũ bị hỏng do thay đổi mới)**

**Bài 2.** Điền dạng đúng của động từ (have / get + V3, hoặc động từ + tân ngữ + to V):
1. We had the code ___ by a senior developer. (review) → **reviewed**
2. I need to get this bug ___ today. (fix) → **fixed**
3. The manager asked us ___ more tests. (write) → **to write**
4. The new design allows the team ___ features faster. (add) → **to add**
5. Please remind me ___ a ticket for this task. (create) → **to create**

**Bài 3.** Làm câu nói mềm mỏng hơn (dùng gợi ý trong ngoặc):
1. This code is bad. (seem / a bit) → **This code seems a bit hard to maintain.**
2. You must rewrite this function. (might want to) → **You might want to rewrite this function.**
3. That's wrong. (I'm not sure) → **I'm not sure that's the best approach.**
4. It will fail under heavy load. (may) → **It may fail under heavy load.**

**Bài 4.** Chọn đáp án đúng (worth / better off / afford / point / use):
1. It's ___ refactoring this module because it causes many bugs. → **worth**
2. We'd be ___ using a standard library than writing our own. → **better off**
3. We can't ___ to ignore security updates. → **afford**
4. There's no ___ in adding features to a broken system. → **point**
5. It's no ___ patching it again; we need a proper fix. → **use**

**Bài 5.** Điền từ thích hợp (the former / the latter / both / either / neither / the rest):
1. We can rewrite or refactor. ___ is risky; ___ is safer. (cái trước / cái sau) → **The former / the latter**
2. ___ options are possible, so we can choose one. (cả hai) → **Both**
3. ___ solution is perfect, so we need to compare more. (không cái nào) → **Neither**
4. Let's fix this part first and leave ___ for later. (phần còn lại) → **the rest**
5. We can use ___ approach; they both work. (một trong hai) → **either**

**Bài 6.** Viết tự do: Em là lập trình viên. Viết email 4-5 câu gửi quản lý, đề xuất dành 2 ngày trong sprint này để dọn code mô-đun thanh toán. Nêu vấn đề, lợi ích (tiết kiệm thời gian) và xin ý kiến.
→ **Mẫu:** Hi Mai, I'd like to propose two days this sprint to refactor the payment module. The code is hard to maintain, and every bug fix seems to create new problems. We spend about 30% of our time fixing old issues. I believe this will pay off within three months and save us about ten hours a week. Could we discuss it at tomorrow's meeting? Best regards, Hung
