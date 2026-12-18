# Bài 258: Quản trị máy chủ Linux và dòng lệnh (Linux Server Administration and the Command Line)

> Ở **Bài 241** bạn đã xử lý sự cố mạng và máy chủ. Bài này đi vào **công việc hằng ngày của quản trị viên**: đăng nhập máy chủ, cấp quyền, đọc log, quản lý dịch vụ, đặt lịch tác vụ, cập nhật hệ thống và hướng dẫn đồng nghiệp gõ lệnh bằng tiếng Anh.

## 1. Từ vựng

### Máy chủ và dòng lệnh (servers and the command line)

| Tiếng Anh | Nghĩa |
|---|---|
| **command line / terminal** | dòng lệnh / cửa sổ terminal |
| **command** | lệnh |
| **to run a command** | chạy một lệnh |
| **shell script** | tập lệnh shell |
| **to log in / to log out** | đăng nhập / đăng xuất |
| **SSH (to SSH into a server)** | kết nối từ xa an toàn vào máy chủ |
| **root / admin account** | tài khoản quản trị tối cao |
| **sudo (superuser do)** | chạy lệnh với quyền quản trị |
| **directory / folder** | thư mục |
| **file path** | đường dẫn tệp |
| **to copy / to move / to delete** | sao chép / di chuyển / xóa |
| **to edit a file** | chỉnh sửa tệp |
| **environment variable** | biến môi trường |
| **package** | gói phần mềm |
| **to install / to uninstall** | cài đặt / gỡ cài đặt |
| **to update / to upgrade** | cập nhật / nâng cấp |

### Quyền, tiến trình và tài nguyên (permissions, processes and resources)

| Tiếng Anh | Nghĩa |
|---|---|
| **user / group** | người dùng / nhóm |
| **permission** | quyền truy cập |
| **to grant / to revoke access** | cấp / thu hồi quyền |
| **read-only** | chỉ đọc |
| **owner** | chủ sở hữu |
| **process** | tiến trình |
| **service** | dịch vụ |
| **to start / to stop / to restart** | khởi động / dừng / khởi động lại |
| **to kill a process** | tắt cưỡng bức một tiến trình |
| **log file** | tệp nhật ký |
| **disk space** | dung lượng ổ đĩa |
| **memory (RAM) usage** | mức dùng bộ nhớ |
| **CPU load** | tải CPU |
| **cron job / scheduled task** | tác vụ đặt lịch |
| **patch** | bản vá lỗi |
| **reboot** | khởi động lại máy |

## 2. Mẫu câu

**Đăng nhập và xin quyền truy cập**
- Can you give me access to the production server? — Bạn cấp cho tôi quyền vào máy chủ production được không?
- I can't SSH into the server. — Tôi không SSH vào máy chủ được.
- It says "Permission denied". — Nó báo "Permission denied" (bị từ chối quyền).
- I need sudo access to install this package. — Tôi cần quyền sudo để cài gói này.
- Which account should I use to log in? — Tôi nên dùng tài khoản nào để đăng nhập?
- Please add my public key to the server. — Vui lòng thêm khóa công khai của tôi vào máy chủ.
- My access was revoked by mistake. — Quyền truy cập của tôi bị thu hồi nhầm.
- Could you add me to the developers group? — Bạn thêm tôi vào nhóm developers được không?
- I only need read-only access to the logs. — Tôi chỉ cần quyền chỉ đọc với các log.
- Access will expire after seven days. — Quyền truy cập sẽ hết hạn sau bảy ngày.

**Hướng dẫn đồng nghiệp gõ lệnh**
- Open the terminal and connect to the server. — Mở terminal và kết nối vào máy chủ.
- Go to the project folder first. — Trước hết hãy vào thư mục dự án.
- Type the command exactly as it is written. — Gõ lệnh đúng như nó được viết.
- Don't forget to add sudo at the beginning. — Đừng quên thêm sudo ở đầu lệnh.
- Press Enter to run the command. — Nhấn Enter để chạy lệnh.
- Wait until the process finishes. — Đợi đến khi tiến trình kết thúc.
- Copy the file to the backup directory. — Sao chép tệp vào thư mục sao lưu.
- Be careful with the delete command. — Hãy cẩn thận với lệnh xóa.
- Never run unknown scripts on a production server. — Đừng bao giờ chạy tập lệnh lạ trên máy chủ production.
- Use the up arrow key to see your previous command. — Dùng phím mũi tên lên để xem lệnh trước đó.

