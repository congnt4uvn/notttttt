# Bài 231: Sao lưu và khôi phục dữ liệu (Data Backup and Recovery)

## 1. Từ vựng

### Sao lưu

| Tiếng Anh | Nghĩa |
|---|---|
| **backup** | bản sao lưu; việc sao lưu |
| **restore** | khôi phục (từ bản sao lưu) |
| **recovery** | sự phục hồi |
| **data loss** | mất dữ liệu |
| **full backup** | sao lưu toàn bộ |
| **incremental backup** | sao lưu phần thay đổi so với lần trước |
| **snapshot** | ảnh chụp trạng thái hệ thống tại một thời điểm |
| **retention period** | thời gian lưu giữ bản sao lưu |
| **off-site backup** | sao lưu ở nơi khác (ngoài công ty) |
| **storage** | dung lượng/kho lưu trữ |
| **archive** | lưu trữ lâu dài |
| **schedule** | lịch chạy tự động |

### Khôi phục sau sự cố

| Tiếng Anh | Nghĩa |
|---|---|
| **disaster recovery plan** | kế hoạch khôi phục sau thảm họa |
| **RTO (Recovery Time Objective)** | thời gian tối đa chấp nhận được để khôi phục |
| **RPO (Recovery Point Objective)** | lượng dữ liệu tối đa chấp nhận mất (tính theo thời gian) |
| **downtime** | thời gian hệ thống ngừng hoạt động |
| **corrupted** | bị hỏng (dữ liệu) |
| **ransomware** | mã độc tống tiền |
| **encryption** | mã hóa |
| **integrity check** | kiểm tra tính toàn vẹn |
| **failover** | tự chuyển sang hệ thống dự phòng |
| **redundancy** | sự dự phòng (có bản thừa) |
| **point-in-time recovery** | khôi phục về một thời điểm cụ thể |
| **drill** | diễn tập |

### Động từ thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **to back up** | sao lưu (động từ, viết rời) |
| **to restore** | khôi phục |
| **to overwrite** | ghi đè |
| **to recover** | lấy lại, phục hồi |
| **to replicate** | sao chép/đồng bộ sang nơi khác |
| **to verify** | xác minh |
| **to compress** | nén |
| **to encrypt** | mã hóa |
| **to delete accidentally** | vô tình xóa |
| **to test** | thử nghiệm |
| **to store** | lưu trữ |
| **to rotate** | xoay vòng (bản sao lưu cũ/mới) |

## 2. Mẫu câu

**Hỏi và giải thích về sao lưu**
- When was the last backup? — Lần sao lưu gần nhất là khi nào?
- How often do we back up the database? — Chúng ta sao lưu cơ sở dữ liệu bao lâu một lần?
- We back up the server every night at 2 a.m. — Chúng tôi sao lưu máy chủ mỗi đêm lúc 2 giờ sáng.
- We run a full backup once a week and incremental backups every day. — Chúng tôi sao lưu toàn bộ mỗi tuần một lần và sao lưu phần thay đổi hằng ngày.
- Where are the backups stored? — Các bản sao lưu được lưu ở đâu?
- They are stored in the cloud and in another office. — Chúng được lưu trên đám mây và ở một văn phòng khác.
- How long do we keep old backups? — Chúng ta giữ các bản sao lưu cũ trong bao lâu?
- We keep daily backups for 30 days. — Chúng tôi giữ bản sao lưu hằng ngày trong 30 ngày.
- Are the backups encrypted? — Các bản sao lưu có được mã hóa không?
- How much storage do we have left? — Chúng ta còn bao nhiêu dung lượng?

**Khi mất dữ liệu**
- I deleted an important file by mistake. — Tôi lỡ xóa một tệp quan trọng.
- Can you restore the file I deleted yesterday? — Bạn khôi phục giúp tôi tệp tôi xóa hôm qua được không?
- The folder disappeared from the shared drive. — Thư mục biến mất khỏi ổ chung.
- My laptop crashed and I lost all my work. — Laptop của tôi bị sập và tôi mất hết công việc.
- The database is corrupted. — Cơ sở dữ liệu bị hỏng.
- Someone overwrote the report with an old version. — Ai đó đã ghi đè báo cáo bằng bản cũ.
- Our files were encrypted by ransomware. — Các tệp của chúng tôi bị mã độc tống tiền mã hóa.
- Please don't turn off the computer until we check it. — Vui lòng đừng tắt máy cho đến khi chúng tôi kiểm tra.
- Which version of the file do you need? — Bạn cần phiên bản nào của tệp?
- I need the version from last Friday afternoon. — Tôi cần phiên bản chiều thứ Sáu tuần trước.

