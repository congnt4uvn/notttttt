# Bài 301: Sửa lỗi khẩn cấp và quay lui bản phát hành (Hotfix, Rollback & Production)

> Ở **Bài 300** bạn đã học bàn về quy chuẩn viết mã. Bài này giúp bạn **báo lỗi nghiêm trọng trên hệ thống đang chạy (production)**, **đề xuất hotfix hoặc rollback**, **cập nhật tiến độ cho đồng nghiệp và quản lý**, **xin phê duyệt triển khai khẩn cấp** và **rút kinh nghiệm sau sự cố** bằng tiếng Anh.

## 1. Từ vựng

### Môi trường và bản phát hành

| Tiếng Anh | Nghĩa |
|---|---|
| **production** | môi trường thật, đang phục vụ người dùng |
| **staging** | môi trường thử nghiệm gần giống production |
| **deployment** | việc triển khai |
| **release** | bản phát hành |
| **hotfix** | bản vá lỗi khẩn cấp |
| **patch** | bản vá |
| **rollback** | quay lui về phiên bản trước |
| **revert** | hoàn tác một thay đổi |
| **build** | bản dựng |
| **version** | phiên bản |
| **feature flag** | cờ bật/tắt tính năng |
| **release branch** | nhánh phát hành |

### Sự cố và tác động

| Tiếng Anh | Nghĩa |
|---|---|
| **outage** | sự cố làm hệ thống ngừng hoạt động |
| **downtime** | thời gian hệ thống ngừng |
| **critical** | nghiêm trọng, cực kỳ quan trọng |
| **severity** | mức độ nghiêm trọng |
| **impact** | tác động, ảnh hưởng |
| **affected users** | người dùng bị ảnh hưởng |
| **root cause** | nguyên nhân gốc |
| **regression** | lỗi mới phát sinh do thay đổi làm hỏng thứ đang chạy tốt |
| **workaround** | giải pháp tạm thời |
| **fallback** | phương án dự phòng |
| **error rate** | tỷ lệ lỗi |
| **failed** | thất bại |

### Quy trình xử lý

| Tiếng Anh | Nghĩa |
|---|---|
| **approval** | sự phê duyệt |
| **sign-off** | sự đồng ý chính thức |
| **emergency change** | thay đổi khẩn cấp |
| **deployment window** | khung giờ được phép triển khai |
| **code freeze** | giai đoạn đóng băng code, không merge thêm |
| **smoke test** | kiểm tra nhanh các chức năng chính |
| **verify** | xác minh |
| **monitor** | theo dõi |
| **on-call** | người trực xử lý sự cố |
| **escalate** | báo lên cấp cao hơn |
| **status page** | trang thông báo tình trạng dịch vụ |
| **post-incident review** | buổi nhìn lại sau sự cố |

### Cách diễn đạt thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **all hands on deck** | mọi người cùng vào cuộc |
| **buy some time** | câu giờ |
| **play it safe** | chọn cách an toàn |
| **back to normal** | trở lại bình thường |
| **in the clear** | đã qua nguy hiểm |
| **a close call** | suýt nữa thì gặp rắc rối lớn |
| **under control** | đã kiểm soát được |
| **keep an eye on** | để mắt theo dõi |

## 2. Mẫu câu

**Báo lỗi nghiêm trọng trên production**
- We have a critical issue in production. — Chúng ta có một vấn đề nghiêm trọng trên production.
- Users can't log in since the last release. — Người dùng không đăng nhập được kể từ bản phát hành vừa rồi.
- The error rate jumped from 1% to 40% after the deployment. — Tỷ lệ lỗi tăng từ 1% lên 40% sau khi triển khai.
- Around 2,000 users are affected right now. — Khoảng 2.000 người dùng đang bị ảnh hưởng.
- The payment page is returning a 500 error. — Trang thanh toán đang trả về lỗi 500.
- This looks like a regression from yesterday's change. — Có vẻ đây là lỗi phát sinh từ thay đổi hôm qua.
- Customers are already complaining on social media. — Khách hàng đã bắt đầu phàn nàn trên mạng xã hội.
- Who is on call today? — Hôm nay ai đang trực?