**Kiểm tra tài nguyên và tìm nguyên nhân**
- Let me check the disk space. — Để tôi kiểm tra dung lượng ổ đĩa.
- The disk is 95 percent full. — Ổ đĩa đã đầy 95%.
- The CPU load is very high right now. — Tải CPU hiện đang rất cao.
- Which process is using the most memory? — Tiến trình nào dùng nhiều bộ nhớ nhất?
- The server is running out of memory. — Máy chủ sắp hết bộ nhớ.
- Let's look at the log file for errors. — Hãy xem tệp log để tìm lỗi.
- I found an error message at 2:15 a.m. — Tôi tìm thấy thông báo lỗi lúc 2:15 sáng.
- The log shows that the database connection failed. — Log cho thấy kết nối cơ sở dữ liệu thất bại.
- The old log files are taking up a lot of space. — Các tệp log cũ đang chiếm nhiều dung lượng.
- It's been running slowly since yesterday. — Nó chạy chậm từ hôm qua.

**Quản lý dịch vụ và tiến trình**
- Is the web service running? — Dịch vụ web đang chạy không?
- I'll restart the service now. — Tôi sẽ khởi động lại dịch vụ ngay.
- The service failed to start. — Dịch vụ không khởi động được.
- Please stop the service before the update. — Vui lòng dừng dịch vụ trước khi cập nhật.
- One process is not responding, so I killed it. — Một tiến trình không phản hồi nên tôi đã tắt nó.
- The service is set to start automatically after a reboot. — Dịch vụ được cài tự khởi động sau khi khởi động lại máy.
- Check the status of the service again. — Kiểm tra lại trạng thái dịch vụ.
- The service is back up and running. — Dịch vụ đã hoạt động lại bình thường.
- Restarting the service won't affect the users. — Khởi động lại dịch vụ sẽ không ảnh hưởng người dùng.
- It might take a minute to come back online. — Có thể mất một phút để hoạt động trở lại.

**Cài đặt, cập nhật và vá lỗi**
- I'm going to install the latest security patch. — Tôi sắp cài bản vá bảo mật mới nhất.
- The server needs to be updated this weekend. — Máy chủ cần được cập nhật vào cuối tuần này.
- Have you installed the required packages? — Bạn đã cài các gói cần thiết chưa?
- The installation failed because of a missing package. — Cài đặt thất bại vì thiếu một gói.
- We must reboot the server after the update. — Chúng ta phải khởi động lại máy chủ sau khi cập nhật.
- Let's test the patch on the staging server first. — Hãy thử bản vá trên máy chủ staging trước.
- Always make a backup before you upgrade. — Luôn sao lưu trước khi nâng cấp.
- The update was installed successfully. — Bản cập nhật đã được cài thành công.
- If the update fails, we'll roll back to the previous version. — Nếu cập nhật thất bại, ta sẽ quay lại phiên bản trước.
- Which version of Ubuntu are you running? — Bạn đang chạy phiên bản Ubuntu nào?

**Đặt lịch tác vụ và tự động hóa**
- I wrote a script to automate the backup. — Tôi đã viết một tập lệnh để tự động sao lưu.
- The script runs every night at midnight. — Tập lệnh chạy mỗi đêm lúc nửa đêm.
- Let's set up a cron job for the cleanup task. — Hãy đặt một cron job cho việc dọn dẹp.
- The scheduled task didn't run last night. — Tác vụ đặt lịch không chạy đêm qua.
- Can you send me an alert if the script fails? — Bạn gửi cho tôi cảnh báo nếu tập lệnh lỗi được không?
- The output is saved to a log file. — Kết quả đầu ra được lưu vào tệp log.
- Automation saves us a lot of time. — Tự động hóa giúp chúng ta tiết kiệm nhiều thời gian.
- I'll add comments so that others can understand the script. — Tôi sẽ thêm chú thích để người khác hiểu được tập lệnh.
- Please don't change the schedule without telling me. — Vui lòng đừng đổi lịch mà không báo tôi.
- The script needs permission to run. — Tập lệnh cần được cấp quyền để chạy.