**Báo cáo tiến độ khôi phục**
- We have started restoring the data. — Chúng tôi đã bắt đầu khôi phục dữ liệu.
- The restore will take about two hours. — Việc khôi phục sẽ mất khoảng hai giờ.
- The restore is 60% complete. — Việc khôi phục đã xong 60%.
- We were able to recover most of the files. — Chúng tôi đã khôi phục được phần lớn tệp.
- Unfortunately, the last two hours of data were lost. — Rất tiếc, dữ liệu hai giờ cuối đã bị mất.
- The system is back online. — Hệ thống đã hoạt động trở lại.
- Please check that your files are complete. — Vui lòng kiểm tra xem tệp của bạn có đầy đủ không.
- Let us know if anything is missing. — Hãy báo cho chúng tôi nếu thiếu gì.
- We will send a full report after the recovery. — Chúng tôi sẽ gửi báo cáo đầy đủ sau khi khôi phục.

**Kiểm tra và cải thiện quy trình**
- When did we last test a restore? — Lần cuối chúng ta thử khôi phục là khi nào?
- A backup is useless if it can't be restored. — Bản sao lưu vô dụng nếu không khôi phục được.
- We should run a recovery drill every quarter. — Chúng ta nên diễn tập khôi phục mỗi quý.
- Let's follow the 3-2-1 rule: three copies, two types of media, one off-site. — Hãy theo quy tắc 3-2-1: ba bản, hai loại phương tiện, một bản ở nơi khác.
- What is our RTO for the payment system? — RTO của hệ thống thanh toán là bao lâu?
- We can't lose more than 15 minutes of data. — Chúng ta không thể mất quá 15 phút dữ liệu.
- The backup job failed last night. — Tác vụ sao lưu đã thất bại đêm qua.
- I'll check the logs and rerun it. — Tôi sẽ kiểm tra nhật ký và chạy lại.
- We need to add an alert for failed backups. — Chúng ta cần thêm cảnh báo cho sao lưu thất bại.
- Please update the disaster recovery plan. — Vui lòng cập nhật kế hoạch khôi phục sau thảm họa.

**Hướng dẫn nhân viên văn phòng**
- Save your files on the shared drive, not on your desktop. — Hãy lưu tệp lên ổ chung, đừng lưu ở màn hình nền.
- Files on your local disk are not backed up. — Tệp trên ổ cục bộ không được sao lưu.
- Don't forget to save your work before you leave. — Đừng quên lưu công việc trước khi ra về.
- Remember to close the file before the backup starts. — Nhớ đóng tệp trước khi sao lưu bắt đầu.
- Contact IT as soon as you notice a problem. — Hãy liên hệ IT ngay khi bạn thấy có vấn đề.
- Never open attachments from unknown senders. — Không bao giờ mở tệp đính kèm từ người lạ.

## 3. Ngữ pháp

### a. Mệnh đề quan hệ xác định: who / which / that

Dùng để nói rõ **người hoặc vật nào** đang được nhắc đến.

| Từ | Dùng cho | Ví dụ | Nghĩa |
|---|---|---|---|
| **who** | người | The engineer **who** manages backups is on leave. | Kỹ sư quản lý sao lưu đang nghỉ phép. |
| **which** | vật | The server **which** stores the backups is full. | Máy chủ lưu các bản sao lưu đã đầy. |
| **that** | người hoặc vật | The file **that** I deleted was important. | Tệp mà tôi xóa rất quan trọng. |
| **where** | nơi chốn | This is the room **where** the servers are kept. | Đây là phòng đặt các máy chủ. |

> Khi **who / which / that** là **tân ngữ**, có thể bỏ: The file (**that**) I deleted was important.
> Khi là **chủ ngữ** thì **không** được bỏ: The tool **that** runs backups is old.
> Không dùng dấu phẩy với mệnh đề xác định. Khác với mệnh đề không xác định ở bài 216.

### b. remember / forget / stop / try + V-ing hay to V