**Quyết định: hotfix hay rollback**
- Should we roll back or push a hotfix? — Chúng ta nên quay lui hay đẩy một bản hotfix?
- A rollback is the safest option right now. — Quay lui là lựa chọn an toàn nhất lúc này.
- The fix is only two lines, so a hotfix would be faster. — Cách sửa chỉ có hai dòng nên hotfix sẽ nhanh hơn.
- If we roll back, we will lose the new feature for a while. — Nếu quay lui, chúng ta sẽ tạm mất tính năng mới.
- Can we turn off the feature flag instead? — Thay vào đó, chúng ta tắt feature flag được không?
- Let's play it safe and revert the last commit. — Hãy chọn cách an toàn và hoàn tác commit cuối.
- Is there a workaround for the users in the meantime? — Trong lúc chờ có giải pháp tạm cho người dùng không?
- Do we have a backup of the database before the migration? — Chúng ta có bản sao lưu cơ sở dữ liệu trước khi migrate không?

**Xin phê duyệt triển khai khẩn cấp**
- I'd like to request an emergency deployment. — Tôi muốn xin triển khai khẩn cấp.
- We need your sign-off before we push the fix. — Chúng tôi cần sự đồng ý của anh trước khi đẩy bản sửa.
- The fix has been tested on staging and it works well. — Bản sửa đã được thử trên staging và chạy tốt.
- The change is small and low-risk. — Thay đổi này nhỏ và ít rủi ro.
- We are outside the normal deployment window, so we need approval. — Chúng ta đang ngoài khung giờ triển khai bình thường nên cần phê duyệt.
- Please lift the code freeze for this fix only. — Vui lòng gỡ code freeze chỉ cho bản sửa này.
- The reviewer has already approved the pull request. — Người review đã duyệt pull request rồi.
- Do I have your go-ahead? — Tôi có được anh cho phép tiến hành chưa?

**Cập nhật tiến độ trong lúc xử lý**
- We have just started the rollback. — Chúng tôi vừa bắt đầu quay lui.
- The deployment is about to finish. — Việc triển khai sắp xong.
- We haven't found the root cause yet. — Chúng tôi chưa tìm ra nguyên nhân gốc.
- The error rate is going down slowly. — Tỷ lệ lỗi đang giảm dần.
- I'll update you in 15 minutes. — Tôi sẽ cập nhật cho bạn sau 15 phút.
- The team is still working on it. — Cả nhóm vẫn đang xử lý.
- We have already restored the service for most users. — Chúng tôi đã khôi phục dịch vụ cho phần lớn người dùng.
- Everything is under control now. — Giờ mọi thứ đã được kiểm soát.

**Kiểm tra sau khi sửa**
- Let's run a smoke test on the main pages. — Hãy chạy smoke test trên các trang chính.
- Please verify that the login works on your side. — Vui lòng xác nhận việc đăng nhập chạy được ở phía bạn.
- The error rate is back to normal. — Tỷ lệ lỗi đã trở lại bình thường.
- We will keep an eye on the logs for the next hour. — Chúng tôi sẽ theo dõi log trong một giờ tới.
- No new errors have appeared since the fix. — Chưa có lỗi mới nào xuất hiện kể từ khi sửa.
- The status page has been updated. — Trang tình trạng dịch vụ đã được cập nhật.
- Could you confirm that the payments are going through? — Bạn xác nhận giúp các giao dịch thanh toán đang đi qua bình thường chứ?
- The service is fully restored. — Dịch vụ đã được khôi phục hoàn toàn.

