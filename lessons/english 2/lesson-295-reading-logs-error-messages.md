# Bài 295: Đọc nhật ký hệ thống và thông báo lỗi (Reading Logs & Error Messages)

> Ở **Bài 294** bạn đã học về duy trì hoạt động và khôi phục sau sự cố. Bài này giúp bạn **đọc log**, **mô tả lỗi**, **truy tìm nguyên nhân** và **báo lại phát hiện** cho đồng nghiệp bằng tiếng Anh.

## 1. Từ vựng

### Log và thông báo lỗi

| Tiếng Anh | Nghĩa |
|---|---|
| **log file** | tệp nhật ký hệ thống |
| **error message** | thông báo lỗi |
| **stack trace** | vết ngăn xếp (chuỗi hàm dẫn đến lỗi) |
| **timestamp** | dấu thời gian |
| **severity level** | mức độ nghiêm trọng |
| **warning** | cảnh báo |
| **exception** | ngoại lệ (lỗi trong chương trình) |
| **error code** | mã lỗi |
| **status code** | mã trạng thái (ví dụ 404, 500) |
| **request** | yêu cầu gửi đến hệ thống |
| **response** | phản hồi |
| **line number** | số dòng |

### Tình trạng lỗi

| Tiếng Anh | Nghĩa |
|---|---|
| **timeout** | quá thời gian chờ |
| **crash** | sập (chương trình dừng đột ngột) |
| **freeze** | treo, đứng hình |
| **corrupted** | bị hỏng (dữ liệu, tệp) |
| **expired** | hết hạn |
| **missing** | bị thiếu |
| **invalid** | không hợp lệ |
| **unauthorized** | không có quyền, chưa xác thực |
| **unreachable** | không kết nối tới được |
| **out of memory** | hết bộ nhớ |
| **intermittent** | xảy ra chập chờn, lúc có lúc không |
| **reproducible** | có thể tái hiện được |

### Hành động tìm lỗi

| Tiếng Anh | Nghĩa |
|---|---|
| **check the logs** | kiểm tra log |
| **search for** | tìm kiếm |
| **filter by** | lọc theo |
| **narrow down** | thu hẹp phạm vi |
| **rule out** | loại trừ |
| **look into** | xem xét, điều tra |
| **figure out** | tìm ra, hiểu ra |
| **trace** | truy vết |
| **reproduce** | tái hiện lỗi |
| **roll back** | quay về phiên bản trước |
| **clear the cache** | xóa bộ nhớ đệm |
| **escalate** | chuyển lên cấp cao hơn |

## 2. Mẫu câu

**Hỏi và nhờ xem log**
- Can you send me the log file? — Bạn gửi tôi tệp log được không?
- Where can I find the logs for this service? — Tôi tìm log của dịch vụ này ở đâu?
- Could you check the logs from around 9 a.m.? — Bạn xem giúp log khoảng 9 giờ sáng được không?
- What does this error message mean? — Thông báo lỗi này nghĩa là gì?
- Do you have the full stack trace? — Bạn có toàn bộ stack trace không?
- Which line is the error coming from? — Lỗi xuất phát từ dòng nào?
- Is the error message the same every time? — Lần nào thông báo lỗi cũng giống nhau à?
- Can you take a screenshot of the error? — Bạn chụp màn hình lỗi giúp được không?

**Mô tả điều đã thấy trong log**
- I found an error in the log at 09:14. — Tôi tìm thấy một lỗi trong log lúc 09:14.
- The log says the connection timed out. — Log ghi là kết nối bị quá thời gian chờ.
- There are a lot of warnings before the crash. — Có rất nhiều cảnh báo trước khi sập.
- The same error appears 200 times in an hour. — Cùng một lỗi xuất hiện 200 lần trong một giờ.
- The request returned a 500 status code. — Yêu cầu trả về mã trạng thái 500.
- The log shows "permission denied". — Log hiển thị "permission denied" (bị từ chối quyền).
- The last entry before the crash was a database error. — Dòng log cuối trước khi sập là lỗi cơ sở dữ liệu.
- The error only happens for some users. — Lỗi chỉ xảy ra với một số người dùng.

