# Bài 264: Nâng cấp phần mềm và di chuyển dữ liệu (Software Upgrades and Data Migration)

> Ở **Bài 263** bạn đã học trò chuyện xã giao với đồng nghiệp. Bài này quay lại công việc IT: **thông báo nâng cấp hệ thống**, lên kế hoạch di chuyển dữ liệu (migration), báo thời gian ngừng dịch vụ (downtime), kiểm tra sau nâng cấp và quay lui (rollback) khi có sự cố.

## 1. Từ vựng

### Nâng cấp và di chuyển (upgrades and migration)

| Tiếng Anh | Nghĩa |
|---|---|
| **upgrade** | nâng cấp |
| **update / patch** | bản cập nhật / bản vá |
| **legacy system** | hệ thống cũ (kế thừa) |
| **data migration** | di chuyển dữ liệu |
| **to migrate (data) to** | chuyển (dữ liệu) sang |
| **compatibility** | tính tương thích |
| **to be backward compatible** | tương thích ngược với bản cũ |
| **deprecated** | đã lỗi thời, sắp bị loại bỏ |
| **end of life (EOL)** | hết vòng đời hỗ trợ |
| **version / release notes** | phiên bản / ghi chú phát hành |
| **maintenance window** | khung giờ bảo trì |
| **downtime** | thời gian ngừng dịch vụ |
| **cutover / go-live** | thời điểm chuyển sang hệ thống mới / đưa vào chạy thật |

### Kiểm tra và xử lý sự cố (testing and recovery)

| Tiếng Anh | Nghĩa |
|---|---|
| **staging environment** | môi trường thử nghiệm gần giống thật |
| **dry run** | chạy thử toàn bộ quy trình |
| **data integrity** | tính toàn vẹn dữ liệu |
| **to validate / to verify** | kiểm chứng / xác minh |
| **to roll back / rollback plan** | quay lui / kế hoạch quay lui |
| **to restore from backup** | khôi phục từ bản sao lưu |
| **dependency** | thành phần phụ thuộc |
| **breaking change** | thay đổi làm hỏng chức năng cũ |
| **known issue** | lỗi đã biết |
| **workaround** | cách xử lý tạm thời |
| **sign-off** | sự phê duyệt cuối cùng |
| **post-upgrade check** | kiểm tra sau nâng cấp |
| **to freeze (changes)** | đóng băng (không cho thay đổi) |

## 2. Mẫu câu

**Thông báo nâng cấp và downtime**
- We will upgrade the CRM system this Saturday. — Chúng tôi sẽ nâng cấp hệ thống CRM vào thứ Bảy này.
- The system will be unavailable from 10 p.m. to 2 a.m. — Hệ thống sẽ không truy cập được từ 10 giờ tối đến 2 giờ sáng.
- Please save your work before the maintenance starts. — Vui lòng lưu công việc trước khi bảo trì bắt đầu.
- The upgrade is scheduled for the maintenance window on Sunday. — Việc nâng cấp được lên lịch vào khung giờ bảo trì ngày Chủ nhật.
- We expect the downtime to last about two hours. — Chúng tôi dự kiến thời gian ngừng kéo dài khoảng hai giờ.
- We apologize for any inconvenience this may cause. — Chúng tôi xin lỗi vì sự bất tiện có thể xảy ra.
- You will be notified by email once the system is back online. — Bạn sẽ được báo qua email khi hệ thống hoạt động lại.
- All code changes will be frozen from Thursday. — Mọi thay đổi code sẽ bị đóng băng từ thứ Năm.

**Lý do và kế hoạch**
- The old server has reached end of life, so we have to migrate. — Máy chủ cũ đã hết vòng đời nên chúng ta phải chuyển đổi.
- This version is no longer supported by the vendor. — Phiên bản này không còn được nhà cung cấp hỗ trợ.
- The new release fixes several security vulnerabilities. — Bản phát hành mới vá nhiều lỗ hổng bảo mật.
- The upgrade will improve performance by about 30 percent. — Nâng cấp sẽ cải thiện hiệu năng khoảng 30%.
- We plan to migrate the database to the cloud in two phases. — Chúng tôi dự định chuyển cơ sở dữ liệu lên đám mây trong hai giai đoạn.
- Let's start with a pilot group of ten users. — Hãy bắt đầu với nhóm thử nghiệm mười người dùng.
- Have we checked whether the new version is compatible with our plugins? — Chúng ta đã kiểm tra phiên bản mới có tương thích với plugin chưa?
- Which features are deprecated in this release? — Bản này có những tính năng nào bị loại bỏ?
- Could you share the release notes with the team? — Bạn chia sẻ ghi chú phát hành cho nhóm được không?