| Cấu trúc | Nghĩa | Ví dụ | Nghĩa |
|---|---|---|---|
| **remember to V** | nhớ phải làm | **Remember to save** your file. | Nhớ lưu tệp. |
| **remember V-ing** | nhớ đã làm | I **remember saving** it. | Tôi nhớ là đã lưu rồi. |
| **forget to V** | quên không làm | I **forgot to back up** my laptop. | Tôi quên sao lưu laptop. |
| **forget V-ing** | quên chuyện đã làm | I'll never **forget losing** that data. | Tôi sẽ không quên chuyện mất dữ liệu đó. |
| **stop to V** | dừng lại để làm | He **stopped to check** the log. | Anh ấy dừng lại để xem nhật ký. |
| **stop V-ing** | ngừng hẳn việc | The job **stopped running**. | Tác vụ đã ngừng chạy. |
| **try to V** | cố gắng | I **tried to restore** the file. | Tôi cố khôi phục tệp. |
| **try V-ing** | thử xem sao | **Try restarting** the computer. | Thử khởi động lại máy xem sao. |

> Mẹo: **to V** = việc **sắp/cần** làm; **V-ing** = việc **đã** xảy ra hoặc đang diễn ra.

### c. have to / don't have to / must / mustn't

| Cấu trúc | Nghĩa | Ví dụ | Nghĩa |
|---|---|---|---|
| **have to / must** | bắt buộc | All staff **have to** use the shared drive. | Mọi nhân viên bắt buộc dùng ổ chung. |
| **don't have to** | **không cần** (không bắt buộc) | You **don't have to** back up files on the shared drive. | Bạn không cần sao lưu tệp trên ổ chung. |
| **must not / mustn't** | **cấm** | You **mustn't** share your password. | Bạn không được chia sẻ mật khẩu. |
| **had to** | đã phải (quá khứ) | We **had to** restore the whole database. | Chúng tôi đã phải khôi phục toàn bộ cơ sở dữ liệu. |
| **will have to** | sẽ phải | We **will have to** buy more storage. | Chúng tôi sẽ phải mua thêm dung lượng. |

> Chú ý: **don't have to** (không cần) khác hẳn **mustn't** (cấm).
> **must** chỉ dùng hiện tại/tương lai; quá khứ dùng **had to**.
> Câu hỏi: **Do** I **have to** call IT? / **Did** you **have to** restore it?

### d. Hỏi và nói về tần suất, thời lượng

| Câu hỏi | Trả lời | Nghĩa |
|---|---|---|
| **How often** ...? | **Every** night. / **Once a** week. / **Twice a** day. | Bao lâu một lần? Mỗi đêm. / Một lần một tuần. / Hai lần một ngày. |
| **How long** ...? | **For** 30 days. / **Until** Friday. | Trong bao lâu? Trong 30 ngày. / Đến thứ Sáu. |
| **How much** ...? (không đếm được) | **A lot of** storage. | Bao nhiêu? Rất nhiều dung lượng. |
| **How many** ...? (đếm được) | **Three** copies. | Bao nhiêu? Ba bản. |
| **When** ...? | **At** 2 a.m. / **On** Sundays. | Khi nào? Lúc 2 giờ sáng. / Vào các Chủ nhật. |

| Trạng từ tần suất | Nghĩa | Ví dụ |
|---|---|---|
| **always** | luôn luôn | Backups **always** run at night. |
| **usually** | thường | We **usually** keep copies for 30 days. |
| **sometimes** | thỉnh thoảng | Jobs **sometimes** fail. |
| **rarely / hardly ever** | hiếm khi | We **rarely** lose data. |
| **never** | không bao giờ | Never store passwords in plain text. |

> Trạng từ tần suất đứng **trước động từ thường**, **sau to be**: We **usually** test it. / It **is always** encrypted.
> Cụm **every / once a / twice a** thường đứng **cuối câu**.

## 4. Hội thoại mẫu

> **Lan (accountant):** Hi Minh, I need some help. I deleted the folder that contains this month's invoices.
>
> **Minh (IT support):** Don't worry. When did you delete it?
>
> **Lan:** About an hour ago. I think it was around 10 a.m.
>
> **Minh:** Okay. Did you save it on the shared drive or on your desktop?
>
> **Lan:** On the shared drive, I believe.
>
> **Minh:** Good. We back up the shared drive every night, and we also keep snapshots every hour. So I can restore the version from 9:30 a.m.
>
> **Lan:** Great. Will I lose any work?
>
> **Minh:** You might lose changes made after 9:30. Do you remember editing the files after that?
>
> **Lan:** Yes, I added two invoices at about 9:45.
>
> **Minh:** Then you'll have to enter those again. Sorry about that.
>
> **Lan:** That's fine. How long will the restore take?
>
> **Minh:** About 15 minutes. I'll message you when it's finished. Please don't open the folder until then.
>
> **Lan:** Understood. Thanks. How can I avoid this in the future?
>
> **Minh:** Be careful when you delete files, and remember to check the folder name first. You don't have to back up anything yourself, but you mustn't save files on your desktop.