**Truy tìm nguyên nhân**
- Let's narrow it down. — Hãy thu hẹp phạm vi lại.
- I'm going to filter the logs by user ID. — Tôi sẽ lọc log theo ID người dùng.
- We need to rule out a network problem first. — Chúng ta cần loại trừ lỗi mạng trước.
- I'll look into it right away. — Tôi sẽ xem xét ngay.
- I can't figure out why it keeps failing. — Tôi không tìm ra vì sao nó cứ lỗi hoài.
- It looks like the certificate has expired. — Có vẻ chứng chỉ đã hết hạn.
- It might be caused by a recent update. — Có thể nguyên nhân là bản cập nhật gần đây.
- Did anything change before the error started? — Có gì thay đổi trước khi lỗi bắt đầu không?
- Can you reproduce the problem? — Bạn tái hiện được lỗi không?
- I can't reproduce it on my machine. — Tôi không tái hiện được lỗi trên máy của tôi.

**Báo lại phát hiện**
- The root cause is a missing configuration file. — Nguyên nhân gốc là thiếu tệp cấu hình.
- The server ran out of memory and crashed. — Máy chủ hết bộ nhớ và sập.
- While the batch job was running, the disk became full. — Trong lúc tác vụ hàng loạt đang chạy, ổ đĩa bị đầy.
- I was checking the logs when I noticed a strange pattern. — Tôi đang xem log thì thấy một mẫu bất thường.
- The problem started right after the deployment. — Vấn đề bắt đầu ngay sau lần triển khai.
- I've fixed it by clearing the cache. — Tôi đã sửa bằng cách xóa bộ nhớ đệm.
- We rolled back to the previous version. — Chúng tôi đã quay về phiên bản trước.
- I'm going to escalate this to the backend team. — Tôi sẽ chuyển việc này lên nhóm backend.

**Gợi ý cách khắc phục**
- Try restarting the service. — Thử khởi động lại dịch vụ.
- Have you tried clearing your browser cache? — Bạn đã thử xóa bộ nhớ đệm trình duyệt chưa?
- Make sure the file path is correct. — Hãy chắc là đường dẫn tệp đúng.
- You need to renew the certificate. — Bạn cần gia hạn chứng chỉ.
- We should add more detailed logging. — Chúng ta nên ghi log chi tiết hơn.
- Please don't delete the log file yet. — Xin đừng xóa tệp log vội.
- Let me know if the error comes back. — Nếu lỗi quay lại thì báo tôi nhé.

**Nói chuyện với người dùng không rành kỹ thuật**
- Could you tell me exactly what you were doing when the error appeared? — Bạn cho tôi biết chính xác bạn đang làm gì khi lỗi hiện ra được không?
- Please copy the full error message and send it to me. — Vui lòng sao chép toàn bộ thông báo lỗi và gửi cho tôi.
- Don't worry, the error doesn't mean your data is lost. — Đừng lo, lỗi này không có nghĩa là dữ liệu của bạn bị mất.
- I need to see the log to find the cause. — Tôi cần xem log để tìm nguyên nhân.
- The message means that the system couldn't find your account. — Thông báo này nghĩa là hệ thống không tìm thấy tài khoản của bạn.

## 3. Ngữ pháp

### a. Quá khứ đơn và quá khứ tiếp diễn: kể lại lỗi xảy ra thế nào

| Thì | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| **Quá khứ đơn** (việc xảy ra, xong rồi) | S + V2/ed | The server **crashed** at 9:15. | Máy chủ sập lúc 9:15. |
| **Quá khứ tiếp diễn** (việc đang diễn ra) | S + was/were + V-ing | The job **was running** at 9:15. | Tác vụ đang chạy lúc 9:15. |
| **Kết hợp** | When + quá khứ đơn, quá khứ tiếp diễn | **When** the error **appeared**, I **was saving** the file. | Khi lỗi hiện ra, tôi đang lưu tệp. |
| **Kết hợp** | While + quá khứ tiếp diễn, quá khứ đơn | **While** I **was checking** the logs, the app **crashed**. | Trong lúc tôi đang xem log thì ứng dụng sập. |

> Việc **đang diễn ra** (dài) dùng **was/were + V-ing**; việc **xen vào** (ngắn) dùng **quá khứ đơn**.
>
> **while** thường đi với quá khứ tiếp diễn; **when** thường đi với quá khứ đơn.