**Chuẩn bị và kiểm thử**
- Make sure you back up all the data before we start. — Hãy chắc chắn bạn đã sao lưu toàn bộ dữ liệu trước khi bắt đầu.
- Let's run a dry run in the staging environment first. — Trước hết hãy chạy thử trong môi trường staging.
- We need to test the migration script on a copy of production data. — Chúng ta cần thử script di chuyển trên bản sao của dữ liệu thật.
- Has the rollback plan been approved? — Kế hoạch quay lui đã được duyệt chưa?
- Who is responsible for the final sign-off? — Ai chịu trách nhiệm phê duyệt cuối cùng?
- We should document every step in case something goes wrong. — Chúng ta nên ghi lại từng bước phòng khi có sự cố.
- Don't start the cutover unless the backup has been verified. — Đừng bắt đầu chuyển đổi nếu bản sao lưu chưa được xác minh.
- Please list all the dependencies that could be affected. — Vui lòng liệt kê mọi thành phần phụ thuộc có thể bị ảnh hưởng.

**Trong lúc thực hiện**
- The migration has started. We are at 40 percent. — Việc di chuyển đã bắt đầu. Chúng ta đang ở mức 40%.
- The data transfer is taking longer than expected. — Việc truyền dữ liệu lâu hơn dự kiến.
- We are running into a compatibility issue. — Chúng tôi đang gặp vấn đề tương thích.
- Records are being copied to the new database. — Các bản ghi đang được sao chép sang cơ sở dữ liệu mới.
- The script failed on row 5,000. Let me check the log. — Script bị lỗi ở dòng 5.000. Để tôi xem log.
- If it fails again, we will roll back to the previous version. — Nếu lỗi lần nữa, chúng ta sẽ quay lui về phiên bản trước.
- We have decided to postpone the go-live until Monday. — Chúng tôi quyết định hoãn go-live đến thứ Hai.
- Let's keep the stakeholders updated every 30 minutes. — Hãy cập nhật cho các bên liên quan mỗi 30 phút.

**Kiểm tra sau nâng cấp và báo cáo**
- The upgrade has been completed successfully. — Việc nâng cấp đã hoàn tất thành công.
- All services are up and running. — Mọi dịch vụ đang hoạt động bình thường.
- We have verified that no data was lost. — Chúng tôi đã xác minh không mất dữ liệu nào.
- Please let us know if you notice anything unusual. — Nếu thấy gì bất thường, vui lòng báo cho chúng tôi.
- Some users may need to clear their cache. — Một số người dùng có thể cần xóa cache.
- There is a known issue with the export function. A fix is coming next week. — Có lỗi đã biết ở chức năng xuất file. Bản sửa sẽ có vào tuần sau.
- As a workaround, you can use the old report page. — Tạm thời, bạn có thể dùng trang báo cáo cũ.
- Let's hold a short review meeting to discuss lessons learned. — Hãy họp ngắn để rút kinh nghiệm.

**Giải thích cho người dùng và quản lý**
- Nothing will change in how you log in. — Cách đăng nhập của bạn sẽ không thay đổi.
- The new interface looks different, but all your data will still be there. — Giao diện mới trông khác nhưng dữ liệu của bạn vẫn còn nguyên.
- It will take a few minutes to adjust to the new layout. — Bạn sẽ mất vài phút để làm quen bố cục mới.
- Without this upgrade, we risk security problems. — Nếu không nâng cấp, chúng ta có nguy cơ gặp vấn đề bảo mật.
- The total cost is lower than keeping the old system. — Tổng chi phí thấp hơn việc giữ hệ thống cũ.
- We'll provide a short training session next week. — Tuần sau chúng tôi sẽ có buổi hướng dẫn ngắn.

## 3. Ngữ pháp

### a. Bị động ở tương lai và hiện tại hoàn thành: will be + V3 / has been + V3

| Thì | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| **Tương lai bị động** | will be + V3 | The server **will be upgraded** tonight. | Máy chủ sẽ được nâng cấp tối nay. |
| **Hiện tại hoàn thành bị động** | has / have been + V3 | The data **has been migrated**. | Dữ liệu đã được chuyển xong. |
| **Hiện tại tiếp diễn bị động** | is / are being + V3 | Records **are being copied** now. | Các bản ghi đang được sao chép. |
| **Quá khứ bị động** | was / were + V3 | The backup **was verified** yesterday. | Bản sao lưu đã được xác minh hôm qua. |
| **Với can / should** | can / should be + V3 | Changes **should be documented**. | Thay đổi nên được ghi lại. |