**Thảo luận kế hoạch sao lưu trong nhóm IT:**

> **Hoa (IT manager):** Our backup job failed last night, and no one noticed.
>
> **Nam (sysadmin):** I'm sorry. We don't have an alert for failed jobs yet. I'll add one today.
>
> **Hoa:** Good. Also, when did we last test a restore?
>
> **Nam:** Six months ago, I think. We should run a drill every quarter.
>
> **Hoa:** Agreed. Please update the disaster recovery plan and send it to me by Friday.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối cụm tiếng Anh với nghĩa tiếng Việt:
1. incremental backup → **sao lưu phần thay đổi**
2. retention period → **thời gian lưu giữ bản sao lưu**
3. corrupted → **bị hỏng**
4. downtime → **thời gian hệ thống ngừng hoạt động**
5. ransomware → **mã độc tống tiền**
6. recovery drill → **buổi diễn tập khôi phục**

**Bài 2.** Điền **who / which / that / where**:
1. The engineer ___ manages backups is on leave. → **who / that**
2. The server ___ stores the backups is full. → **which / that**
3. This is the room ___ the servers are kept. → **where**
4. The file ___ I deleted was important. → **that / which** (hoặc bỏ)
5. I know a technician ___ can fix this. → **who / that**
6. The tool ___ runs the backup is old. → **that / which**

**Bài 3.** Chọn **to V** hay **V-ing**:
1. Remember (to save / saving) your file before you leave. → **to save**
2. I forgot (to back up / backing up) my laptop. → **to back up**
3. Try (to restart / restarting) the computer. → **restarting**
4. The job stopped (to run / running) last night. → **running**
5. I remember (to send / sending) the report yesterday. → **sending**
6. He stopped (to check / checking) the log. → **to check**

**Bài 4.** Chọn **have to / don't have to / mustn't**:
1. You ___ share your password with anyone. (cấm) → **mustn't**
2. You ___ back up files on the shared drive. (không cần) → **don't have to**
3. All staff ___ use the shared drive. (bắt buộc) → **have to**
4. We ___ restore the whole database last week. (đã phải) → **had to**
5. We ___ buy more storage next month. (sẽ phải) → **will have to**
6. ___ I ___ call IT? (có phải ... không) → **Do ... have to**

**Bài 5.** Đặt câu hỏi cho phần in đậm (dùng **How often / How long / How much / How many / When**):
1. We back up the server **every night**. → **How often do you back up the server?**
2. We keep old backups for **30 days**. → **How long do you keep old backups?**
3. We have **three** copies of the data. → **How many copies of the data do you have?**
4. We have **a lot of** storage left. → **How much storage do you have left?**
5. The backup runs **at 2 a.m.** → **When does the backup run?**

**Bài 6.** Viết tự do:
1. Viết 3–4 câu nhờ IT khôi phục một tệp bạn lỡ xóa.

→ **Mẫu:** Hi IT team, I deleted the sales report by mistake this morning. It was in the shared folder "Reports 2026". Could you restore the version from yesterday afternoon? Thank you for your help.

2. Viết 3–4 câu hướng dẫn đồng nghiệp mới về cách lưu và bảo vệ tệp (dùng **have to, mustn't, remember to**).

→ **Mẫu:** You have to save all your files on the shared drive. Files on your desktop are not backed up. Remember to close the files before you leave. You mustn't open attachments from unknown senders.

3. Viết 3 câu báo cáo ngắn về một lần khôi phục dữ liệu thành công.

→ **Mẫu:** We started the restore at 3 p.m. We were able to recover all the files, but the last hour of data was lost. The system is now back online.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: hỗ trợ khách hàng qua chat/ticket, quản lý ngân sách dự án, thuyết trình demo sản phẩm, quản lý thay đổi và phê duyệt, đi công tác và hội nghị, viết CV và thư xin việc, đàm phán với nhà cung cấp, đặt lịch và quản lý phòng họp...)