### b. Tính từ từ động từ V3 để mô tả trạng thái lỗi

| Động từ | Tính từ (V3) | Ví dụ | Nghĩa |
|---|---|---|---|
| corrupt | **corrupted** | The file is **corrupted**. | Tệp bị hỏng. |
| expire | **expired** | The certificate is **expired**. | Chứng chỉ đã hết hạn. |
| block | **blocked** | The port is **blocked**. | Cổng bị chặn. |
| disconnect | **disconnected** | The server is **disconnected**. | Máy chủ bị ngắt kết nối. |
| lock | **locked** | Your account is **locked**. | Tài khoản của bạn bị khóa. |
| overload | **overloaded** | The database is **overloaded**. | Cơ sở dữ liệu bị quá tải. |

> Cấu trúc: **be + V3**. Có thể đặt trước danh từ: *an **expired** certificate* (chứng chỉ hết hạn), *a **corrupted** file* (tệp bị hỏng).

### c. Cụm động từ (phrasal verbs) khi tìm lỗi

| Cụm động từ | Ví dụ | Nghĩa |
|---|---|---|
| **look into** | I'll **look into** the error. | Tôi sẽ xem xét lỗi. |
| **figure out** | We need to **figure out** the cause. | Chúng ta cần tìm ra nguyên nhân. |
| **rule out** | Let's **rule out** the network first. | Hãy loại trừ mạng trước. |
| **narrow down** | This helps us **narrow down** the problem. | Điều này giúp thu hẹp vấn đề. |
| **find out** | Did you **find out** what happened? | Bạn đã biết chuyện gì xảy ra chưa? |
| **go through** | I **went through** the logs line by line. | Tôi xem qua log từng dòng. |
| **roll back** | Please **roll back** the update. | Hãy quay về bản cập nhật trước. |
| **run out of** | The server **ran out of** memory. | Máy chủ hết bộ nhớ. |

> Với tân ngữ là **đại từ** (it, them), đặt đại từ **giữa** cụm: *roll **it** back*, *rule **it** out*. Với **look into**, **go through**, **run out of** không tách được: *look into **it***.

### d. keep / stop / start / fail to / be unable to: nói về lỗi lặp lại

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **keep + V-ing** (cứ... mãi) | The app **keeps crashing**. | Ứng dụng cứ sập hoài. |
| **stop + V-ing** (ngừng) | The service **stopped responding**. | Dịch vụ ngừng phản hồi. |
| **start + V-ing / to V** | It **started showing** errors yesterday. | Nó bắt đầu báo lỗi từ hôm qua. |
| **fail to + V** (không thể) | The script **failed to connect** to the database. | Tập lệnh không kết nối được với cơ sở dữ liệu. |
| **be unable to + V** | The system **is unable to find** the file. | Hệ thống không tìm thấy tệp. |
| **can't / couldn't + V** | I **couldn't open** the log file. | Tôi không mở được tệp log. |

> **fail to** + động từ nguyên mẫu, **không** dùng V-ing: ✗ *failed connecting* → ✓ *failed to connect*.

### e. Mức độ chắc chắn về nguyên nhân: must / might / probably / it looks like

| Mức độ | Cách nói | Ví dụ | Nghĩa |
|---|---|---|---|
| Rất chắc | **must be** / **It's definitely** | It **must be** a permission problem. | Chắc chắn là lỗi quyền truy cập. |
| Khá chắc | **probably** / **It looks like** | It **looks like** the disk is full. | Có vẻ ổ đĩa đã đầy. |
| Chưa chắc | **might** / **could** / **maybe** | It **might** be a network issue. | Có thể là lỗi mạng. |
| Không thể | **can't be** | It **can't be** the password. | Không thể là do mật khẩu. |

> Khi **chưa kiểm tra xong**, nên dùng **might / could / it looks like** để không kết luận vội.

## 4. Hội thoại mẫu

**Nhờ xem log:**

> **Lan:** Hi Tom, the payment page keeps failing. Could you check the logs?
>
> **Tom:** Sure. What time did the problem start?
>
> **Lan:** Around 9 a.m. Some customers can pay, but others can't.
>
> **Tom:** OK. I'll look into it and filter the logs by that time.

