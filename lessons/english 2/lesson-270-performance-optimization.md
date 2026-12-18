# Bài 270: Tối ưu hiệu năng và tìm nguyên nhân chậm (Performance Optimization and Debugging Slowness)

> Ở **Bài 269** bạn đã học nói về giấy phép phần mềm. Bài này giúp bạn nói và viết tiếng Anh khi **hệ thống bị chậm (slow)**, **đo hiệu năng (measure performance)**, **tìm nguyên nhân gốc (root cause)**, đề xuất **cách tối ưu (optimization)** và báo cáo kết quả bằng **con số**.

## 1. Từ vựng

### Hiệu năng và số liệu (performance and metrics)

| Tiếng Anh | Nghĩa |
|---|---|
| **performance** | hiệu năng |
| **response time** | thời gian phản hồi |
| **latency** | độ trễ |
| **throughput** | thông lượng (lượng xử lý/giây) |
| **load / heavy load** | tải / tải nặng |
| **traffic spike** | lượng truy cập tăng vọt |
| **bottleneck** | điểm nghẽn |
| **memory leak** | rò rỉ bộ nhớ |
| **CPU usage / memory usage** | mức dùng CPU / bộ nhớ |
| **timeout** | quá thời gian chờ |
| **slow query** | truy vấn chậm |
| **benchmark** | phép đo so sánh hiệu năng |
| **baseline** | mốc đối chiếu ban đầu |
| **root cause** | nguyên nhân gốc |
| **scalability** | khả năng mở rộng |

### Cách tối ưu (optimization techniques)

| Tiếng Anh | Nghĩa |
|---|---|
| **to optimize / optimization** | tối ưu / sự tối ưu |
| **to profile (code)** | phân tích hiệu năng (mã) |
| **to cache / cache** | lưu đệm / bộ nhớ đệm |
| **index (database)** | chỉ mục (cơ sở dữ liệu) |
| **to compress** | nén |
| **to scale up / scale out** | nâng cấu hình / thêm máy |
| **load balancer** | bộ cân bằng tải |
| **to refactor** | tái cấu trúc mã |
| **to reduce / to cut down** | giảm |
| **to improve** | cải thiện |
| **to monitor** | giám sát |
| **to reproduce (an issue)** | tái hiện (lỗi) |
| **workaround** | cách xử lý tạm thời |
| **trade-off** | sự đánh đổi |
| **quick win** | cải tiến nhanh, hiệu quả sớm |

## 2. Mẫu câu

**Báo hệ thống chậm**
- The website is very slow today. — Hôm nay trang web rất chậm.
- The page takes more than ten seconds to load. — Trang mất hơn mười giây để tải.
- The app keeps freezing when I upload a file. — Ứng dụng cứ bị đơ khi tôi tải tệp lên.
- Users are complaining about long waiting times. — Người dùng đang phàn nàn về thời gian chờ lâu.
- It was fine yesterday, but it has been slow since this morning. — Hôm qua vẫn ổn nhưng từ sáng nay nó chậm.
- The report keeps timing out. — Báo cáo cứ bị quá thời gian chờ.
- Is anyone else having the same problem? — Có ai khác gặp vấn đề giống vậy không?
- Can you tell me exactly when it started? — Bạn cho tôi biết chính xác nó bắt đầu khi nào được không?

**Điều tra nguyên nhân**
- Let's check the server logs first. — Hãy xem log máy chủ trước.
- CPU usage jumped to 95% at around 9 a.m. — Mức dùng CPU tăng vọt lên 95% vào khoảng 9 giờ sáng.
- Memory usage keeps growing, so I suspect a memory leak. — Mức dùng bộ nhớ cứ tăng nên tôi nghi có rò rỉ bộ nhớ.
- This query scans the whole table. — Truy vấn này quét toàn bộ bảng.
- Have you been able to reproduce the issue? — Bạn đã tái hiện được lỗi chưa?
- What changed before the slowdown started? — Trước khi chậm có gì thay đổi?
- We need to find the bottleneck before we make any changes. — Chúng ta cần tìm điểm nghẽn trước khi thay đổi gì.
- I'll run a profiler to see which function is slow. — Tôi sẽ chạy công cụ profile để xem hàm nào chậm.

