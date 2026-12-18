# Bài 260: Tự động hóa công việc bằng script (Automation and Scripting)

> Ở **Bài 259** bạn đã đóng gói và chạy ứng dụng bằng container. Bài này nói về cách **tự động hóa những việc lặp đi lặp lại** ở văn phòng và trong IT: viết script, đặt lịch chạy tự động (cron job), tạo báo cáo tự động, xử lý lỗi của script, đề xuất tự động hóa với quản lý và hướng dẫn đồng nghiệp dùng công cụ bằng tiếng Anh.

## 1. Từ vựng

### Script và công cụ tự động hóa (scripts and automation tools)

| Tiếng Anh | Nghĩa |
|---|---|
| **automation** | tự động hóa |
| **script** | đoạn mã lệnh (kịch bản) chạy tự động |
| **to automate a task** | tự động hóa một công việc |
| **repetitive / manual task** | việc lặp đi lặp lại / việc làm thủ công |
| **scheduled job / cron job** | tác vụ chạy theo lịch |
| **trigger** | điều kiện kích hoạt |
| **workflow** | quy trình làm việc |
| **bot** | chương trình tự động (bot) |
| **macro** | macro (chuỗi thao tác ghi sẵn trong Excel, Word) |
| **template** | mẫu có sẵn |
| **input / output** | dữ liệu đầu vào / đầu ra |
| **parameter / argument** | tham số |
| **library / package** | thư viện / gói mã |
| **to parse a file** | đọc và phân tích một tệp |
| **batch processing** | xử lý hàng loạt |

### Chạy, kiểm tra và sửa lỗi (running, testing and fixing)

| Tiếng Anh | Nghĩa |
|---|---|
| **to run / execute a script** | chạy script |
| **to schedule a task** | đặt lịch cho một tác vụ |
| **to log / log file** | ghi log / tệp log |
| **error handling** | xử lý lỗi |
| **exception** | ngoại lệ (lỗi phát sinh khi chạy) |
| **to time out** | quá thời gian chờ |
| **to retry** | thử lại |
| **permission denied** | bị từ chối quyền truy cập |
| **to hard-code** | viết cứng (giá trị) vào mã |
| **to maintain a script** | bảo trì script |
| **dry run** | chạy thử (không thay đổi dữ liệu thật) |
| **time-saving / error-prone** | tiết kiệm thời gian / dễ sai sót |
| **return on investment (ROI)** | lợi ích thu về so với chi phí bỏ ra |
| **proof of concept** | bản thử nghiệm chứng minh ý tưởng |
| **documentation** | tài liệu hướng dẫn |

## 2. Mẫu câu

**Nêu vấn đề: việc thủ công tốn thời gian**
- I spend two hours every Monday copying data into a spreadsheet. — Thứ Hai nào tôi cũng mất hai tiếng chép dữ liệu vào bảng tính.
- This task is repetitive and error-prone. — Việc này lặp đi lặp lại và dễ sai sót.
- We do the same thing by hand every day. — Ngày nào chúng tôi cũng làm cùng một việc bằng tay.
- It takes too long to create the weekly report manually. — Tạo báo cáo hằng tuần thủ công mất quá nhiều thời gian.
- Last month, someone forgot to send the invoices. — Tháng trước có người quên gửi hóa đơn.
- There must be a faster way to do this. — Chắc chắn phải có cách nhanh hơn để làm việc này.
- We're wasting time on tasks that a computer could do. — Chúng ta đang lãng phí thời gian vào những việc máy tính có thể làm.
- Is there a way to automate this? — Có cách nào tự động hóa việc này không?
- I'm tired of renaming hundreds of files one by one. — Tôi chán việc đổi tên hàng trăm tệp từng cái một rồi.
- Nobody wants to do this boring job anymore. — Không ai còn muốn làm việc nhàm chán này nữa.