**Báo cáo tình trạng và bàn giao cho đồng nghiệp**
- I've fixed the problem with the disk space. — Tôi đã xử lý vấn đề dung lượng ổ đĩa.
- I deleted the old logs and freed up 20 GB. — Tôi đã xóa log cũ và giải phóng 20 GB.
- The server has been restarted and is working normally. — Máy chủ đã được khởi động lại và hoạt động bình thường.
- I haven't found the root cause yet. — Tôi chưa tìm ra nguyên nhân gốc.
- I'll keep monitoring it for the next hour. — Tôi sẽ tiếp tục theo dõi trong một giờ tới.
- I've documented the steps in the wiki. — Tôi đã ghi lại các bước trong wiki.
- Here is the command I used to fix it. — Đây là lệnh tôi đã dùng để sửa.
- Please let me know if you see the error again. — Nếu bạn thấy lỗi lại, hãy báo tôi.
- Nothing has changed since the last update. — Không có gì thay đổi kể từ lần cập nhật cuối.
- Can you review my script before I run it? — Bạn xem lại tập lệnh của tôi trước khi tôi chạy được không?

**Cảnh báo an toàn khi làm việc trên máy chủ**
- Please double-check the command before you press Enter. — Hãy kiểm tra kỹ lệnh trước khi nhấn Enter.
- You shouldn't work as root unless it's necessary. — Bạn không nên làm việc bằng root nếu không cần thiết.
- This command cannot be undone. — Lệnh này không thể hoàn tác.
- Make sure you're on the right server. — Hãy chắc là bạn đang ở đúng máy chủ.
- Don't share your password or private key with anyone. — Đừng chia sẻ mật khẩu hay khóa riêng với ai.
- All actions on the server are recorded. — Mọi thao tác trên máy chủ đều được ghi lại.
- If you're not sure, ask before you run it. — Nếu không chắc, hãy hỏi trước khi chạy.
- Only authorized users are allowed to change the settings. — Chỉ người dùng được ủy quyền mới được đổi cài đặt.

## 3. Ngữ pháp

### a. Câu mệnh lệnh để hướng dẫn từng bước

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **V nguyên mẫu** (làm đi) | **Open** the terminal. | Mở terminal. |
| **Don't** + V (đừng) | **Don't delete** this folder. | Đừng xóa thư mục này. |
| **Please** + V (lịch sự) | **Please restart** the service. | Vui lòng khởi động lại dịch vụ. |
| **Always / Never** + V | **Always back up** before you upgrade. | Luôn sao lưu trước khi nâng cấp. |
| **Make sure (that)** + mệnh đề | **Make sure** you're on the right server. | Hãy chắc là bạn đang ở đúng máy chủ. |
| **Be careful with / when** | **Be careful when** you use sudo. | Hãy cẩn thận khi dùng sudo. |

> Câu mệnh lệnh **không có chủ ngữ**. Hướng dẫn trực tiếp cho đồng nghiệp có thể nghe hơi cộc, nên thêm **please** hoặc đổi thành *You can ... / You should ... / Could you ...?*.

### b. Từ nối trình tự: First, Then, After that, Finally

| Từ nối | Ví dụ | Nghĩa |
|---|---|---|
| **First,** | **First,** log in to the server. | Trước tiên, đăng nhập vào máy chủ. |
| **Then / Next,** | **Then,** open the config file. | Sau đó, mở tệp cấu hình. |
| **After that,** | **After that,** restart the service. | Sau đó nữa, khởi động lại dịch vụ. |
| **Before** + V-ing / mệnh đề | **Before updating**, make a backup. | Trước khi cập nhật, hãy sao lưu. |
| **Once / As soon as** | **Once** the update finishes, reboot. | Khi cập nhật xong, hãy khởi động lại. |
| **Finally,** | **Finally,** check the status. | Cuối cùng, kiểm tra trạng thái. |