**Đề xuất giải pháp**
- We could add an index to this column. — Chúng ta có thể thêm chỉ mục cho cột này.
- Caching the results would reduce the load on the database. — Lưu đệm kết quả sẽ giảm tải cho cơ sở dữ liệu.
- If we compress the images, the page will load faster. — Nếu nén ảnh, trang sẽ tải nhanh hơn.
- I suggest scaling out instead of upgrading the server. — Tôi đề xuất thêm máy thay vì nâng cấp máy chủ.
- It would be better to run this job at night. — Tốt hơn là chạy tác vụ này vào ban đêm.
- Let's start with the quick wins. — Hãy bắt đầu với những cải tiến nhanh.
- As a workaround, you can export the data in smaller batches. — Như một cách tạm thời, bạn có thể xuất dữ liệu theo từng lô nhỏ hơn.
- Optimizing this code may take a few days. — Tối ưu đoạn mã này có thể mất vài ngày.

**Báo cáo kết quả bằng con số**
- The response time dropped from 4 seconds to 800 milliseconds. — Thời gian phản hồi giảm từ 4 giây xuống 800 mili giây.
- The page now loads three times faster than before. — Trang giờ tải nhanh gấp ba lần trước.
- We reduced memory usage by 40%. — Chúng tôi đã giảm 40% mức dùng bộ nhớ.
- Throughput increased by 25% after the update. — Thông lượng tăng 25% sau bản cập nhật.
- The error rate is below 1%. — Tỷ lệ lỗi dưới 1%.
- On average, the API responds in 200 milliseconds. — Trung bình API phản hồi trong 200 mili giây.
- Compared to last month, traffic has doubled. — So với tháng trước, lượng truy cập đã tăng gấp đôi.
- The new version is much more stable than the old one. — Phiên bản mới ổn định hơn nhiều so với bản cũ.

**Trao đổi với sếp, khách hàng và đồng nghiệp**
- We've found the cause and we're working on a fix. — Chúng tôi đã tìm ra nguyên nhân và đang sửa.
- The slowdown was caused by a heavy report running at peak hours. — Sự chậm trễ do một báo cáo nặng chạy vào giờ cao điểm.
- We expect the system to be back to normal by noon. — Chúng tôi dự kiến hệ thống trở lại bình thường trước trưa.
- There is a trade-off between speed and cost. — Có sự đánh đổi giữa tốc độ và chi phí.
- Do we have enough budget to add more servers? — Chúng ta có đủ ngân sách để thêm máy chủ không?
- I'd like to set up an alert for high CPU usage. — Tôi muốn thiết lập cảnh báo khi CPU dùng cao.
- We'll monitor it for a week to make sure it stays stable. — Chúng tôi sẽ giám sát một tuần để đảm bảo nó ổn định.
- I'll write up the findings and share them with the team. — Tôi sẽ viết lại kết quả và chia sẻ với nhóm.

**Viết trong ticket, commit và tài liệu**
- Steps to reproduce: open the dashboard and select "Last 12 months". — Các bước tái hiện: mở bảng điều khiển và chọn "12 tháng gần nhất".
- Expected: loads in under 2 seconds. Actual: takes about 15 seconds. — Mong đợi: tải dưới 2 giây. Thực tế: mất khoảng 15 giây.
- Root cause: a missing index on the orders table. — Nguyên nhân gốc: thiếu chỉ mục trên bảng orders.
- Fix: added an index and enabled caching. — Cách sửa: đã thêm chỉ mục và bật lưu đệm.
- Improve search performance by caching frequent queries. — Cải thiện hiệu năng tìm kiếm bằng cách lưu đệm các truy vấn thường dùng.
- Benchmark results are attached to this ticket. — Kết quả đo hiệu năng được đính kèm ticket này.

## 3. Ngữ pháp

### a. Diễn đạt nguyên nhân và kết quả: because / due to / so / therefore

| Cấu trúc | Cách dùng | Ví dụ | Nghĩa |
|---|---|---|---|
| **because + mệnh đề** | vì | The site is slow **because** traffic doubled. | Trang chậm vì lượng truy cập tăng gấp đôi. |
| **because of / due to + danh từ** | vì (danh từ/cụm danh từ) | The delay was **due to** a slow query. | Sự chậm trễ do một truy vấn chậm. |
| **so + mệnh đề** | nên | The query is slow, **so** we added an index. | Truy vấn chậm nên chúng tôi thêm chỉ mục. |
| **therefore / as a result** | do đó (đầu câu hoặc sau dấu chấm phẩy) | Traffic doubled. **As a result**, the server crashed. | Lượng truy cập tăng gấp đôi. Kết quả là máy chủ sập. |
| **cause / lead to / result in** | gây ra, dẫn đến | A memory leak **can lead to** crashes. | Rò rỉ bộ nhớ có thể dẫn đến sập. |
| **be caused by** | do (bị động) | The issue **was caused by** a bad update. | Lỗi do một bản cập nhật hỏng. |