**Đề xuất tự động hóa với quản lý**
- I'd like to propose automating the monthly report. — Tôi muốn đề xuất tự động hóa báo cáo hằng tháng.
- A simple script could save us ten hours a week. — Một script đơn giản có thể giúp chúng ta tiết kiệm mười tiếng mỗi tuần.
- It will reduce human errors significantly. — Nó sẽ giảm đáng kể lỗi do con người.
- The script runs automatically every night at 2 a.m. — Script chạy tự động mỗi đêm lúc 2 giờ sáng.
- I can build a proof of concept in two days. — Tôi có thể làm bản thử nghiệm trong hai ngày.
- It's worth trying before we buy an expensive tool. — Đáng để thử trước khi mua một công cụ đắt tiền.
- The setup will cost us a few days, but we'll save weeks later. — Việc thiết lập tốn vài ngày, nhưng sau này chúng ta tiết kiệm được hàng tuần.
- The return on investment is clear. — Lợi ích thu về rất rõ ràng.
- Not everything should be automated. — Không phải việc gì cũng nên tự động hóa.
- We should automate the boring tasks first. — Chúng ta nên tự động hóa các việc nhàm chán trước.

**Viết và chạy script**
- The script reads the file and sends the results by email. — Script đọc tệp và gửi kết quả qua email.
- Which language are you writing it in? — Bạn đang viết nó bằng ngôn ngữ nào?
- I'm using Python because it's easy to read. — Tôi dùng Python vì nó dễ đọc.
- Let's use a library instead of writing everything from scratch. — Hãy dùng thư viện thay vì viết mọi thứ từ đầu.
- Run the script with the file name as an argument. — Chạy script với tên tệp làm tham số.
- Do a dry run first so nothing is changed by mistake. — Hãy chạy thử trước để không thay đổi gì do nhầm lẫn.
- Don't hard-code the password in the script. — Đừng viết cứng mật khẩu vào script.
- The script processes 500 files in a few minutes. — Script xử lý 500 tệp trong vài phút.
- Add a comment so others can understand the code. — Hãy thêm chú thích để người khác hiểu mã.
- I've saved the script in the shared folder. — Tôi đã lưu script vào thư mục dùng chung.

**Đặt lịch và theo dõi tác vụ**
- The job is scheduled to run every Friday at 5 p.m. — Tác vụ được đặt lịch chạy vào 5 giờ chiều thứ Sáu hằng tuần.
- Can you set up a trigger for new emails? — Bạn thiết lập điều kiện kích hoạt cho email mới được không?
- The backup runs once a day, usually after midnight. — Việc sao lưu chạy mỗi ngày một lần, thường sau nửa đêm.
- You'll get a notification when the job finishes. — Bạn sẽ nhận được thông báo khi tác vụ kết thúc.
- Check the log file to see whether it ran. — Hãy xem tệp log để biết nó có chạy không.
- The job didn't run last night. — Đêm qua tác vụ không chạy.
- Who is responsible for maintaining this script? — Ai chịu trách nhiệm bảo trì script này?
- Please send me an alert if the job fails. — Làm ơn gửi cảnh báo cho tôi nếu tác vụ lỗi.
- The report is generated automatically and emailed to the team. — Báo cáo được tạo tự động và gửi email cho nhóm.
- Let's turn off the job during the holiday. — Hãy tắt tác vụ trong kỳ nghỉ lễ.

**Xử lý lỗi của script**
- The script failed with a "permission denied" error. — Script lỗi với thông báo "permission denied".
- It timed out after thirty seconds. — Nó hết thời gian chờ sau ba mươi giây.
- The file name has changed, which is why the script broke. — Tên tệp đã đổi, đó là lý do script bị hỏng.
- The script should retry three times before it gives up. — Script nên thử lại ba lần trước khi bỏ cuộc.
- Let's add some error handling so it doesn't stop at the first problem. — Hãy thêm xử lý lỗi để nó không dừng ở vấn đề đầu tiên.
- It worked yesterday, but it doesn't work today. — Hôm qua nó chạy được, nhưng hôm nay thì không.
- I've checked the input data, and it looks fine. — Tôi đã kiểm tra dữ liệu đầu vào và thấy ổn.
- There's no point in running it again until we fix the bug. — Chạy lại cũng vô ích cho đến khi chúng ta sửa lỗi.
- The log says that one row has an empty value. — Log báo có một dòng bị trống giá trị.
- I'll fix it and run it again tonight. — Tôi sẽ sửa và chạy lại tối nay.

