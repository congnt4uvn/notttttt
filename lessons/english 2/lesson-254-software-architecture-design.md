# Bài 254: Thiết kế kiến trúc phần mềm (Software Architecture and Design Discussions)

## 1. Từ vựng

### Kiến trúc và thành phần hệ thống

| Tiếng Anh | Nghĩa |
|---|---|
| **architecture** | kiến trúc (cách tổ chức hệ thống) |
| **design document** | tài liệu thiết kế |
| **diagram** | sơ đồ |
| **monolith** | hệ thống nguyên khối (một khối lớn) |
| **microservices** | kiến trúc vi dịch vụ (nhiều dịch vụ nhỏ) |
| **module / component** | mô-đun / thành phần |
| **service** | dịch vụ |
| **layer** | tầng (ví dụ: tầng giao diện, tầng dữ liệu) |
| **load balancer** | bộ cân bằng tải |
| **cache** | bộ nhớ đệm |
| **message queue** | hàng đợi thông điệp |
| **gateway** | cổng trung gian (ví dụ: API gateway) |
| **database schema** | cấu trúc cơ sở dữ liệu |
| **single point of failure** | điểm lỗi duy nhất (hỏng là cả hệ thống ngừng) |

### Chất lượng và đánh đổi

| Tiếng Anh | Nghĩa |
|---|---|
| **trade-off** | sự đánh đổi |
| **scalability / scalable** | khả năng mở rộng / có thể mở rộng |
| **reliability** | độ tin cậy |
| **availability** | độ sẵn sàng (hệ thống chạy được) |
| **performance** | hiệu năng |
| **latency** | độ trễ |
| **throughput** | thông lượng (xử lý được bao nhiêu yêu cầu) |
| **maintainability** | khả năng bảo trì |
| **complexity** | độ phức tạp |
| **bottleneck** | nút thắt cổ chai |
| **technical debt** | nợ kỹ thuật (làm tạm cho nhanh, sau phải sửa) |
| **tightly / loosely coupled** | gắn kết chặt / lỏng lẻo với nhau |
| **to refactor** | tái cấu trúc mã |
| **to decouple** | tách rời các phần |
| **to migrate** | chuyển đổi sang hệ thống mới |
| **to scale up / out** | mở rộng theo chiều dọc (máy mạnh hơn) / chiều ngang (thêm máy) |

## 2. Mẫu câu

**Mở đầu buổi thảo luận thiết kế**
- Let's walk through the architecture diagram. — Ta cùng xem qua sơ đồ kiến trúc nhé.
- The goal of this design is to handle more users. — Mục tiêu của thiết kế này là xử lý nhiều người dùng hơn.
- I've written a short design document for review. — Tôi đã viết một tài liệu thiết kế ngắn để mọi người xem xét.
- Before we start, let me explain the problem we're solving. — Trước khi bắt đầu, để tôi giải thích vấn đề ta đang giải quyết.
- Here is the big picture. — Đây là bức tranh tổng thể.
- This part of the system is responsible for payments. — Phần này của hệ thống chịu trách nhiệm thanh toán.
- Please stop me if anything is unclear. — Nếu chỗ nào chưa rõ, hãy ngắt lời tôi nhé.
- Let's focus on the main flow first. — Ta tập trung vào luồng chính trước.

**Mô tả cách hệ thống hoạt động**
- The request goes through the load balancer first. — Yêu cầu đi qua bộ cân bằng tải trước.
- The service reads the data from the cache. — Dịch vụ đọc dữ liệu từ bộ nhớ đệm.
- If the data isn't in the cache, it queries the database. — Nếu dữ liệu không có trong cache, nó truy vấn cơ sở dữ liệu.
- Each service talks to the others through an API. — Mỗi dịch vụ giao tiếp với các dịch vụ khác qua API.
- Messages are placed in a queue and processed one by one. — Thông điệp được đưa vào hàng đợi và xử lý lần lượt.
- The orders service doesn't know anything about the users service. — Dịch vụ đơn hàng không biết gì về dịch vụ người dùng.
- Data is stored in two regions for safety. — Dữ liệu được lưu ở hai khu vực để an toàn.
- Everything is logged and sent to the monitoring tool. — Mọi thứ đều được ghi log và gửi đến công cụ giám sát.