> Dùng **bị động** khi **việc được làm** quan trọng hơn **người làm**, rất hợp với thông báo IT: *Your account **will be migrated** tonight.* Muốn nêu người làm, thêm **by + người**: *by the IT team*.

### b. Mệnh đề thời gian: before / after / once / as soon as / until / while

| Từ nối | Ví dụ | Nghĩa |
|---|---|---|
| **before** | Back up the data **before** you start the upgrade. | Sao lưu trước khi bạn bắt đầu nâng cấp. |
| **after** | We will test everything **after** the migration finishes. | Chúng tôi sẽ kiểm tra tất cả sau khi việc di chuyển xong. |
| **once / as soon as** | **Once** the system is back, I'll email you. | Khi hệ thống hoạt động lại, tôi sẽ gửi email. |
| **until** | Don't log in **until** I tell you. | Đừng đăng nhập cho đến khi tôi báo. |
| **while** | Users can read data **while** the system is being updated. | Người dùng có thể xem dữ liệu trong lúc hệ thống đang cập nhật. |
| **by the time** | **By the time** you arrive, the upgrade will be finished. | Khi bạn đến, việc nâng cấp sẽ xong. |

> Trong mệnh đề thời gian chỉ tương lai, **không dùng will** sau **before / after / once / until / as soon as**: *I'll call you **when** it **finishes**.* (không nói *when it will finish*).

### c. Điều kiện và cảnh báo: if / unless / in case / as long as / make sure

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **If + hiện tại, will + V** | **If** the test fails, we **will roll back**. | Nếu thử nghiệm lỗi, chúng ta sẽ quay lui. |
| **Unless** (= if … not) | We won't start **unless** the backup is ready. | Chúng ta sẽ không bắt đầu trừ khi bản sao lưu sẵn sàng. |
| **In case + hiện tại** | Keep a copy **in case** something goes wrong. | Giữ một bản sao phòng khi có sự cố. |
| **As long as** | It's fine **as long as** you back up first. | Không sao miễn là bạn sao lưu trước. |
| **Make sure (that) …** | **Make sure** the data **is** safe. | Hãy chắc chắn dữ liệu an toàn. |
| **Otherwise** | Save your work. **Otherwise**, you may lose it. | Hãy lưu công việc. Nếu không, bạn có thể mất nó. |