**Tự động hóa việc văn phòng**
- I recorded a macro to format the table. — Tôi đã ghi một macro để định dạng bảng.
- The system sends a reminder email automatically. — Hệ thống tự động gửi email nhắc nhở.
- We have our invoices generated from a template. — Hóa đơn của chúng tôi được tạo từ một mẫu có sẵn.
- You can get the data exported every morning. — Bạn có thể cho xuất dữ liệu mỗi sáng.
- The form sends the answers straight to the spreadsheet. — Biểu mẫu gửi câu trả lời thẳng vào bảng tính.
- The bot answers simple questions in the chat. — Bot trả lời các câu hỏi đơn giản trong khung chat.
- New employees get a welcome email as soon as their account is created. — Nhân viên mới nhận email chào mừng ngay khi tài khoản được tạo.
- This tool is used to merge PDF files. — Công cụ này dùng để gộp các tệp PDF.
- It's used for sending reports to clients. — Nó dùng để gửi báo cáo cho khách hàng.
- Once it's set up, you don't have to do anything. — Khi đã thiết lập xong, bạn không phải làm gì nữa.

**Hướng dẫn đồng nghiệp và tài liệu hóa**
- Let me show you how the script works. — Để tôi chỉ bạn cách script hoạt động.
- It's easy to use: just double-click the file. — Nó dễ dùng: chỉ cần bấm đúp vào tệp.
- You only need to change the date in the settings file. — Bạn chỉ cần đổi ngày trong tệp cài đặt.
- I've written a short guide, which you can find in the wiki. — Tôi đã viết một hướng dẫn ngắn, bạn có thể tìm trên wiki.
- If something goes wrong, contact me right away. — Nếu có gì trục trặc, hãy liên hệ tôi ngay.
- It's a good idea to keep a backup copy. — Nên giữ một bản sao lưu.
- I'm afraid I can't give you access to the server. — Tiếc là tôi không thể cấp cho bạn quyền vào máy chủ.
- Can you explain what each step does? — Bạn giải thích từng bước làm gì được không?
- Thanks to this script, we finish the report on the same day. — Nhờ script này, chúng tôi hoàn thành báo cáo ngay trong ngày.
- I'll add the documentation before I go on leave. — Tôi sẽ bổ sung tài liệu trước khi nghỉ phép.

## 3. Ngữ pháp

### a. Câu nhờ làm hộ: have / get + vật + V3 (causative)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have + vật + V3** | We **have** our reports **generated** automatically. | Báo cáo của chúng tôi được tạo tự động (do hệ thống làm). |
| **get + vật + V3** (thân mật hơn) | I'll **get** the script **checked** by Tom. | Tôi sẽ nhờ Tom kiểm tra script. |
| **have + người + V (nguyên mẫu)** | I **had** the IT team **install** the tool. | Tôi nhờ nhóm IT cài công cụ. |
| **get + người + to V** | She **got** me **to write** a macro. | Cô ấy nhờ tôi viết một macro. |
| **Hỏi** | Can I **have** the data **exported** by 9? | Tôi nhờ xuất dữ liệu trước 9 giờ được không? |
| **Phủ định** | We don't **have** our files **backed up** yet. | Tệp của chúng tôi chưa được sao lưu. |

> Cấu trúc này dùng khi **chủ ngữ không tự làm** mà **nhờ người khác / hệ thống làm**. Sau **vật** luôn là **V3** (*exported, checked, installed*). Sau **người** là **V nguyên mẫu** (với *have*) hoặc **to V** (với *get*).

### b. Mệnh đề quan hệ không xác định: , which / , who (thêm thông tin)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **danh từ + , which + mệnh đề** | The script, **which** runs at night, sends the report. | Script, chạy vào ban đêm, sẽ gửi báo cáo. |
| **, who** (nói về người) | Tom, **who** wrote the script, is on leave. | Tom, người viết script, đang nghỉ phép. |
| **, which** (nói về cả câu) | The file name changed, **which** is why it broke. | Tên tệp đã đổi, đó là lý do nó hỏng. |
| **Không được dùng that** | The tool, ~~that~~ **which** we bought, is free. | Công cụ chúng tôi mua miễn phí. |
| **Dùng đủ hai dấu phẩy** | Our server, **which** is old, is slow. | Máy chủ của chúng tôi, vốn đã cũ, chạy chậm. |
| **Xác định (không dấu phẩy) để so sánh** | The script **that** failed is the old one. | Script bị lỗi là script cũ. |