> Sau **before / after / once**, nếu nói về tương lai hoặc hướng dẫn, vẫn dùng **hiện tại đơn**: *Once the update **finishes**, ...* (không dùng *will finish*).

### c. Động từ khuyết thiếu cho quyền hạn: can / must / should / need to / be allowed to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **can / can't** | You **can** read the logs, but you **can't** edit them. | Bạn đọc được log nhưng không sửa được. |
| **must** (bắt buộc) | You **must** use a strong password. | Bạn bắt buộc dùng mật khẩu mạnh. |
| **mustn't** (cấm) | You **mustn't** share your key. | Bạn không được chia sẻ khóa. |
| **should / shouldn't** (nên) | You **should** test it first. | Bạn nên thử trước. |
| **need to / don't need to** | You **don't need to** reboot. | Bạn không cần khởi động lại. |
| **be allowed to / be authorized to** | Only admins **are allowed to** delete users. | Chỉ quản trị viên được xóa người dùng. |

> **mustn't** là *cấm*, còn **don't need to** là *không cần* (được phép làm nhưng không bắt buộc). Hai cụm này **không** giống nhau.

### d. Hiện tại hoàn thành để báo trạng thái: I've fixed / I haven't found ... yet

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have/has + V3** (kết quả hiện tại) | I**'ve restarted** the service. | Tôi đã khởi động lại dịch vụ. |
| **haven't + V3 + yet** | I **haven't found** the cause **yet**. | Tôi chưa tìm ra nguyên nhân. |
| **already** | The patch **has already been installed**. | Bản vá đã được cài rồi. |
| **just** | We've **just** updated the system. | Chúng tôi vừa cập nhật hệ thống. |
| **since + mốc / for + khoảng** | It's been slow **since** Monday. | Nó chậm từ thứ Hai. |
| **Have you ... yet?** | **Have you checked** the logs **yet**? | Bạn đã kiểm tra log chưa? |

> Hiện tại hoàn thành nhấn mạnh **kết quả bây giờ** (server đang chạy lại). Khi nêu **thời điểm xác định** (at 2 a.m., yesterday) thì dùng **quá khứ đơn**: *I restarted it at 2 a.m.*

### e. Câu bị động trong báo cáo hệ thống

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **is/are + V3** (hiện tại) | Logs **are saved** every day. | Log được lưu mỗi ngày. |
| **was/were + V3** (quá khứ) | The server **was restarted** at 2 a.m. | Máy chủ được khởi động lại lúc 2 giờ sáng. |
| **has/have been + V3** | The patch **has been installed**. | Bản vá đã được cài. |
| **will be + V3** | The system **will be updated** tonight. | Hệ thống sẽ được cập nhật tối nay. |
| **needs to be + V3** | The disk **needs to be cleaned**. | Ổ đĩa cần được dọn dẹp. |
| **by + người/công cụ** | The script **is run by** cron. | Tập lệnh được chạy bởi cron. |

> Dùng bị động khi **việc được làm** quan trọng hơn **người làm**. Chỉ thêm **by ...** khi cần nói rõ ai/cái gì thực hiện.

### f. Câu điều kiện loại 0 và loại 1 cho quy trình và dự báo

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **If + hiện tại, hiện tại** (luôn đúng) | **If** the disk **is** full, the server **stops** writing logs. | Nếu ổ đĩa đầy, máy chủ ngừng ghi log. |
| **If + hiện tại, will + V** (có thể xảy ra) | **If** the update **fails**, we **will roll back**. | Nếu cập nhật lỗi, ta sẽ quay lại bản cũ. |
| **If + hiện tại, mệnh lệnh** | **If** you see an error, **tell** me. | Nếu thấy lỗi, hãy báo tôi. |
| **Unless** + hiện tại (nếu không) | **Unless** you restart, the change **won't** apply. | Nếu không khởi động lại, thay đổi sẽ không có hiệu lực. |
| **as long as** (miễn là) | It's fine **as long as** you have a backup. | Không sao miễn là bạn có bản sao lưu. |
| **in case** (phòng khi) | Make a backup **in case** something goes wrong. | Hãy sao lưu phòng khi có sự cố. |