**Hỏi và làm rõ thiết kế**
- Why did we choose this database? — Tại sao ta chọn cơ sở dữ liệu này?
- What happens if this service goes down? — Chuyện gì xảy ra nếu dịch vụ này ngừng chạy?
- How many requests can it handle per second? — Nó xử lý được bao nhiêu yêu cầu mỗi giây?
- Where is the bottleneck in the current system? — Nút thắt cổ chai của hệ thống hiện tại ở đâu?
- Is there a single point of failure? — Có điểm lỗi duy nhất nào không?
- How will this affect the existing features? — Điều này sẽ ảnh hưởng thế nào đến các tính năng hiện có?
- Have we considered using a message queue here? — Ta đã cân nhắc dùng hàng đợi thông điệp ở đây chưa?
- Who will maintain this component after launch? — Ai sẽ bảo trì thành phần này sau khi ra mắt?

**Đề xuất và đưa ra khuyến nghị**
- I'd recommend splitting the system into smaller services. — Tôi khuyến nghị tách hệ thống thành các dịch vụ nhỏ hơn.
- I suggest that we add a cache in front of the database. — Tôi đề xuất ta thêm cache trước cơ sở dữ liệu.
- One option is to scale out by adding more servers. — Một lựa chọn là mở rộng ngang bằng cách thêm máy chủ.
- It would be better to keep it simple at the beginning. — Nên giữ đơn giản lúc đầu thì tốt hơn.
- We should avoid over-engineering this. — Ta nên tránh làm quá phức tạp.
- Why don't we start with a prototype? — Sao ta không bắt đầu bằng một bản mẫu?
- My recommendation is to use the managed service. — Khuyến nghị của tôi là dùng dịch vụ được quản lý sẵn.
- Let's document the decision so we don't forget why. — Hãy ghi lại quyết định để sau này không quên lý do.

**Nói về ưu và nhược điểm, đánh đổi**
- The advantage of microservices is that teams can work independently. — Ưu điểm của microservices là các nhóm làm việc độc lập được.
- The downside is that the system becomes more complex. — Nhược điểm là hệ thống trở nên phức tạp hơn.
- It's a trade-off between speed and consistency. — Đó là sự đánh đổi giữa tốc độ và tính nhất quán.
- On the one hand, it's fast; on the other hand, it's expensive. — Một mặt thì nhanh, mặt khác thì tốn kém.
- This approach is cheaper, but it's harder to scale. — Cách này rẻ hơn nhưng khó mở rộng hơn.
- We gain flexibility, but we lose simplicity. — Ta được sự linh hoạt nhưng mất đi sự đơn giản.
- The risk is that we create too much technical debt. — Rủi ro là ta tạo ra quá nhiều nợ kỹ thuật.
- Both options have pros and cons. — Cả hai lựa chọn đều có ưu và nhược điểm.

**Bàn về hiệu năng và khả năng mở rộng**
- The response time is too slow during peak hours. — Thời gian phản hồi quá chậm vào giờ cao điểm.
- Traffic doubles every month. — Lưu lượng truy cập tăng gấp đôi mỗi tháng.
- The database can't keep up with the load. — Cơ sở dữ liệu không theo kịp tải.
- Adding a cache should reduce the latency. — Thêm cache sẽ giúp giảm độ trễ.
- We need to run a load test before the launch. — Ta cần chạy kiểm thử tải trước khi ra mắt.
- The system must stay available even if one server fails. — Hệ thống phải luôn hoạt động dù một máy chủ hỏng.
- Let's measure first and optimize later. — Hãy đo trước rồi tối ưu sau.
- This query is slow because the table has no index. — Truy vấn này chậm vì bảng không có chỉ mục.