> **Mệnh đề không xác định** chỉ **thêm thông tin phụ** và đặt giữa **dấu phẩy**; bỏ đi câu vẫn đủ nghĩa. **Không dùng that** và **không bỏ** đại từ quan hệ. **, which** còn có thể nói về **cả mệnh đề đứng trước**: *It saves time, **which** makes everyone happy.*

### c. Trật tự tính từ (Order of adjectives)

| Thứ tự | Ví dụ | Nghĩa |
|---|---|---|
| **ý kiến → kích thước → tuổi → màu → nguồn gốc → chất liệu → danh từ** | a **useful small old** tool | một công cụ nhỏ cũ hữu ích |
| **ý kiến + kích thước** | a **great big** spreadsheet | một bảng tính khổng lồ tuyệt vời |
| **tuổi + nguồn gốc** | an **old Japanese** printer | một máy in Nhật cũ |
| **Hai tính từ chỉ ý kiến** | a **simple, reliable** script | một script đơn giản, đáng tin cậy |
| **Tính từ ghép dùng số** | a **ten-minute** task / a **two-page** guide | việc mười phút / hướng dẫn hai trang |
| **Sau linking verb** (không cần xếp thứ tự) | The script is **fast and reliable**. | Script nhanh và đáng tin cậy. |

> Khi có **nhiều tính từ** trước danh từ, thường xếp: **ý kiến → kích thước → tuổi → màu → nguồn gốc → chất liệu**. Trong thực tế chỉ dùng **hai đến ba** tính từ là đủ. Tính từ ghép có số thì **danh từ ở dạng số ít**: *a ten-minute task* (không phải *ten-minutes*).

### d. Công dụng: be used to + V / be used for + V-ing / use ... to + V

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **be used to + V** (bị động, chỉ mục đích) | This tool **is used to merge** PDF files. | Công cụ này dùng để gộp tệp PDF. |
| **be used for + V-ing** | It **is used for sending** reports. | Nó dùng để gửi báo cáo. |
| **use + vật + to + V** | I **use** a macro **to format** tables. | Tôi dùng macro để định dạng bảng. |
| **be used to + V-ing** (quen với) | I'm **used to working** with scripts. | Tôi đã quen làm việc với script. |
| **get used to + V-ing** (dần quen) | You'll **get used to using** the terminal. | Bạn sẽ dần quen dùng terminal. |
| **What is it used for?** | **What is** this button **used for**? | Nút này dùng để làm gì? |

> Hãy phân biệt: **be used to + V** nghĩa là **được dùng để** làm gì; **be used to + V-ing** nghĩa là **đã quen với** việc gì. Hai cấu trúc **giống nhau về hình thức** nên cần nhìn **động từ phía sau** (nguyên mẫu hay V-ing) để hiểu đúng nghĩa.

### e. Cụm đánh giá: It's worth + V-ing / There's no point in + V-ing / It's no use + V-ing

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **It's worth + V-ing** | It's **worth trying** a small script first. | Đáng để thử một script nhỏ trước. |
| **be worth + danh từ** | This tool is **worth the money**. | Công cụ này xứng đáng với số tiền bỏ ra. |
| **There's no point in + V-ing** | There's **no point in running** it again. | Chạy lại cũng vô ích. |
| **It's no use + V-ing** | It's **no use waiting** for the job to finish. | Chờ tác vụ xong cũng vô ích. |
| **It isn't worth + V-ing** | It **isn't worth automating** a one-time task. | Không đáng tự động hóa một việc chỉ làm một lần. |
| **What's the point of + V-ing?** | **What's the point of writing** a script for this? | Viết script cho việc này để làm gì? |

> Sau **worth**, **no point in**, **no use** luôn dùng **V-ing** (không dùng *to V*). Đây là cách nói gọn để **cân nhắc lợi hại** khi đề xuất hoặc phản đối một việc: *It's worth automating weekly tasks, but it isn't worth automating one-time tasks.*