> **because** + mệnh đề (có chủ ngữ + động từ), còn **because of / due to** + danh từ. Sai: *because of the server is slow*.

### b. Câu điều kiện loại 0, 1, 2

| Loại | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| **Loại 0** (sự thật) | If + hiện tại, hiện tại | If the cache is full, the app **slows down**. | Nếu bộ nhớ đệm đầy, ứng dụng chậm lại. |
| **Loại 1** (có thể xảy ra) | If + hiện tại, **will** + V | If we add an index, the query **will run** faster. | Nếu thêm chỉ mục, truy vấn sẽ chạy nhanh hơn. |
| **Loại 2** (giả định, ít khả năng) | If + quá khứ, **would** + V | If we had more budget, we **would add** more servers. | Nếu có thêm ngân sách, chúng tôi sẽ thêm máy chủ. |
| **unless** | = if ... not | **Unless** we fix it, users will leave. | Nếu không sửa, người dùng sẽ bỏ đi. |

> Trong câu điều kiện loại 2 dùng **were** cho mọi ngôi: *If I **were** you, I would check the logs first.* (Nếu tôi là bạn, tôi sẽ xem log trước.)

### c. So sánh và nói về con số: -er / more / as ... as / times

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **tính từ ngắn + -er + than** | The new server is **faster than** the old one. | Máy chủ mới nhanh hơn máy cũ. |
| **more + tính từ dài + than** | This method is **more reliable than** that one. | Cách này đáng tin cậy hơn cách kia. |
| **the + so sánh nhất** | This is **the slowest** page on our site. | Đây là trang chậm nhất trên trang web. |
| **as + tính từ + as** | It is **as fast as** the old version. | Nó nhanh bằng bản cũ. |
| **not as ... as** | It's **not as stable as** we expected. | Nó không ổn định như chúng tôi mong đợi. |
| **X times faster / bigger** | It's **three times faster**. | Nhanh gấp ba lần. |
| **twice as ... as / double** | Traffic is **twice as high as** last year. | Lượng truy cập gấp đôi năm ngoái. |
| **the more ..., the more ...** | **The more** users we have, **the slower** it gets. | Càng nhiều người dùng, nó càng chậm. |

### d. Tăng, giảm và các giới từ đi kèm con số

| Cụm | Ví dụ | Nghĩa |
|---|---|---|
| **increase / decrease by + số** | Traffic **increased by** 20%. | Lượng truy cập tăng 20% (mức tăng). |
| **increase / drop from X to Y** | It **dropped from** 4 s **to** 1 s. | Nó giảm từ 4 giây xuống 1 giây. |
| **reach / hit + số** | CPU **hit** 100%. | CPU chạm 100%. |
| **at + số** | Usage is **at** 80%. | Mức dùng đang ở 80%. |
| **around / about / approximately** | It takes **around** 5 seconds. | Mất khoảng 5 giây. |
| **more than / less than / under / over** | It's **under** 2 seconds. | Dưới 2 giây. |
| **an increase / a decrease of** | There was **a decrease of** 30%. | Đã giảm 30%. |
| **rise / fall / go up / go down** | Errors **went down**. | Lỗi giảm xuống. |

> **by** chỉ **mức chênh lệch** (tăng *bởi* 20%); **to** chỉ **giá trị cuối** (tăng *lên* 20%). Ví dụ: *Sales rose **by** 5%, **to** 105 units.*

### e. Hiện tại hoàn thành tiếp diễn (have/has been + V-ing)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have / has been + V-ing** | I **have been testing** the API since 9 a.m. | Tôi đã kiểm thử API từ 9 giờ sáng (vẫn đang). |
| **for + khoảng thời gian** | It **has been running** slowly **for** two hours. | Nó chạy chậm được hai giờ rồi. |
| **since + mốc thời gian** | The server **has been crashing since** Monday. | Máy chủ cứ sập từ thứ Hai. |
| **How long ... ?** | **How long has** the site **been** down? | Trang web sập bao lâu rồi? |