**Thông báo cho khách hàng và quản lý**
- We are aware of the issue and we are working on a fix. — Chúng tôi đã biết sự cố và đang làm việc để sửa.
- We apologize for the inconvenience. — Chúng tôi xin lỗi vì sự bất tiện này.
- Some users may experience errors when paying. — Một số người dùng có thể gặp lỗi khi thanh toán.
- We expect the service to be back within 30 minutes. — Chúng tôi dự kiến dịch vụ sẽ hoạt động lại trong vòng 30 phút.
- The issue has been resolved. Thank you for your patience. — Sự cố đã được giải quyết. Cảm ơn bạn đã kiên nhẫn.
- I'll send a full report by the end of the day. — Tôi sẽ gửi báo cáo đầy đủ trước cuối ngày.
- No customer data was lost. — Không có dữ liệu khách hàng nào bị mất.
- Please escalate to the manager if it is not fixed in an hour. — Vui lòng báo lên quản lý nếu một giờ nữa vẫn chưa sửa xong.

**Rút kinh nghiệm sau sự cố**
- If we had tested on staging, we would have found the bug. — Nếu đã thử trên staging, chúng ta đã tìm ra lỗi.
- We should have checked the database changes more carefully. — Lẽ ra chúng ta nên kiểm tra thay đổi cơ sở dữ liệu kỹ hơn.
- I wish we had a faster way to roll back. — Giá mà chúng ta có cách quay lui nhanh hơn.
- It was a close call, but nobody lost any data. — Suýt nữa thì nguy, nhưng không ai mất dữ liệu.
- By the time we noticed, the error had already spread. — Khi chúng tôi phát hiện thì lỗi đã lan rộng.
- Let's add an automatic alert for this kind of error. — Hãy thêm cảnh báo tự động cho loại lỗi này.
- We need a rollback plan for every release from now on. — Từ giờ mỗi bản phát hành đều cần kế hoạch quay lui.
- Let's schedule a post-incident review for tomorrow. — Hãy lên lịch buổi nhìn lại sau sự cố vào ngày mai.

## 3. Ngữ pháp

### a. Hiện tại hoàn thành với just / already / yet / still: báo tiến độ

| Từ | Vị trí | Ví dụ | Nghĩa |
|---|---|---|---|
| **just** | giữa **have/has** và V3 | We **have just** started the rollback. | Chúng tôi vừa bắt đầu quay lui. |
| **already** | giữa **have/has** và V3, hoặc cuối câu | The fix **has already** been deployed. | Bản sửa đã được triển khai rồi. |
| **yet** | cuối câu phủ định và nghi vấn | We **haven't** found the cause **yet**. | Chúng tôi chưa tìm ra nguyên nhân. |
| **still** | trước **haven't** (nhấn mạnh việc chưa xong) | We **still haven't** fixed it. | Chúng tôi vẫn chưa sửa xong. |
| **since / for** | mốc hoặc khoảng thời gian | No errors **have appeared since** 3 p.m. | Không có lỗi nào xuất hiện từ 3 giờ chiều. |

> **have/has + V3** dùng khi **kết quả còn liên quan đến hiện tại**: *The service **has been restored**.*
>
> **yet** dùng trong câu **phủ định** và **câu hỏi**: *Have you checked the logs **yet**?*; **already** dùng trong câu **khẳng định**.
>
> Khi có mốc thời gian xác định trong quá khứ, dùng **quá khứ đơn**: ✗ *We have deployed it at 2 p.m.* → ✓ *We deployed it at 2 p.m.*