> Trong mệnh đề **if / unless / in case**, **không** dùng *will*: *If it **fails**, ...* (không phải *If it will fail*).

### g. Mô tả lỗi: It says / It shows / failed to / couldn't

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **It says / shows ...** | It **says** "Connection refused". | Nó báo "Connection refused". |
| **failed to** + V | The service **failed to start**. | Dịch vụ khởi động thất bại. |
| **couldn't / can't** + V | I **can't connect** to the database. | Tôi không kết nối được cơ sở dữ liệu. |
| **There is / There are** | **There is** an error in line 12. | Có một lỗi ở dòng 12. |
| **because of** + danh từ | It failed **because of** a missing file. | Nó lỗi do thiếu tệp. |
| **because** + mệnh đề | It failed **because** the disk was full. | Nó lỗi vì ổ đĩa đầy. |
| **as a result / so** | The disk was full, **so** the backup stopped. | Ổ đĩa đầy nên sao lưu dừng lại. |

> **because of** + *danh từ / cụm danh từ*; **because** + *mệnh đề (S + V)*. Khi gửi lỗi cho người khác, hãy **dán nguyên văn thông báo lỗi** trong dấu ngoặc kép.

### h. Hỏi xin giúp đỡ và xin phép lịch sự

| Mục đích | Mẫu câu | Nghĩa |
|---|---|---|
| **Xin giúp** | **Could you** take a look at this error? | Bạn xem giúp lỗi này được không? |
| **Xin phép** | **Is it OK if I** restart the server now? | Tôi khởi động lại máy chủ bây giờ có được không? |
| **Hỏi ý kiến** | **Do you mind if I** run the script? | Bạn có phiền nếu tôi chạy tập lệnh không? |
| **Nhờ vả nhẹ** | **I was wondering if you could** give me access. | Tôi muốn hỏi liệu bạn có thể cấp quyền cho tôi không. |
| **Nhận lời** | **Sure, go ahead.** | Được, cứ làm đi. |
| **Từ chối khéo** | **I'd rather you wait** until tonight. | Tôi muốn bạn đợi đến tối nay hơn. |

> Trả lời **Do you mind if I ...?** — *Not at all* / *Go ahead* nghĩa là **đồng ý** (không phiền); *I'm afraid I do* nghĩa là **không đồng ý**.

## 4. Hội thoại mẫu

**Xin quyền truy cập:**

> **Nam (Developer):** Hi Tom, I can't SSH into the staging server. It says "Permission denied".
>
> **Tom (SysAdmin):** Let me check. Did you send me your public key?
>
> **Nam:** Not yet. I'll send it now.
>
> **Tom:** Thanks. I've added it, and I've put you in the developers group. Try again.
>
> **Nam:** It works! Could I also have read-only access to the production logs?
>
> **Tom:** Sure, but the access will expire after seven days.

**Máy chủ chạy chậm, kiểm tra tài nguyên:**

> **Tom:** The website has been running slowly since yesterday. Let's check the server.
>
> **Nam:** First, I'll look at the disk space. It's 95 percent full!
>
> **Tom:** That's probably the problem. If the disk is full, the application can't write logs.
>
> **Nam:** The old log files are taking up a lot of space. Is it OK if I delete them?
>
> **Tom:** Make a backup first, then delete the files older than 30 days.
>
> **Nam:** Done. I've freed up 20 GB, and the site is faster now.

**Hướng dẫn đồng nghiệp mới chạy lệnh:**

> **Tom:** I'll walk you through the update. First, log in to the server and go to the project folder.
>
> **Hana (Junior):** Okay, I'm in the folder. What should I do next?
>
> **Tom:** Type the command exactly as it's written. Don't forget to add sudo at the beginning.
>
> **Hana:** Should I press Enter now?
>
> **Tom:** Please double-check the command first. This one can't be undone. Once it finishes, restart the service.
>
> **Hana:** Understood. Do you mind if I take notes?
>
> **Tom:** Not at all. Good idea.

**Dịch vụ không khởi động được:**