**Phản biện và không đồng ý một cách lịch sự**
- I see your point, but I'm worried about the cost. — Tôi hiểu ý bạn, nhưng tôi lo về chi phí.
- I'm not sure that will scale. — Tôi không chắc cách đó mở rộng được.
- Could you explain why this is better than the current design? — Bạn giải thích vì sao cách này tốt hơn thiết kế hiện tại được không?
- That might work, but it could be too complicated for our team. — Cách đó có thể được, nhưng có lẽ quá phức tạp với nhóm ta.
- I'd like to hear other opinions before we decide. — Tôi muốn nghe thêm ý kiến khác trước khi quyết định.
- Let's compare both options in a table. — Hãy so sánh hai lựa chọn trong một bảng.
- Can we test this idea on a small scale first? — Ta thử ý tưởng này ở quy mô nhỏ trước được không?
- Let's agree to disagree and ask the architect. — Ta cứ giữ ý kiến riêng và hỏi kiến trúc sư.

**Kế hoạch chuyển đổi và tái cấu trúc**
- We used to run everything on a single server. — Trước đây ta chạy mọi thứ trên một máy chủ.
- We're planning to migrate to the cloud in stages. — Ta dự định chuyển lên đám mây theo từng giai đoạn.
- Let's move one module at a time. — Hãy chuyển từng mô-đun một.
- We need to keep the old system running during the migration. — Ta cần giữ hệ thống cũ hoạt động trong lúc chuyển đổi.
- The legacy code is hard to change. — Mã cũ rất khó sửa.
- Refactoring will make the code easier to maintain. — Tái cấu trúc sẽ giúp mã dễ bảo trì hơn.
- Do we have a rollback plan? — Ta có kế hoạch quay lại phiên bản cũ không?
- The new design should be ready for review by next Friday. — Thiết kế mới nên sẵn sàng để xem xét trước thứ Sáu tới.

## 3. Ngữ pháp

### a. Động từ khuyết thiếu chỉ suy đoán: must / might / could / can't

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **must** + V (gần như chắc chắn) | The cache **must** be full. | Cache chắc hẳn đã đầy. |
| **might / may / could** + V (có thể) | The database **might** be the bottleneck. | Cơ sở dữ liệu có thể là nút thắt. |
| **can't** + V (chắc chắn không) | It **can't** be the network. | Không thể là do mạng. |
| **must have** + V3 (chắc đã) | Someone **must have** changed the config. | Chắc hẳn ai đó đã đổi cấu hình. |
| **might have** + V3 (có thể đã) | We **might have** missed a case. | Có thể ta đã bỏ sót một trường hợp. |
| **can't have** + V3 (chắc chắn đã không) | It **can't have** been the update. | Không thể là do bản cập nhật. |

> Mức chắc chắn: **must** (khoảng 90%) > **might / may / could** (khoảng 50%) > **can't** (khoảng 0%). Không dùng *mustn't* để suy đoán phủ định; dùng **can't**.

### b. Danh động từ (V-ing) và to + V sau một số động từ

| Nhóm | Ví dụ | Nghĩa |
|---|---|---|
| **suggest / recommend / avoid / consider** + V-ing | I **suggest adding** a cache. | Tôi đề xuất thêm cache. |
| **enjoy / keep / finish / mind** + V-ing | We **keep getting** timeout errors. | Ta cứ gặp lỗi quá thời gian. |
| **decide / plan / want / need** + to V | We **decided to use** a queue. | Ta đã quyết định dùng hàng đợi. |
| **agree / hope / expect / manage** + to V | We **expect to finish** by June. | Ta dự kiến xong trước tháng Sáu. |
| **stop + V-ing** (ngừng làm) | We **stopped using** the old API. | Ta đã ngừng dùng API cũ. |
| **stop + to V** (dừng để làm) | We **stopped to check** the logs. | Ta dừng lại để kiểm tra log. |
| **be used to + V-ing** (quen với) | We're **used to working** with legacy code. | Ta quen làm việc với mã cũ. |