**Tìm thấy lỗi:**

> **Tom:** I found the error. The log says the connection to the database timed out.
>
> **Lan:** Is it the same error every time?
>
> **Tom:** Yes. It appears about 200 times an hour, mostly when traffic is high.
>
> **Lan:** So it might be an overload problem.
>
> **Tom:** Probably. Let's rule out the network first.

**Kể lại sự việc:**

> **Manager:** What happened this morning?
>
> **Tom:** I was checking the logs when the server crashed.
>
> **Manager:** Why did it crash?
>
> **Tom:** It ran out of memory while a big batch job was running.
>
> **Manager:** Did you fix it?
>
> **Tom:** Yes. I restarted the service, and I'm going to add a memory limit to the job.

**Hỗ trợ người dùng:**

> **Nam:** I see an error message and I can't log in.
>
> **Hà:** Could you tell me exactly what it says?
>
> **Nam:** It says "Your account is locked."
>
> **Hà:** Don't worry, your data is safe. You entered the wrong password too many times. I'll unlock it for you.
>
> **Nam:** Thank you!

**Lỗi sau khi triển khai:**

> **Anna:** The errors started right after the deployment.
>
> **Minh:** Did anything change in the configuration?
>
> **Anna:** Yes, I think a configuration file is missing.
>
> **Minh:** That might be the root cause. Let's roll it back for now.
>
> **Anna:** Good idea. I'll look into the missing file and let you know.

**Báo cáo nguyên nhân gốc:**

> **Tom:** I've found the root cause. An expired certificate blocked the connection.
>
> **Lan:** How did you figure it out?
>
> **Tom:** I went through the logs line by line. The same warning appeared every day for a week.
>
> **Lan:** We should add an alert for expiring certificates.
>
> **Tom:** I agree. I'll also add more detailed logging.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. timeout → **quá thời gian chờ**
2. stack trace → **vết ngăn xếp (chuỗi hàm dẫn đến lỗi)**
3. expired → **hết hạn**
4. intermittent → **xảy ra chập chờn**
5. roll back → **quay về phiên bản trước**
6. unreachable → **không kết nối tới được**

**Bài 2.** Chia động từ trong ngoặc (quá khứ đơn hoặc quá khứ tiếp diễn):
1. When the error (appear) ___, I (save) ___ the file. → **appeared / was saving**
2. While I (check) ___ the logs, the app (crash) ___. → **was checking / crashed**
3. The server (run) ___ a backup when it (run) ___ out of memory. → **was running / ran**
4. What (you / do) ___ when the screen froze? → **were you doing**

**Bài 3.** Chọn tính từ đúng: **corrupted**, **expired**, **blocked**, **locked**, **overloaded**:
1. The certificate is ___, so users see a warning. → **expired**
2. I can't open this file because it is ___. → **corrupted**
3. The account is ___ after five wrong passwords. → **locked**
4. The database is ___ during peak hours. → **overloaded**

**Bài 4.** Điền từ thích hợp: **keeps**, **failed to**, **unable to**, **stopped**, **looks like**:
1. The app ___ crashing every morning. → **keeps**
2. The script ___ connect to the server. → **failed to**
3. The service ___ responding at 9:15. → **stopped**
4. It ___ the disk is full. → **looks like**
5. The system is ___ find the configuration file. → **unable to**

**Bài 5.** Sửa lỗi sai trong mỗi câu:
1. The script failed connecting to the database. → **The script failed to connect to the database.**
2. Please roll back it. → **Please roll it back.**
3. I looked it into yesterday. → **I looked into it yesterday.**
4. While the error appeared, I was working. → **When the error appeared, I was working.**

**Bài 6.** Viết tự do: Em viết 4-5 câu báo cáo cho quản lý về một lỗi em vừa tìm ra: lỗi xảy ra lúc nào, em đang làm gì khi thấy lỗi, nguyên nhân gốc và cách sửa. Dùng ít nhất một câu quá khứ tiếp diễn và một cụm động từ.
→ **Mẫu:** Hi, I was checking the logs at 10 a.m. when I noticed a lot of timeout errors. I went through the entries and found the root cause: an expired certificate was blocking the connection. I renewed the certificate, and the system is working again. I will add an alert so we can avoid this problem in the future.