> **Unless** đã mang nghĩa phủ định, **không** dùng thêm *not*: *Unless you **save** ...* (không nói *unless you don't save*).

### d. Lý do và mục đích: because / so / so that / in order to / due to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **because + mệnh đề** | We upgrade **because** the old version is unsafe. | Chúng tôi nâng cấp vì bản cũ không an toàn. |
| **because of / due to + danh từ** | The delay was **due to** a compatibility issue. | Sự chậm trễ là do vấn đề tương thích. |
| **so + mệnh đề** | The server is old, **so** we need a new one. | Máy chủ cũ nên chúng ta cần máy mới. |
| **in order to / to + V** | We froze changes **in order to** reduce risk. | Chúng tôi đóng băng thay đổi để giảm rủi ro. |
| **so that + mệnh đề** | Test first **so that** users won't be affected. | Hãy thử trước để người dùng không bị ảnh hưởng. |

> **Because of / due to** + **danh từ / cụm danh từ**; **because** + **mệnh đề (S + V)**.

### e. Nói về kế hoạch và dự đoán: be going to / will / be expected to / be scheduled to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **be going to + V** | We **are going to** migrate in May. | Chúng tôi sẽ chuyển đổi vào tháng Năm (đã có kế hoạch). |
| **will + V** | I **will** send you the release notes. | Tôi sẽ gửi bạn ghi chú phát hành (quyết định ngay). |
| **be scheduled to + V** | The go-live **is scheduled to** start at midnight. | Go-live được lên lịch bắt đầu lúc nửa đêm. |
| **be expected to + V** | Downtime **is expected to** last an hour. | Thời gian ngừng dự kiến kéo dài một giờ. |
| **be due to + V** | The patch **is due to** be released on Friday. | Bản vá dự kiến phát hành vào thứ Sáu. |

## 4. Hội thoại mẫu

**Thông báo nâng cấp cho nhóm:**

> **Hung (IT):** Hi everyone. The ERP system will be upgraded this Saturday.
>
> **Lan (Accounting):** How long will it be unavailable?
>
> **Hung:** The downtime is expected to last about three hours, from 10 p.m. to 1 a.m.
>
> **Lan:** Will our data be affected?
>
> **Hung:** No. Everything will be backed up before we start, so nothing will be lost.
>
> **Lan:** Great. I'll finish my reports before Friday evening.

**Lập kế hoạch di chuyển dữ liệu:**

> **Minh:** Have we decided when to migrate the customer database?
>
> **Sarah:** Yes. We are going to do it in two phases. Phase one is next month.
>
> **Minh:** Did we run a dry run in the staging environment?
>
> **Sarah:** Not yet. We shouldn't start unless the test is successful.
>
> **Minh:** Agreed. And is the rollback plan ready, in case something goes wrong?
>
> **Sarah:** It has been written, but it hasn't been approved yet. I'll send it to you today.

**Sự cố trong lúc nâng cấp:**

> **Dev:** The migration script failed on row 5,000. It's a compatibility issue.
>
> **Manager:** How serious is it?
>
> **Dev:** We can fix it, but it will take about two hours. If we don't finish by 2 a.m., we will have to roll back.
>
> **Manager:** Okay. Keep me updated every thirty minutes.
>
> **Dev:** Will do. As soon as the fix works, I'll let you know.

**Sau nâng cấp, hỗ trợ người dùng:**

> **User:** Hi, the new system looks different. Is my data still there?
>
> **Support:** Yes, all your data has been migrated. Nothing was lost.
>
> **User:** The export button doesn't work.
>
> **Support:** That's a known issue. A fix is due next week. As a workaround, you can use the old report page.
>
> **User:** Thanks. I'll use that until the fix is released.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. downtime → **thời gian ngừng dịch vụ**
2. rollback plan → **kế hoạch quay lui**
3. legacy system → **hệ thống cũ**
4. dry run → **chạy thử toàn bộ quy trình**
5. data integrity → **tính toàn vẹn dữ liệu**
6. workaround → **cách xử lý tạm thời**

**Bài 2.** Chuyển sang câu bị động:
1. We will upgrade the server tonight. → **The server will be upgraded tonight.**
2. The team has migrated the data. → **The data has been migrated by the team.**
3. They are copying the records now. → **The records are being copied now.**
4. Someone verified the backup yesterday. → **The backup was verified yesterday.**
5. You should document every step. → **Every step should be documented.**
6. IT will send an email to all users. → **An email will be sent to all users.**

**Bài 3.** Chọn từ đúng (before / after / until / as soon as / while / unless):
1. Back up the data ___ you start the upgrade. → **before**
2. Don't log in ___ I tell you the system is ready. → **until**
3. We won't start ___ the backup is verified. → **unless**
4. I'll email you ___ the system is back online. → **as soon as**
5. Users can read data ___ the system is being updated. → **while**
6. We will test everything ___ the migration finishes. → **after**

**Bài 4.** Điền because, because of, so hoặc in order to:
1. We are upgrading ___ the old version is unsafe. → **because**
2. The delay was ___ a compatibility problem. → **because of**
3. The server is old, ___ we need a new one. → **so**
4. We froze changes ___ reduce the risk. → **in order to**
5. The migration failed ___ a network error. → **because of**
6. The patch is important, ___ please install it today. → **so**

**Bài 5.** Chia động từ trong ngoặc (không dùng will sau từ nối thời gian):
1. I'll call you when the upgrade ___ (finish). → **finishes**
2. If the test ___ (fail), we will roll back. → **fails**
3. Keep a copy in case something ___ (go) wrong. → **goes**
4. Once the system ___ (be) back, I'll let you know. → **is**
5. We won't start unless you ___ (approve) the plan. → **approve**
6. As soon as the data ___ (be) migrated, we will test it. → **is**

**Bài 6.** Viết tự do: bạn là nhân viên IT. Viết 5-6 câu thông báo cho đồng nghiệp về việc nâng cấp hệ thống email vào cuối tuần: (1) nêu thời gian, (2) nêu thời gian ngừng dịch vụ, (3) dùng câu bị động, (4) nhắc họ lưu công việc, (5) hứa báo lại khi xong, (6) xin lỗi vì bất tiện.
→ **Mẫu:** The email system will be upgraded this Saturday from 9 p.m. to midnight. The downtime is expected to last about three hours. All mailboxes will be migrated to the new server. Please save your work and log out before the maintenance starts. Once the upgrade is finished, we will notify you by email. We apologize for any inconvenience.