> Ghi nhớ: **suggest, recommend, avoid, consider** không đi với *to V*. Nói *I suggest **using*** hoặc *I suggest **that we use***, không nói *I suggest to use*.

### c. Từ nối chỉ sự tương phản: but / however / although / whereas

| Từ nối | Ví dụ | Nghĩa |
|---|---|---|
| **but** | It's fast, **but** it's expensive. | Nó nhanh nhưng đắt. |
| **however** (đầu câu, có dấu phẩy) | It's fast. **However,** it's expensive. | Nó nhanh. Tuy nhiên, nó đắt. |
| **although / even though** + mệnh đề | **Although** it's fast, it's expensive. | Mặc dù nhanh, nó vẫn đắt. |
| **despite / in spite of** + danh từ / V-ing | **Despite** the cost, we chose it. | Bất chấp chi phí, ta vẫn chọn nó. |
| **whereas / while** (đối chiếu hai vế) | A monolith is simple, **whereas** microservices are flexible. | Nguyên khối thì đơn giản, còn vi dịch vụ thì linh hoạt. |
| **on the other hand** | **On the other hand,** it needs more staff. | Mặt khác, nó cần thêm người. |
| **instead** | We didn't rewrite it. **Instead,** we refactored it. | Ta không viết lại. Thay vào đó, ta tái cấu trúc. |

> **Although** + mệnh đề (có chủ ngữ + động từ), còn **despite / in spite of** + danh từ hoặc V-ing. Không dùng cùng lúc *Although ... but*: nói *Although it's slow, we use it*, không nói *Although it's slow, but we use it*.

### d. Nguyên nhân và kết quả: so / therefore / lead to / result in

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **so** + mệnh đề | The server crashed, **so** users lost data. | Máy chủ sập nên người dùng mất dữ liệu. |
| **therefore / as a result** | **Therefore,** we added a backup. | Vì vậy, ta thêm bản sao lưu. |
| **because / since** + mệnh đề | **Since** traffic grew, we need more servers. | Vì lưu lượng tăng, ta cần thêm máy chủ. |
| **lead to** + danh từ | A single server **leads to** downtime. | Chỉ một máy chủ dẫn đến ngừng hoạt động. |
| **result in** + danh từ | Poor design **results in** high costs. | Thiết kế kém dẫn đến chi phí cao. |
| **cause** + danh từ + V | Slow queries **cause** the page to freeze. | Truy vấn chậm làm trang bị treo. |
| **so ... that** | It's **so** slow **that** users leave. | Nó chậm đến mức người dùng bỏ đi. |

> **so** nối hai mệnh đề, đứng giữa câu: *..., so ...*. **Therefore / As a result** đứng đầu câu và theo sau là dấu phẩy. **lead to / result in** đi với danh từ, không đi với mệnh đề.

### e. Thói quen và trạng thái trong quá khứ: used to / would

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **used to** + V (trạng thái / thói quen cũ) | We **used to** have one big database. | Trước đây ta có một cơ sở dữ liệu lớn. |
| **didn't use to** + V | We **didn't use to** have a cache. | Trước đây ta không có cache. |
| **Did ... use to ...?** | **Did** you **use to** deploy by hand? | Trước đây bạn có triển khai thủ công không? |
| **would** + V (thói quen lặp lại) | Every night, the job **would** fail. | Mỗi đêm công việc đó lại hỏng. |
| **be used to + V-ing** (đã quen) | I'm **used to reading** design documents. | Tôi quen đọc tài liệu thiết kế. |
| **get used to + V-ing** (dần quen) | You'll **get used to** working with queues. | Bạn sẽ dần quen làm việc với hàng đợi. |

