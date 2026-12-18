# Bài 225: CI/CD và phát hành phần mềm (CI/CD and Software Release)

## 1. Từ vựng

### Quy trình CI/CD

| Tiếng Anh | Nghĩa |
|---|---|
| **pipeline** | quy trình tự động (build, test, deploy) |
| **continuous integration (CI)** | tích hợp liên tục |
| **continuous delivery/deployment (CD)** | phân phối / triển khai liên tục |
| **build** | bản dựng; quá trình dựng |
| **commit** | lần lưu thay đổi vào Git |
| **branch** | nhánh mã nguồn |
| **to merge** | gộp (nhánh) |
| **artifact** | sản phẩm đầu ra của bản build |
| **environment** | môi trường (dev, staging, production) |
| **staging** | môi trường thử nghiệm trước khi phát hành |
| **production (prod)** | môi trường thật, đang chạy cho người dùng |
| **trigger** | kích hoạt (pipeline) |
| **job / stage** | công đoạn trong pipeline |
| **config file** | tệp cấu hình |

### Phát hành và sự cố

| Tiếng Anh | Nghĩa |
|---|---|
| **release** | bản phát hành; phát hành |
| **version number** | số phiên bản |
| **release notes** | ghi chú phát hành |
| **changelog** | nhật ký thay đổi |
| **hotfix** | bản vá khẩn cấp |
| **rollback** | quay lui về bản trước |
| **release candidate** | bản ứng viên phát hành |
| **feature flag** | cờ bật/tắt tính năng |
| **downtime** | thời gian hệ thống ngừng hoạt động |
| **regression** | lỗi cũ tái xuất hiện do thay đổi mới |
| **approval** | sự phê duyệt |
| **release window** | khung giờ phát hành |
| **dependency** | thư viện/thành phần phụ thuộc |
| **backward compatible** | tương thích ngược |

### Cụm từ thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **to push code** | đẩy code lên kho |
| **to kick off a build** | khởi chạy một bản build |
| **to roll out** | triển khai dần ra |
| **to roll back** | quay về bản trước |
| **to go live** | chính thức chạy thật |
| **to freeze the code** | đóng băng code (ngừng thêm thay đổi) |
| **to sign off on** | phê duyệt chính thức |
| **to be green / red** | (pipeline) thành công / thất bại |
| **to bump the version** | tăng số phiên bản |
| **to cut a release** | chốt và tạo bản phát hành |
| **to run smoke tests** | chạy kiểm tra nhanh các chức năng chính |
| **to keep an eye on** | theo dõi sát |

## 2. Mẫu câu

**Commit, build và pipeline**
- I've just pushed my changes to the feature branch. — Tôi vừa đẩy thay đổi lên nhánh tính năng.
- Could you kick off a new build for me? — Anh/chị khởi chạy giúp tôi một bản build mới được không?
- The pipeline is red. — Pipeline đang báo lỗi (đỏ).
- Which stage did the pipeline fail at? — Pipeline lỗi ở công đoạn nào?
- The build failed because of a missing dependency. — Bản build lỗi do thiếu một thư viện phụ thuộc.
- The unit tests passed, but the linter found some issues. — Unit test đã qua, nhưng công cụ lint tìm thấy vài vấn đề.
- Every push to the main branch triggers the pipeline. — Mỗi lần đẩy code lên nhánh chính đều kích hoạt pipeline.
- How long does the build usually take? — Bản build thường mất bao lâu?
- Please check the build logs for more details. — Vui lòng xem log của bản build để biết thêm chi tiết.
- The pipeline is green, so we can merge the pull request. — Pipeline đã xanh, nên ta có thể gộp pull request.