### b. Quá khứ hoàn thành (past perfect): việc xảy ra trước một việc khác trong quá khứ

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **had + V3** | The error **had started** before we noticed it. | Lỗi đã bắt đầu trước khi chúng tôi nhận ra. |
| **By the time + quá khứ đơn, had + V3** | **By the time** we found it, 500 users **had lost** access. | Khi chúng tôi tìm ra, 500 người dùng đã mất quyền truy cập. |
| **after / before + had + V3** | We rolled back **after** the tests **had failed**. | Chúng tôi quay lui sau khi các bài test thất bại. |
| **hadn't + V3** | We **hadn't made** a backup. | Chúng tôi đã không sao lưu. |
| **Had + S + V3 ...?** | **Had** the alert **been sent** before the outage? | Cảnh báo đã được gửi trước khi xảy ra sự cố chưa? |

> Việc xảy ra **trước** dùng **past perfect**, việc xảy ra **sau** dùng **quá khứ đơn**: *When I **arrived**, the team **had** already **started** the rollback.*
>
> Nếu thứ tự rõ ràng nhờ **before / after**, nhiều người vẫn dùng quá khứ đơn cho cả hai vế.

### c. Câu điều kiện loại 3 và wish: tiếc nuối về quá khứ

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **If + had + V3, would have + V3** | **If** we **had tested** it, we **would have found** the bug. | Nếu đã thử, chúng ta đã tìm ra lỗi. |
| **If + had + V3, could have + V3** | **If** we **had** a backup, we **could have restored** it faster. | Nếu có bản sao lưu, chúng ta đã có thể khôi phục nhanh hơn. |
| **should have + V3** | We **should have** rolled back earlier. | Lẽ ra chúng ta nên quay lui sớm hơn. |
| **shouldn't have + V3** | We **shouldn't have** deployed on Friday evening. | Lẽ ra chúng ta không nên triển khai vào tối thứ Sáu. |
| **I wish + had + V3** | I **wish** we **had added** an alert. | Giá mà chúng ta đã thêm cảnh báo. |
| **I wish + quá khứ đơn** | I **wish** we **had** a faster pipeline. | Giá mà chúng ta có pipeline nhanh hơn (hiện tại). |

> Loại 3 nói về điều **không có thật trong quá khứ**; mệnh đề **if** dùng **had + V3**, mệnh đề chính dùng **would have + V3**.
>
> Không dùng **would have** trong mệnh đề **if**: ✗ *If we would have tested* → ✓ *If we **had tested***.
>
> **wish + had + V3**: tiếc về quá khứ; **wish + quá khứ đơn**: tiếc về hiện tại.

### d. Nói về tương lai: will / going to / about to / will be + V-ing

| Cấu trúc | Khi dùng | Ví dụ | Nghĩa |
|---|---|---|---|
| **will + V** | quyết định ngay lúc nói, hứa hẹn | I'**ll** restart the server now. | Tôi sẽ khởi động lại máy chủ ngay. |
| **be going to + V** | dự định, có dấu hiệu | We'**re going to** roll back tonight. | Chúng tôi sẽ quay lui tối nay. |
| **be about to + V** | sắp xảy ra ngay | The deployment **is about to** finish. | Việc triển khai sắp xong. |
| **will be + V-ing** | việc đang diễn ra tại một thời điểm tương lai | We'**ll be monitoring** the logs at midnight. | Lúc nửa đêm chúng tôi sẽ đang theo dõi log. |
| **will have + V3** | đã xong trước một mốc tương lai | We'**ll have fixed** it by 6 p.m. | Đến 6 giờ chiều chúng tôi sẽ sửa xong. |

> **be about to** nghĩa là **ngay sau đây**, gần hơn **be going to**.
>
> Với lịch trình đã sắp xếp có thể dùng **hiện tại tiếp diễn**: *We **are deploying** at 10 p.m. tonight.*
>
> Không dùng **will** sau **when / as soon as / before / after** khi nói tương lai: ✗ *When we will finish* → ✓ *When we **finish**, I'll tell you.*