> **Hana:** The web service failed to start after the update.
>
> **Tom:** What does the log say?
>
> **Hana:** It says "Port 80 is already in use".
>
> **Tom:** Another process is using the port. Which process is it?
>
> **Hana:** It's an old process. It's not responding, so I'd like to kill it.
>
> **Tom:** Go ahead, then start the service again.
>
> **Hana:** The service is back up and running. Thanks!

**Tự động hóa sao lưu bằng cron:**

> **Nam:** I wrote a script to automate the backup. Can you review it before I run it?
>
> **Tom:** Sure. Please add comments so that others can understand it.
>
> **Nam:** Good point. Should I set up a cron job for it?
>
> **Tom:** Yes, run it every night at midnight. Can the script send us an alert if it fails?
>
> **Nam:** Yes. The output is saved to a log file, and I'll add an email alert.
>
> **Tom:** Great. Unless we test it first, we won't know if it works.

**Cập nhật bản vá và báo cáo:**

> **Tom:** The security patch needs to be installed this weekend. Have you tested it on staging yet?
>
> **Hana:** Yes, I tested it yesterday. The update was installed successfully.
>
> **Tom:** Good. We must reboot the server after the update, and we'll roll back if anything fails.
>
> **Hana:** I've documented the steps in the wiki. I'll keep monitoring the server for an hour afterwards.
>
> **Tom:** Perfect. Please let me know if you see any errors.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. permission → **quyền truy cập**
2. to revoke access → **thu hồi quyền**
3. log file → **tệp nhật ký**
4. cron job → **tác vụ đặt lịch**
5. patch → **bản vá lỗi**
6. to kill a process → **tắt cưỡng bức một tiến trình**

**Bài 2.** Chia động từ đúng (hiện tại đơn hoặc will) trong câu điều kiện / từ nối:
1. If the update ___ (fail), we will roll back. → **fails**
2. Once the update ___ (finish), reboot the server. → **finishes**
3. If the disk is full, the server ___ (stop) writing logs. → **stops**
4. Make a backup in case something ___ (go) wrong. → **goes**
5. Unless you restart, the change ___ (not apply). → **won't apply**
6. If you ___ (see) an error, tell me. → **see**

**Bài 3.** Chọn must / mustn't / should / don't need to:
1. You ___ share your private key with anyone. (cấm) → **mustn't**
2. You ___ test the patch on staging first. (nên) → **should**
3. You ___ reboot. The system will do it automatically. (không cần) → **don't need to**
4. You ___ use a strong password. (bắt buộc) → **must**
5. You ___ work as root unless it's necessary. (không nên) → **shouldn't**
6. Only admins ___ delete users. (được phép) → **are allowed to / can**

**Bài 4.** Điền have/has + V3 hoặc was/were + V3 (bị động) cho đúng:
1. The server ___ (restart) at 2 a.m. last night. → **was restarted**
2. The patch ___ (install) already. → **has already been installed**
3. The system ___ (update) tonight. → **will be updated**
4. Logs ___ (save) every day. → **are saved**
5. I ___ (not find) the root cause yet. → **haven't found**
6. The disk ___ (need) to be cleaned. → **needs** (needs to be cleaned)

**Bài 5.** Điền because / because of / so:
1. The installation failed ___ a missing package. → **because of**
2. The backup stopped ___ the disk was full. → **because**
3. The disk was full, ___ the backup stopped. → **so**
4. It failed ___ the server ran out of memory. → **because**
5. The script didn't run ___ a permission problem. → **because of**
6. The service crashed, ___ we restarted it. → **so**

**Bài 6.** Viết tự do: bạn là quản trị viên và đồng nghiệp mới hỏi cách cập nhật máy chủ. Hãy viết 5-6 câu: (1) hướng dẫn các bước (First, Then, Finally), (2) một lời cảnh báo an toàn, (3) một câu điều kiện về việc cập nhật thất bại.
→ **Mẫu:** First, log in to the server and make a backup. Then, run the update command with sudo. Once the update finishes, restart the service. Finally, check the status of the service. Please double-check the command before you press Enter because it can't be undone. If the update fails, we'll roll back to the previous version.