**Lên kế hoạch phát hành**
- When is the next release scheduled? — Bản phát hành tiếp theo được lên lịch khi nào?
- We're planning to release version 2.4 on Thursday. — Chúng tôi dự định phát hành phiên bản 2.4 vào thứ Năm.
- The code freeze starts tomorrow at 5 p.m. — Việc đóng băng code bắt đầu vào 5 giờ chiều mai.
- No new features will be accepted after the freeze. — Sẽ không nhận tính năng mới sau khi đóng băng.
- Who is responsible for cutting the release? — Ai chịu trách nhiệm chốt bản phát hành?
- Has the release been approved by the product owner? — Bản phát hành đã được chủ sản phẩm phê duyệt chưa?
- We need QA to sign off on it before we deploy. — Chúng ta cần bên QA phê duyệt trước khi triển khai.
- We'll deploy during the night to avoid downtime. — Chúng tôi sẽ triển khai vào ban đêm để tránh gián đoạn.
- Let's bump the version number to 2.4.0. — Hãy tăng số phiên bản lên 2.4.0.
- Please update the release notes before the deployment. — Vui lòng cập nhật ghi chú phát hành trước khi triển khai.

**Triển khai và kiểm tra**
- The new version has been deployed to staging. — Phiên bản mới đã được triển khai lên staging.
- Let's run the smoke tests on staging first. — Hãy chạy smoke test trên staging trước.
- Once the tests pass, we'll roll it out to production. — Khi các bài test qua, chúng ta sẽ triển khai lên production.
- We're rolling out the update to 10% of users first. — Chúng tôi triển khai bản cập nhật cho 10% người dùng trước.
- The new feature is hidden behind a feature flag. — Tính năng mới được ẩn sau một cờ tính năng.
- The deployment went smoothly. — Việc triển khai diễn ra suôn sẻ.
- The service is back online. — Dịch vụ đã hoạt động trở lại.
- Please keep an eye on the error rate after the release. — Vui lòng theo dõi sát tỷ lệ lỗi sau khi phát hành.
- Everything looks stable so far. — Cho đến giờ mọi thứ đều ổn định.
- We're live! — Chúng ta đã chính thức chạy rồi!

**Sự cố và quay lui**
- We've noticed a spike in errors since the release. — Chúng tôi thấy lỗi tăng vọt kể từ khi phát hành.
- It looks like a regression from yesterday's merge. — Có vẻ đây là lỗi tái phát do lần gộp code hôm qua.
- We should roll back to the previous version. — Chúng ta nên quay lui về phiên bản trước.
- Has the rollback been completed? — Việc quay lui đã hoàn tất chưa?
- A hotfix is being prepared right now. — Một bản vá khẩn cấp đang được chuẩn bị.
- Can we disable the feature flag instead of rolling back? — Ta tắt cờ tính năng thay vì quay lui được không?
- Customers were affected for about 15 minutes. — Khách hàng bị ảnh hưởng khoảng 15 phút.
- We'll write a post-release report tomorrow. — Chúng tôi sẽ viết báo cáo sau phát hành vào ngày mai.
- The change wasn't tested well enough before the release. — Thay đổi này chưa được kiểm thử đủ kỹ trước khi phát hành.
- Let's add an automated check to prevent this in the future. — Hãy thêm kiểm tra tự động để tránh việc này trong tương lai.

**Thông báo và phối hợp**
- Please let the support team know about the release. — Vui lòng báo cho đội hỗ trợ về đợt phát hành.
- I'll post an update in the team channel. — Tôi sẽ đăng cập nhật trên kênh của nhóm.
- Is the new version backward compatible? — Phiên bản mới có tương thích ngược không?
- Does this release include any breaking changes? — Bản phát hành này có thay đổi gây lỗi tương thích không?
- Make sure the changelog is up to date. — Hãy đảm bảo nhật ký thay đổi được cập nhật.
- I'm not sure if the database migration has finished. — Tôi không chắc việc di chuyển cơ sở dữ liệu đã xong chưa.
- We're ready to go live as soon as you give the green light. — Chúng tôi sẵn sàng chạy thật ngay khi anh/chị đồng ý.
- Thanks, everyone, for working late on this release. — Cảm ơn mọi người đã làm muộn cho đợt phát hành này.
- Let's hold a quick retrospective on Monday. — Hãy họp rút kinh nghiệm nhanh vào thứ Hai.
- Could you share the deployment checklist with the team? — Anh/chị chia sẻ danh sách kiểm tra triển khai với nhóm được không?

## 3. Ngữ pháp

### a. Bị động hiện tại hoàn thành và quá khứ đơn (báo cáo kết quả triển khai)