> Dùng khi **việc bắt đầu trong quá khứ và còn kéo dài** hoặc vừa kết thúc, và bạn muốn nhấn mạnh **quá trình**: *We've been investigating the issue all morning.* (Chúng tôi điều tra lỗi cả buổi sáng.)

### f. Thì quá khứ đơn và quá khứ tiếp diễn khi kể lại sự cố

| Thì | Cách dùng | Ví dụ | Nghĩa |
|---|---|---|---|
| **Quá khứ đơn** | hành động đã xong | The server **crashed** at 9 a.m. | Máy chủ sập lúc 9 giờ sáng. |
| **Quá khứ tiếp diễn** | hành động đang diễn ra thì có việc khác xen vào | We **were running** a backup when the CPU spiked. | Chúng tôi đang chạy sao lưu thì CPU tăng vọt. |
| **while + quá khứ tiếp diễn** | hai việc song song | **While** I **was checking** the logs, Nam restarted the server. | Trong lúc tôi xem log, Nam khởi động lại máy chủ. |
| **when + quá khứ đơn** | việc xen vào | The app froze **when** users logged in. | Ứng dụng bị đơ khi người dùng đăng nhập. |

### g. Giới từ và cụm cố định về hiệu năng

| Cụm | Nghĩa | Ví dụ |
|---|---|---|
| **at peak hours** | vào giờ cao điểm | The system is slow **at peak hours**. |
| **under heavy load** | dưới tải nặng | It fails **under heavy load**. |
| **in the background** | chạy nền | The job runs **in the background**. |
| **on average** | trung bình | **On average**, it takes 3 seconds. |
| **in terms of** | xét về | **In terms of** speed, it's much better. |
| **with regard to** | liên quan đến | **With regard to** costs, we need approval. |
| **out of memory** | hết bộ nhớ | The process ran **out of memory**. |
| **in real time** | theo thời gian thực | We monitor traffic **in real time**. |
| **at the same time** | cùng lúc | Too many users log in **at the same time**. |

### h. Cụm động từ hay dùng

| Cụm động từ | Nghĩa | Ví dụ |
|---|---|---|
| **slow down** | chậm lại | The app **slows down** after an hour. |
| **speed up** | tăng tốc | Caching will **speed up** the page. |
| **crash / go down** | sập | The server **went down** at noon. |
| **kick in** | bắt đầu có tác dụng | Autoscaling **kicks in** at 80% CPU. |
| **narrow down** | thu hẹp (nguyên nhân) | Let's **narrow down** the cause. |
| **rule out** | loại trừ | We **ruled out** a network problem. |
| **figure out** | tìm ra | I can't **figure out** why it's slow. |
| **clean up** | dọn dẹp | **Clean up** old data to save space. |
| **back up** | sao lưu | **Back up** the database before the change. |
| **roll back** | quay về bản trước | We had to **roll back** the update. |
| **keep up with** | theo kịp | The server can't **keep up with** demand. |

## 4. Hội thoại mẫu

**Báo trang web chậm:**

> **Lan:** Hi Nam, the customer portal is very slow today. Pages take more than ten seconds to load.
>
> **Nam:** Thanks for telling me. When did it start?
>
> **Lan:** It has been slow since about 9 a.m. It was fine yesterday.
>
> **Nam:** Is anyone else having the same problem?
>
> **Lan:** Yes, the whole sales team. Some people got a timeout error when they were uploading files.
>
> **Nam:** OK, I'll check the server logs and the CPU usage now.
>
> **Lan:** Thank you. Please let me know if you find the cause.

**Tìm nguyên nhân gốc:**

> **Nam:** I've been looking at the monitoring dashboard. CPU usage hit 95% at 9 a.m.
>
> **Minh:** What changed before that?
>
> **Nam:** A heavy sales report started running at the same time as the daily backup.
>
> **Minh:** So the slowdown was caused by two big jobs running at peak hours.
>
> **Nam:** Exactly. The report also has a slow query. It scans the whole orders table.
>
> **Minh:** If we add an index, the query will run much faster.
>
> **Nam:** I agree. I also suggest moving the backup to midnight.
>
> **Minh:** Good idea. Let's start with these quick wins.