> **used to** + V nói về chuyện *đã từng đúng nhưng nay không còn*. **would** chỉ dùng cho hành động lặp lại, không dùng cho trạng thái (*We would have a monolith* là sai; nói *We used to have a monolith*).

### f. Câu đề nghị: recommend / suggest / propose that + V

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **recommend that** + S + (should) + V | I **recommend that** we **use** a queue. | Tôi khuyến nghị ta dùng hàng đợi. |
| **suggest that** + S + V | She **suggested that** we **keep** it simple. | Cô ấy đề xuất ta giữ cho đơn giản. |
| **propose that** + S + V | I **propose that** the team **review** it. | Tôi đề nghị nhóm xem xét nó. |
| **It's important that** + S + V | **It's important that** the data **be** encrypted. | Điều quan trọng là dữ liệu được mã hóa. |
| **insist on** + V-ing | He **insisted on** testing first. | Anh ấy khăng khăng phải kiểm thử trước. |
| **Why don't we** + V? | **Why don't we** try a prototype? | Sao ta không thử bản mẫu? |
| **How about** + V-ing? | **How about** splitting the service? | Tách dịch vụ ra thì sao? |

> Sau **recommend / suggest / propose that**, động từ **giữ nguyên mẫu** (không thêm -s, không chia thì): *I recommend that he **use*** (không phải *uses*). Văn nói hằng ngày thường dùng *should*: *I recommend that he should use*.

### g. Làm mềm ý kiến: nói giảm (hedging)

| Cụm từ | Ví dụ | Nghĩa |
|---|---|---|
| **I think / I feel / I believe** | **I think** a queue would help. | Tôi nghĩ hàng đợi sẽ giúp ích. |
| **It seems / It looks like** | **It seems** the cache is too small. | Có vẻ cache quá nhỏ. |
| **probably / possibly / perhaps** | It's **probably** a network issue. | Có lẽ là sự cố mạng. |
| **a bit / a little / slightly** | The design is **a bit** complex. | Thiết kế hơi phức tạp. |
| **tend to** | Monoliths **tend to** grow too big. | Hệ thống nguyên khối có xu hướng phình to. |
| **In my experience** | **In my experience,** simple designs last longer. | Theo kinh nghiệm của tôi, thiết kế đơn giản bền hơn. |
| **To be honest** | **To be honest,** I'm not convinced. | Thật lòng thì tôi chưa bị thuyết phục. |

> Trong họp kỹ thuật, nói giảm giúp ý kiến phản biện nghe lịch sự hơn: thay *This is wrong* bằng *I'm not sure this will scale*.

## 4. Hội thoại mẫu

**Thảo luận chọn kiến trúc (monolith hay microservices):**

> **Lan (Tech Lead):** Let's walk through the proposal. I suggest splitting the shop into smaller services.
>
> **Dung (Senior Developer):** I see your point, but I'm worried about the complexity.
>
> **Lan:** That's fair. The downside is that we'll need more monitoring. However, teams can deploy independently.
>
> **Dung:** Our team is small, so maybe we don't need that yet.
>
> **Lan:** What do you recommend?
>
> **Dung:** I'd recommend keeping the monolith for now and refactoring it into clear modules.
>
> **Lan:** That could work. We can migrate later if traffic keeps growing.
>
> **Dung:** Exactly. Let's write down the decision in the design document.

**Tìm nút thắt cổ chai:**

> **Tom (Developer):** The checkout page is too slow during sales. It takes ten seconds to load.
>
> **Mai (Architect):** It might be the database. What does the monitoring tool say?
>
> **Tom:** CPU is high, and one query takes eight seconds.
>
> **Mai:** That query must be missing an index. Did anyone change the table recently?
>
> **Tom:** Yes, someone added a column last week.
>
> **Mai:** Then let's add an index first. After that, we can consider adding a cache.
>
> **Tom:** Okay. I'll run a load test after the fix.