### e. Bị động với động từ khuyết thiếu và thì hoàn thành: nói về việc cần làm với hệ thống

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **must / has to be + V3** | The old version **has to be restored**. | Phiên bản cũ phải được khôi phục. |
| **should be + V3** | The patch **should be tested** first. | Bản vá nên được thử trước. |
| **can / could be + V3** | The issue **can be fixed** quickly. | Vấn đề có thể được sửa nhanh. |
| **have / has been + V3** | The status page **has been updated**. | Trang tình trạng đã được cập nhật. |
| **was / were + V3** | The database **was restored** from a backup. | Cơ sở dữ liệu đã được khôi phục từ bản sao lưu. |
| **be being + V3** | The fix **is being deployed** now. | Bản sửa đang được triển khai. |

> Dùng bị động khi **người làm không quan trọng** hoặc không muốn nêu tên (nhất là khi nhận lỗi theo nhóm): *A mistake **was made** in the script.*
>
> Muốn nêu người làm, thêm **by**: *The fix was written **by Nam**.*
>
> **be + V3** luôn đi với **V3**: ✗ *The bug can be fix* → ✓ *The bug can be **fixed***.

## 4. Hội thoại mẫu

**Phát hiện lỗi sau khi phát hành:**

> **Nam:** We have a critical issue. Users can't log in since the last release.
>
> **Lead:** How many users are affected?
>
> **Nam:** About 2,000 right now, and the error rate is still going up.
>
> **Lead:** OK. All hands on deck. Who is on call today?
>
> **Nam:** Hà is on call. I've already called her.

**Chọn hotfix hay rollback:**

> **Hà:** Should we roll back or push a hotfix?
>
> **Tom:** The fix is only two lines, but we haven't tested it on staging yet.
>
> **Hà:** Then let's play it safe and roll back first.
>
> **Tom:** Agreed. If we roll back, we will lose the new feature for a while.
>
> **Hà:** That's fine. We can fix it properly tomorrow.

**Xin phê duyệt triển khai khẩn cấp:**

> **Minh:** I'd like to request an emergency deployment. The fix has been tested on staging.
>
> **Manager:** Is it low-risk?
>
> **Minh:** Yes. The change is small, and the reviewer has already approved it.
>
> **Manager:** We are in a code freeze, but this is an exception. You have my go-ahead.
>
> **Minh:** Thank you. I'll update you in 15 minutes.

**Cập nhật tiến độ và kiểm tra sau sửa:**

> **Hà:** We have just finished the rollback. Could you verify the login on your side?
>
> **Lan:** Sure. Yes, the login works now.
>
> **Hà:** Great. The error rate is back to normal, and the status page has been updated.
>
> **Lan:** Should we keep an eye on it?
>
> **Hà:** Yes. We'll be monitoring the logs for the next hour.

**Trả lời khách hàng đang phàn nàn:**

> **Customer:** Your website has been down for an hour. What's going on?
>
> **Support:** We are aware of the issue, and we are working on a fix. I apologize for the inconvenience.
>
> **Customer:** When will it be back?
>
> **Support:** We expect the service to be back within 30 minutes. I'll send you an email as soon as it's fixed.
>
> **Customer:** OK, thanks for letting me know.

**Rút kinh nghiệm sau sự cố:**

> **Lead:** It was a close call, but no customer data was lost.
>
> **Tom:** If we had tested on staging, we would have found the bug.
>
> **Lead:** True. We shouldn't have deployed on Friday evening.
>
> **Nam:** I wish we had a faster way to roll back. Let's add an automatic alert, too.
>
> **Lead:** Good. Let's schedule a post-incident review for tomorrow.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. hotfix → **bản vá lỗi khẩn cấp**
2. rollback → **quay lui về phiên bản trước**
3. regression → **lỗi mới phát sinh do thay đổi làm hỏng thứ đang chạy tốt**
4. workaround → **giải pháp tạm thời**
5. smoke test → **kiểm tra nhanh các chức năng chính**
6. a close call → **suýt nữa thì gặp rắc rối lớn**