| Thì | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Hiện tại hoàn thành bị động | **has/have been + V3** | The patch **has been deployed**. | Bản vá đã được triển khai. |
| Quá khứ đơn bị động | **was/were + V3** | The bug **was fixed** yesterday. | Lỗi đã được sửa hôm qua. |
| Tương lai bị động | **will be + V3** | The release **will be announced** on Friday. | Bản phát hành sẽ được thông báo vào thứ Sáu. |
| Đang diễn ra bị động | **is/are being + V3** | A hotfix **is being tested**. | Bản vá khẩn cấp đang được kiểm thử. |

> Dùng **has been + V3** khi kết quả còn liên quan đến hiện tại (không nói rõ thời điểm); dùng **was + V3** khi có mốc thời gian (*yesterday, last night*).
> Thêm người thực hiện bằng **by**: *The release was approved **by the product owner**.*

### b. Mệnh đề thời gian: when / once / as soon as / before / after / until

| Từ nối | Nghĩa | Ví dụ | Nghĩa câu |
|---|---|---|---|
| **when** | khi | **When** the build finishes, I'll check it. | Khi build xong, tôi sẽ kiểm tra. |
| **once** | một khi | **Once** the tests pass, we'll deploy. | Một khi test qua, ta sẽ triển khai. |
| **as soon as** | ngay khi | I'll tell you **as soon as** it's live. | Tôi sẽ báo ngay khi nó chạy thật. |
| **before** | trước khi | Run the tests **before** you merge. | Chạy test trước khi gộp code. |
| **after** | sau khi | **After** we deploy, we'll monitor the logs. | Sau khi triển khai, ta sẽ theo dõi log. |
| **until** | cho đến khi | Don't merge **until** the pipeline is green. | Đừng gộp cho đến khi pipeline xanh. |

> Với tương lai, mệnh đề thời gian dùng **hiện tại đơn**, **không** dùng *will*: ✗ Once the tests will pass → ✓ Once the tests **pass**.
> Khi mệnh đề thời gian đứng đầu câu, có **dấu phẩy** sau nó.

### c. Giới từ đi với động từ kỹ thuật

| Cụm | Ví dụ | Nghĩa |
|---|---|---|
| **deploy ... to** | Deploy the app **to** staging. | Triển khai ứng dụng lên staging. |
| **merge ... into** | Merge the branch **into** main. | Gộp nhánh vào nhánh main. |
| **roll back to** | Roll back **to** version 2.3. | Quay lui về phiên bản 2.3. |
| **depend on** | The service **depends on** this library. | Dịch vụ phụ thuộc vào thư viện này. |
| **upgrade from ... to ...** | We upgraded **from** 2.3 **to** 2.4. | Chúng tôi nâng cấp từ 2.3 lên 2.4. |
| **be compatible with** | It is compatible **with** older versions. | Nó tương thích với các phiên bản cũ. |
| **be responsible for** | Who is responsible **for** the release? | Ai chịu trách nhiệm cho đợt phát hành? |
| **result in / be caused by** | The change **resulted in** an outage. / The outage **was caused by** a typo. | Thay đổi gây ra sự cố. / Sự cố do lỗi gõ sai. |

> Sau giới từ, động từ phải ở dạng **V-ing**: *before **deploying**, after **merging**, instead of **rolling back***.

### d. Tính từ + to V / that: diễn tả mức độ sẵn sàng và chắc chắn

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **be ready to + V** | We're **ready to deploy**. | Chúng tôi sẵn sàng triển khai. |
| **be sure / certain that + mệnh đề** | I'm **sure that** the tests will pass. | Tôi chắc là các bài test sẽ qua. |
| **be afraid that / be worried that** | I'm **worried that** it may break production. | Tôi lo là nó có thể làm hỏng production. |
| **be happy / glad to + V** | I'm **glad to** say the release is done. | Tôi vui mừng báo rằng đợt phát hành đã xong. |
| **be likely / unlikely to + V** | The build is **likely to** fail again. | Bản build có khả năng lại lỗi. |
| **It's important / essential to + V** | **It's important to** back up the data first. | Điều quan trọng là sao lưu dữ liệu trước. |
| **be not sure if / whether** | I'm **not sure if** it's safe to deploy. | Tôi không chắc triển khai có an toàn không. |