**Hỏi về điểm lỗi duy nhất:**

> **Ken (Manager):** What happens if the payment service goes down?
>
> **Hoa (Developer):** At the moment, orders stop completely. It's a single point of failure.
>
> **Ken:** That's risky. How can we fix it?
>
> **Hoa:** I propose that we put the requests in a queue. If the service fails, the orders wait there.
>
> **Ken:** So no order will be lost?
>
> **Hoa:** Right. Although customers may see a short delay, the data will be safe.
>
> **Ken:** That sounds good. Please add it to the plan.

**Chuyển hệ thống cũ lên đám mây:**

> **Minh (New Engineer):** Why is this part so hard to change?
>
> **Sara (Senior Engineer):** We used to run everything on one server, and nobody refactored it. It's now legacy code.
>
> **Minh:** Are we going to rewrite it?
>
> **Sara:** No, we'll migrate it in stages. We'll move one module at a time.
>
> **Minh:** What if something goes wrong?
>
> **Sara:** We'll keep the old system running, so we can roll back at any time.
>
> **Minh:** That's a relief. I'll start with the reports module.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. monolith → **hệ thống nguyên khối**
2. bottleneck → **nút thắt cổ chai**
3. trade-off → **sự đánh đổi**
4. technical debt → **nợ kỹ thuật**
5. latency → **độ trễ**
6. single point of failure → **điểm lỗi duy nhất**

**Bài 2.** Chọn đáp án đúng (must / might / can't):
1. The server is at 100% CPU. The cache ___ be full. (gần như chắc chắn) → **must**
2. I'm not sure, but it ___ be the network. (có thể) → **might**
3. The network was fine all day. It ___ be the network. (chắc chắn không) → **can't**
4. Someone ___ have changed the config; it worked yesterday. (chắc chắn đã) → **must**
5. We ___ have missed a case in the tests. (có thể đã) → **might**
6. It ___ have been the update; we didn't deploy anything. (chắc chắn không phải) → **can't**

**Bài 3.** Chia động từ trong ngoặc (V-ing hoặc to V):
1. I suggest ___ a cache. (add) → **adding**
2. We decided ___ a message queue. (use) → **to use**
3. We should avoid ___ the design too complex. (make) → **making**
4. We expect ___ the migration by June. (finish) → **to finish**
5. We keep ___ timeout errors. (get) → **getting**
6. We stopped ___ the old API last year. (use) → **using**

**Bài 4.** Chọn từ nối đúng:
1. It's fast, ___ it's expensive. (but / so) → **but**
2. ___ it's slow, we still use it. (Although / Despite) → **Although**
3. ___ the cost, we chose the managed service. (Although / Despite) → **Despite**
4. The server crashed, ___ users lost data. (so / however) → **so**
5. Poor design ___ high costs. (results in / results) → **results in**
6. A monolith is simple, ___ microservices are flexible. (whereas / because) → **whereas**

**Bài 5.** Sắp xếp thành câu hoàn chỉnh:
1. recommend / we / that / I / use / a queue → **I recommend that we use a queue.**
2. the request / goes / through / first / the load balancer → **The request goes through the load balancer first.**
3. used / one / we / to / server / run everything / on → **We used to run everything on one server.**
4. is / there / a / single point of failure / ? → **Is there a single point of failure?**

**Bài 6.** Viết tự do: nhóm bạn đang phân vân giữa dùng một cơ sở dữ liệu duy nhất hay tách thành nhiều cơ sở dữ liệu. Hãy (1) nêu một ưu điểm, (2) nêu một nhược điểm bằng từ nối tương phản, (3) đưa ra khuyến nghị với *recommend that*, (4) hỏi ý kiến đồng nghiệp.
→ **Mẫu:** A single database is easy to manage. However, it can become a bottleneck when traffic grows. I recommend that we start with one database and split it later if needed. What do you think?