### f. Tránh lặp từ: one / ones / do so / the same / so

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **one / ones** (thay danh từ đếm được) | The old script is slow. Use the new **one**. | Script cũ chậm. Dùng script mới. |
| **which one / which ones** | **Which ones** failed? | Cái nào bị lỗi? |
| **do so** (thay một hành động) | Please update it. You must **do so** today. | Hãy cập nhật nó. Bạn phải làm vậy trong hôm nay. |
| **the same** | I'll do **the same** for the other file. | Tôi sẽ làm tương tự cho tệp kia. |
| **I think so / I hope so / I'm afraid so** | Will it finish tonight? — **I hope so**. | Nó xong tối nay chứ? — Tôi hy vọng vậy. |
| **I don't think so / I hope not** | Is it broken? — **I hope not**. | Nó hỏng à? — Hy vọng là không. |

> Dùng **one / ones** để **không lặp lại danh từ đếm được**: *the new **one**, the red **ones***. Không dùng *one* thay danh từ không đếm được (*data, memory*). Câu trả lời ngắn **I think so / I hope not** là cách tự nhiên để đáp lại mà không lặp cả câu.

## 4. Hội thoại mẫu

**Đề xuất tự động hóa báo cáo hằng tuần:**

> **Hana (Analyst):** Lan, I spend two hours every Monday copying data into the weekly report.
>
> **Lan (Manager):** Two hours? That sounds like a lot.
>
> **Hana:** It is, and it's error-prone. I'd like to propose automating it.
>
> **Lan:** How would that work?
>
> **Hana:** A simple script, which runs every Monday at 7 a.m., reads the data and emails the report to the team.
>
> **Lan:** How long will it take to build?
>
> **Hana:** I can build a proof of concept in two days. It's worth trying before we buy an expensive tool.
>
> **Lan:** Good idea. Go ahead, and show me the result on Friday.

**Script bị lỗi vào ban đêm:**

> **Nam:** The backup job didn't run last night. Do you know why?
>
> **Tom (DevOps):** Let me check the log file. It says "permission denied".
>
> **Nam:** That must be because the password was changed yesterday.
>
> **Tom:** You're right. The password was hard-coded in the script, which is why it broke.
>
> **Nam:** Should we run it again now?
>
> **Tom:** There's no point in running it before we fix the password. I'll store it in a secure vault.
>
> **Nam:** Please send me an alert if it fails again.
>
> **Tom:** Sure. I'll add error handling, and it will retry three times.

**Nhờ đồng nghiệp văn phòng dùng macro:**

> **Mai (Accountant):** Hana, can you show me how the macro works? I'm not used to using them.
>
> **Hana:** Of course. First, open the spreadsheet and click the "Format" button.
>
> **Mai:** What is this button used for?
>
> **Hana:** It's used to format the table and remove empty rows.
>
> **Mai:** That's easy. Do I need to do anything else?
>
> **Hana:** You only need to change the date in the settings. I've written a two-page guide, which is in the wiki.
>
> **Mai:** Thank you. You'll get used to it quickly, too!

**Nhờ nhóm IT thiết lập tác vụ tự động:**

> **Lan:** Tom, could we have the sales data exported every morning?
>
> **Tom:** Sure. Which format do you prefer?
>
> **Lan:** A spreadsheet. The old ones were too big to open.
>
> **Tom:** Then I'll get the job scheduled for 6 a.m. The file will be saved in the shared folder.
>
> **Lan:** Will I get a notification when it finishes?
>
> **Tom:** I think so. I'll set up a trigger to send a short email.
>
> **Lan:** Perfect. Thanks to this, we can start the day with fresh data.

**Quyết định có nên tự động hóa không:**

> **Nam:** Should we automate the invoice check as well?
>
> **Hana:** How often do we do it?
>
> **Nam:** Only once a year, and it takes about an hour.
>
> **Hana:** Then it isn't worth automating. There's no point in spending three days on a one-hour task.
>
> **Nam:** True. What about the daily file renaming?
>
> **Hana:** That's a different story. It's boring, repetitive and takes thirty minutes every day. We should automate that one first.
>
> **Nam:** Agreed. I'll start with a dry run tomorrow.