**Bài 2.** Điền just / already / yet / still:
1. We have ___ started the rollback (vừa mới). → **just**
2. The fix has ___ been deployed (đã rồi). → **already**
3. Have you checked the logs ___? → **yet**
4. We ___ haven't found the root cause (vẫn chưa). → **still**
5. We haven't received any reports ___. → **yet**

**Bài 3.** Chia động từ trong ngoặc (quá khứ đơn hoặc quá khứ hoàn thành):
1. By the time we noticed the error, it ___ (spread) to all servers. → **had spread**
2. When I arrived, the team ___ (already / start) the rollback. → **had already started**
3. We rolled back after the tests ___ (fail). → **had failed**
4. We ___ (not / make) a backup, so the restore took longer. → **hadn't made**
5. The alert ___ (go off) at 2 p.m., and Hà checked it right away. → **went off**

**Bài 4.** Chia động từ trong ngoặc (câu điều kiện loại 3 / should have / wish):
1. If we ___ (test) it, we would have found the bug. → **had tested**
2. If we had a backup, we ___ (could / restore) it faster. → **could have restored**
3. We ___ (should / roll back) earlier. → **should have rolled back**
4. I wish we ___ (add) an alert before the release. → **had added**
5. We ___ (shouldn't / deploy) on Friday evening. → **shouldn't have deployed**

**Bài 5.** Chọn dạng đúng (will / be going to / be about to / will be + V-ing):
1. "The server is down!" — "I (will / am going to) restart it now." → **will**
2. We (are going to / will) roll back tonight; it's already planned. → **are going to**
3. The deployment (is about to / will be) finish. Please wait a moment. → **is about to**
4. At midnight, we (will monitor / will be monitoring) the logs. → **will be monitoring**
5. When we (finish / will finish), I'll let you know. → **finish**

**Bài 6.** Viết lại câu ở thể bị động:
1. Someone updated the status page. → **The status page has been updated.**
2. We must restore the old version. → **The old version must be restored.**
3. The team is deploying the fix now. → **The fix is being deployed now.**
4. Nam wrote the patch. → **The patch was written by Nam.**
5. We should test the hotfix first. → **The hotfix should be tested first.**

**Bài 7.** Sửa lỗi sai trong mỗi câu:
1. We have deployed the fix at 2 p.m. → **We deployed the fix at 2 p.m.**
2. If we would have tested it, we would have found the bug. → **If we had tested it, we would have found the bug.**
3. We haven't found the cause already. → **We haven't found the cause yet.**
4. The bug can be fix quickly. → **The bug can be fixed quickly.**
5. When we will finish, I'll tell you. → **When we finish, I'll tell you.**

**Bài 8.** Chọn câu phù hợp nhất cho từng tình huống:
1. Bạn muốn báo lỗi nghiêm trọng sau khi phát hành → **We have a critical issue in production. Users can't log in since the last release.**
2. Bạn muốn hỏi nên quay lui hay vá lỗi → **Should we roll back or push a hotfix?**
3. Bạn muốn xin phép triển khai ngoài khung giờ → **I'd like to request an emergency deployment. Do I have your go-ahead?**
4. Bạn muốn báo khách hàng rằng đang xử lý → **We are aware of the issue and we are working on a fix. We apologize for the inconvenience.**

**Bài 9.** Viết tự do: Em viết 4-5 câu báo cáo ngắn cho quản lý về một sự cố: chuyện gì đã xảy ra, hiện đã làm gì, và bài học rút ra. Dùng ít nhất một câu với **just / already / yet**, một câu **bị động**, và một câu **If + had + V3, would have + V3** hoặc **should have + V3**.
→ **Mẫu:** The login page went down at 2 p.m., and about 2,000 users were affected. We have already rolled back to the previous version, and the service has been restored. We haven't found the root cause yet, but we will be monitoring the logs tonight. If we had tested on staging, we would have found the bug. We should have added an alert, so we will do it this week.