> Dùng **if / whether** (không dùng *that*) khi nghi ngờ hoặc hỏi có/không: *I'm not sure **whether** the migration has finished.*

## 4. Hội thoại mẫu

> **Lan (DevOps):** Hi team, the pipeline for version 2.4 is green. The code has been deployed to staging.
>
> **Tom (QA):** Great. I'll run the smoke tests now. Once they pass, I can sign off on the release.
>
> **Lan:** Perfect. Are you sure that the payment feature was tested properly?
>
> **Tom:** Yes. It was tested yesterday, and no regressions were found. But I'm not sure whether the database migration has finished.
>
> **Lan:** Let me check. ... It's done. We're ready to roll it out to production.
>
> **Minh (Manager):** Has the release been approved by the product owner?
>
> **Lan:** Yes, it was approved this morning. We'll deploy tonight to avoid downtime, and we'll release it to 10% of users first.
>
> **Minh:** Good. Please keep an eye on the error rate after the release.
>
> **Lan:** Of course. If we see a spike, we'll roll back to version 2.3 straight away.
>
> **Tom:** (later) The update is live and everything looks stable so far.
>
> **Minh:** Thanks, everyone, for working late. Let's hold a quick retrospective on Monday.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. rollback → **quay lui về bản trước**
2. staging → **môi trường thử nghiệm trước khi phát hành**
3. hotfix → **bản vá khẩn cấp**
4. changelog → **nhật ký thay đổi**
5. to go live → **chính thức chạy thật**

**Bài 2.** Chia động từ trong ngoặc ở dạng bị động:
1. The new version (deploy) to staging an hour ago. → **was deployed**
2. The release notes (not update) yet. → **have not been updated**
3. The hotfix (test) right now. → **is being tested**
4. The update (announce) on Friday. → **will be announced**

**Bài 3.** Chia động từ trong ngoặc (mệnh đề thời gian):
1. Once the tests (pass), we (deploy) to production. → **pass / will deploy**
2. I (tell) you as soon as the build (finish). → **will tell / finishes**
3. Don't merge until the pipeline (be) green. → **is**
4. After we (release) the update, we (monitor) the logs. → **release / will monitor**

**Bài 4.** Điền giới từ đúng (to / into / on / from / with / for):
1. Merge the feature branch ___ main. → **into**
2. We upgraded ___ version 2.3 ___ 2.4. → **from / to**
3. This service depends ___ the payment API. → **on**
4. Is the new version compatible ___ older browsers? → **with**
5. Who is responsible ___ the release? → **for**

**Bài 5.** Chọn đáp án đúng:
1. I'm (sure that / sure if) the tests will pass. → **sure that**
2. I'm not sure (that / whether) it's safe to deploy. → **whether**
3. We're ready (deploy / to deploy) right now. → **to deploy**
4. It's important (back up / to back up) the data first. → **to back up**

**Bài 6.** Sửa lỗi sai trong câu:
1. Once the tests will pass, we will deploy. → **Once the tests pass, we will deploy.**
2. The bug fixed yesterday. → **The bug was fixed yesterday.**
3. Please check the logs before to deploy. → **Please check the logs before deploying.**
4. Deploy the app in staging first. → **Deploy the app to staging first.**

**Bài 7.** Viết 4–5 câu thông báo trên kênh của nhóm về một đợt phát hành: nói bản mới đã được triển khai ở đâu, khi nào lên production, ai phê duyệt, và nhắc theo dõi sau phát hành (dùng ít nhất một câu bị động, một mệnh đề thời gian và một cấu trúc *be ready / be sure / not sure whether*).

→ **Mẫu:** Hi team, version 2.5 has been deployed to staging. It was approved by the product owner this morning. Once the smoke tests pass, we'll roll it out to production at 10 p.m. We're ready to go live, but I'm not sure whether the migration has finished, so I'll double-check. Please keep an eye on the error rate after the release.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: thuyết trình demo sản phẩm, hỗ trợ khách hàng qua chat/ticket, tuyển dụng nhân sự, viết CV và LinkedIn, họp với đối tác nước ngoài, quản lý ngân sách, DevOps và giám sát hệ thống, quản lý thay đổi và phê duyệt, đào tạo nội bộ...)