**Bàn giao script trước khi nghỉ phép:**

> **Tom:** I'm going on leave on Friday, so let me show you how the script works.
>
> **Hana:** Who is responsible for maintaining it while you're away?
>
> **Tom:** You are, but you only need to check the log every morning.
>
> **Hana:** What should I do if it fails?
>
> **Tom:** Run it again with a dry run first. If it fails again, contact Nam, who wrote the first version.
>
> **Hana:** Is the documentation up to date?
>
> **Tom:** I'll add the last steps before I leave. I hope you won't need them!

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. cron job → **tác vụ chạy theo lịch**
2. dry run → **chạy thử, không thay đổi dữ liệu thật**
3. to hard-code → **viết cứng giá trị vào mã**
4. trigger → **điều kiện kích hoạt**
5. error handling → **xử lý lỗi**
6. proof of concept → **bản thử nghiệm chứng minh ý tưởng**

**Bài 2.** Điền have / get và dạng đúng của động từ trong ngoặc:
1. We ___ our reports ___ automatically. (generate) → **have / generated**
2. I'll ___ the script ___ by Tom. (check) → **get / checked**
3. She ___ the IT team ___ the tool. (install – quá khứ) → **had / install**
4. Can I ___ the data ___ by 9 a.m.? (export) → **have / exported**
5. He ___ me ___ a macro. (write – quá khứ, dùng *to*) → **got / to write**
6. We don't ___ our files ___ yet. (back up) → **have / backed up**

**Bài 3.** Nối hai câu thành một bằng mệnh đề quan hệ không xác định (, which / , who):
1. The script runs at night. It sends the report. → **The script, which runs at night, sends the report.**
2. Tom wrote the script. He is on leave. → **Tom, who wrote the script, is on leave.**
3. The file name changed. That's why it broke. → **The file name changed, which is why it broke.**
4. Our server is old. It is slow. → **Our server, which is old, is slow.**
5. The tool is free. We bought it last year. → **The tool, which we bought last year, is free.**
6. The script saves time. This makes everyone happy. → **The script saves time, which makes everyone happy.**

**Bài 4.** Sắp xếp tính từ đúng thứ tự:
1. (small / useful / old) tool → **a useful small old tool**
2. (Japanese / old) printer → **an old Japanese printer**
3. (big / great) spreadsheet → **a great big spreadsheet**
4. (task / minute / ten) → **a ten-minute task**
5. (guide / page / two) → **a two-page guide**
6. (reliable / simple) script → **a simple, reliable script**

**Bài 5.** Chọn đáp án đúng trong ngoặc:
1. This tool is used (to merge / merging) PDF files. → **to merge**
2. It is used (for sending / to sending) reports. → **for sending**
3. I'm used to (work / working) with scripts. → **working**
4. It's worth (to try / trying) a small script first. → **trying**
5. There's no point in (to run / running) it again. → **running**
6. It isn't worth (automating / to automate) a one-time task. → **automating**

**Bài 6.** Điền one / ones / do so / the same / so:
1. The old script is slow. Use the new ___. → **one**
2. Which ___ failed last night? (nhiều cái) → **ones**
3. Please update the password. You must ___ today. → **do so**
4. I'll fix this file, and then do ___ for the next one. → **the same**
5. Will the job finish tonight? — I hope ___. → **so**
6. Is the server broken? — I hope ___. (mong là không) → **not**

**Bài 7.** Viết tự do: bạn muốn đề xuất với quản lý tự động hóa một việc lặp lại ở văn phòng (ví dụ làm báo cáo, đổi tên tệp). Hãy viết 5-6 câu: (1) việc đó là gì và mất bao lâu, (2) bạn muốn đề xuất gì (dùng *worth* hoặc *no point in*), (3) lợi ích, (4) bạn cần gì từ quản lý.
→ **Mẫu:** I spend two hours every Monday creating the weekly report by hand, and it's error-prone. I'd like to propose automating it with a simple script, which runs every Monday morning. It's worth trying before we buy an expensive tool, because there's no point in wasting two hours every week. It will save us about eight hours a month, which means more time for analysis. I can build a proof of concept in two days. Could I have the IT team give me access to the data folder?