**Đề xuất và báo cáo với sếp:**

> **Ms. Hoa:** Nam, how is the performance issue going?
>
> **Nam:** We've found the root cause and fixed it. We added an index and enabled caching.
>
> **Ms. Hoa:** What are the results?
>
> **Nam:** The response time dropped from 4 seconds to 800 milliseconds, so the page now loads five times faster.
>
> **Ms. Hoa:** That's great. Will it stay stable when traffic increases?
>
> **Nam:** Not necessarily. If traffic doubled, we would need to scale out. There is a trade-off between speed and cost.
>
> **Ms. Hoa:** I see. How much would it cost?
>
> **Nam:** I'll send you a quote tomorrow. Meanwhile, I'll set up an alert for high CPU usage and monitor it for a week.

**Giải thích cho khách hàng:**

> **Customer:** Our reports were very slow this morning. What happened?
>
> **Linh:** I'm sorry about that. The slowdown was caused by a heavy job that was running while many users were logging in.
>
> **Customer:** Is it fixed now?
>
> **Linh:** Yes, the system has been running normally since 11 a.m. On average, reports now open in under two seconds.
>
> **Customer:** Could it happen again?
>
> **Linh:** We've moved the heavy job to the night, so it shouldn't. Unless traffic grows a lot, the system will stay fast.
>
> **Customer:** Thanks for the clear explanation.
>
> **Linh:** You're welcome. Please contact us if you notice any problem.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. bottleneck → **điểm nghẽn**
2. memory leak → **rò rỉ bộ nhớ**
3. to cache → **lưu đệm**
4. latency → **độ trễ**
5. to roll back → **quay về bản trước**
6. workaround → **cách xử lý tạm thời**

**Bài 2.** Điền because / because of / so / as a result:
1. The site is slow ___ traffic doubled. → **because**
2. The delay was ___ a slow query. → **because of**
3. The query is slow, ___ we added an index. → **so**
4. The server ran out of memory. ___, it crashed. → **As a result**
5. We stayed late ___ the system went down. → **because**

**Bài 3.** Chia động từ trong ngoặc (câu điều kiện):
1. If we add an index, the query ___ (run) faster. → **will run**
2. If the cache is full, the app ___ (slow) down. → **slows**
3. If we had more budget, we ___ (buy) more servers. → **would buy**
4. If I ___ (be) you, I would check the logs first. → **were**
5. Unless we fix it, users ___ (leave). → **will leave**

**Bài 4.** Điền by / to / from / at / than / as:
1. Memory usage dropped ___ 40%. → **by**
2. Response time dropped ___ 4 seconds ___ 1 second. → **from / to**
3. CPU usage is ___ 80% now. → **at**
4. The new server is faster ___ the old one. → **than**
5. It's not as stable ___ we expected. → **as**
6. The page now loads three times faster ___ before. → **than**

**Bài 5.** Chia động từ trong ngoặc (hiện tại hoàn thành tiếp diễn hoặc quá khứ):
1. I ___ (test) the API since 9 a.m. → **have been testing**
2. The server ___ (crash) at 9 a.m. yesterday. → **crashed**
3. We ___ (run) a backup when the CPU spiked. → **were running**
4. How long ___ the site ___ (be) down? → **has / been**
5. They ___ (investigate) the issue for two hours. → **have been investigating**

**Bài 6.** Viết lại câu bằng cấu trúc trong ngoặc:
1. The page is slow. Traffic doubled. (because) → **The page is slow because traffic doubled.**
2. The delay was caused by a slow query. (due to) → **The delay was due to a slow query.**
3. The new server is fast. The old server is slow. (than) → **The new server is faster than the old one.**
4. We have more users. It gets slower. (the more ..., the ...) → **The more users we have, the slower it gets.**

**Bài 7.** Viết tự do: Viết báo cáo 4-5 câu gửi sếp về sự cố trang web chậm sáng nay: nguyên nhân, cách sửa, kết quả bằng con số và kế hoạch giám sát.
→ **Mẫu:** Hi Ms. Hoa, this morning the customer portal was slow because a heavy report ran at the same time as the backup. We added an index and moved the backup to midnight. As a result, the response time dropped from 4 seconds to 800 milliseconds. We have set up an alert for high CPU usage and will monitor the system for a week. Please let me know if you need more details. Best regards, Nam
