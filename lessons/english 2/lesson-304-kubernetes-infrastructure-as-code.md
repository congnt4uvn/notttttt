# Bài 304: Kubernetes và hạ tầng dưới dạng mã (Kubernetes & Infrastructure as Code)

> Ở **Bài 303** bạn đã học về lương, phúc lợi và chính sách nhân sự. Bài này giúp bạn **nói về cụm container (Kubernetes)**, **mô tả hạ tầng bằng mã (Terraform, YAML)**, **triển khai, mở rộng và xử lý sự cố**, **viết runbook theo từng bước** và **trao đổi với đồng nghiệp DevOps** bằng tiếng Anh.

## 1. Từ vựng

### Kubernetes cơ bản

| Tiếng Anh | Nghĩa |
|---|---|
| **cluster** | cụm máy chủ |
| **node** | nút (một máy trong cụm) |
| **pod** | đơn vị nhỏ nhất chạy container trong Kubernetes |
| **container image** | ảnh container |
| **deployment** | đối tượng quản lý việc triển khai và số bản sao |
| **service** | dịch vụ (điểm truy cập ổn định tới các pod) |
| **namespace** | không gian tên (chia tách tài nguyên) |
| **ingress** | cổng vào (định tuyến lưu lượng từ ngoài vào) |
| **replica** | bản sao |
| **config map** | tập cấu hình |
| **secret** | thông tin bí mật (mật khẩu, khóa) |
| **volume** | ổ lưu trữ gắn vào pod |

### Hạ tầng dưới dạng mã (IaC)

| Tiếng Anh | Nghĩa |
|---|---|
| **infrastructure as code (IaC)** | hạ tầng dưới dạng mã |
| **provision** | cấp phát, dựng tài nguyên |
| **manifest** | tệp khai báo (YAML) |
| **template** | mẫu |
| **module** | mô-đun dùng lại được |
| **state file** | tệp lưu trạng thái hạ tầng |
| **drift** | sai lệch giữa mã và hạ tầng thực tế |
| **plan** | bản xem trước các thay đổi |
| **apply** | áp dụng thay đổi |
| **destroy** | xóa tài nguyên |
| **variable** | biến |
| **environment (dev / staging / prod)** | môi trường (phát triển / thử nghiệm / thật) |

### Vận hành và mở rộng

| Tiếng Anh | Nghĩa |
|---|---|
| **scale up / scale down** | mở rộng / thu hẹp quy mô |
| **autoscaling** | tự động co giãn |
| **load balancer** | bộ cân bằng tải |
| **rolling update** | cập nhật cuốn chiếu (từng phần) |
| **health check** | kiểm tra tình trạng hoạt động |
| **resource limit** | giới hạn tài nguyên |
| **crash loop** | lỗi khởi động lặp đi lặp lại |
| **out of memory (OOM)** | hết bộ nhớ |
| **logs** | nhật ký |
| **restart** | khởi động lại |
| **evict** | đuổi (pod) khỏi node |
| **self-healing** | tự phục hồi |

### Quy trình làm việc

| Tiếng Anh | Nghĩa |
|---|---|
| **runbook** | tài liệu hướng dẫn vận hành từng bước |
| **pipeline** | chuỗi tự động hóa (CI/CD) |
| **peer review** | đồng nghiệp xem xét |
| **approve / reject** | duyệt / từ chối |
| **idempotent** | chạy nhiều lần vẫn cho cùng kết quả |
| **immutable** | bất biến (không sửa tại chỗ) |
| **reproducible** | có thể tái lập |
| **manual change** | thay đổi thủ công |
| **hard-coded** | viết cứng trong mã |
| **best practice** | thực hành tốt nhất |
| **dependency** | phần phụ thuộc |
| **rollout** | đợt triển khai |

### Cách diễn đạt thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **to spin up** | dựng nhanh (máy chủ, môi trường) |
| **to tear down** | gỡ bỏ, dỡ môi trường |
| **to bring something back up** | khôi phục lại cho chạy |
| **to keep an eye on** | để mắt, theo dõi |
| **to double-check** | kiểm tra lại cho chắc |
| **to roll out** | triển khai dần |
| **it works on my machine** | chạy được trên máy tôi (câu đùa quen thuộc) |
| **a single point of failure** | điểm lỗi duy nhất |

## 2. Mẫu câu

**Nói về cụm và pod**
- How many nodes are in the production cluster? — Cụm production có bao nhiêu node?
- Which namespace is the payment service in? — Dịch vụ thanh toán nằm trong namespace nào?
- The pod keeps restarting. — Pod cứ khởi động lại liên tục.
- Three replicas are running at the moment. — Hiện có ba bản sao đang chạy.
- The service is exposed through an ingress. — Dịch vụ được mở ra ngoài qua ingress.
- Passwords should be stored as secrets, not in the config map. — Mật khẩu nên lưu dạng secret, không lưu trong config map.
- The new image has been pushed to the registry. — Ảnh mới đã được đẩy lên kho.
- Which version of the image is deployed in staging? — Phiên bản ảnh nào đang được triển khai ở staging?

**Hạ tầng dưới dạng mã**
- We define all our infrastructure as code. — Chúng tôi khai báo toàn bộ hạ tầng bằng mã.
- Please run the plan first and share the output. — Hãy chạy plan trước và gửi kết quả.
- The plan shows that two resources will be destroyed. — Bản plan cho thấy hai tài nguyên sẽ bị xóa.
- Don't apply anything until the review is finished. — Đừng áp dụng gì cho đến khi xem xét xong.
- Someone made a manual change, so the state has drifted. — Có người sửa thủ công nên trạng thái đã bị lệch.
- The database password is hard-coded in the template. — Mật khẩu cơ sở dữ liệu bị viết cứng trong mẫu.
- Let's move this part into a reusable module. — Hãy chuyển phần này thành mô-đun dùng lại được.
- The state file is stored remotely and locked during changes. — Tệp trạng thái lưu từ xa và bị khóa khi thay đổi.

**Triển khai và mở rộng**
- We are rolling out the update in stages. — Chúng tôi đang triển khai bản cập nhật theo từng giai đoạn.
- The rolling update takes about ten minutes. — Cập nhật cuốn chiếu mất khoảng mười phút.
- Can we spin up a temporary environment for testing? — Chúng ta dựng môi trường tạm để kiểm thử được không?
- Let's scale up to five replicas before the sale starts. — Hãy mở rộng lên năm bản sao trước khi đợt khuyến mãi bắt đầu.
- Autoscaling adds more pods when the CPU usage is high. — Tự động co giãn thêm pod khi CPU cao.
- Remember to tear down the test environment afterwards. — Nhớ gỡ môi trường thử nghiệm sau đó.
- The load balancer sends traffic only to healthy pods. — Bộ cân bằng tải chỉ gửi lưu lượng tới các pod khỏe.
- If the health check fails, the pod will be restarted automatically. — Nếu kiểm tra tình trạng thất bại, pod sẽ tự khởi động lại.

**Xử lý sự cố**
- The pod is in a crash loop. Let's check the logs. — Pod đang bị lỗi khởi động lặp lại. Hãy xem nhật ký.
- It looks like the container ran out of memory. — Có vẻ container đã hết bộ nhớ.
- The memory limit may be too low. — Giới hạn bộ nhớ có thể quá thấp.
- Has anything changed since the last deployment? — Có gì thay đổi kể từ lần triển khai trước không?
- I rolled back to the previous version, and everything is back to normal. — Tôi đã quay về bản trước và mọi thứ trở lại bình thường.
- The node was full, so some pods were evicted. — Node bị đầy nên một số pod bị đuổi đi.
- We have only one database node, which is a single point of failure. — Chúng ta chỉ có một node cơ sở dữ liệu, đó là điểm lỗi duy nhất.
- Could you keep an eye on the dashboard while I restart the service? — Bạn theo dõi bảng điều khiển giúp tôi trong lúc tôi khởi động lại dịch vụ nhé?

**Quy trình và review**
- Every change must go through a pull request. — Mọi thay đổi phải qua pull request.
- Could you review my Terraform changes? — Bạn xem giúp thay đổi Terraform của tôi được không?
- I'll approve it once the pipeline is green. — Tôi sẽ duyệt khi pipeline xanh.
- Please add the steps to the runbook. — Vui lòng thêm các bước vào runbook.
- Direct changes to production are not allowed. — Không được phép thay đổi trực tiếp lên production.
- This script is idempotent, so it is safe to run twice. — Script này idempotent nên chạy hai lần vẫn an toàn.
- We want the environments to be reproducible. — Chúng tôi muốn các môi trường có thể tái lập.
- Let's double-check the variables before we apply. — Hãy kiểm tra lại các biến trước khi áp dụng.

**Hướng dẫn từng bước (runbook)**
- First, log in to the cluster. — Đầu tiên, đăng nhập vào cụm.
- Then check the status of all pods. — Sau đó kiểm tra trạng thái của mọi pod.
- Once the new pods are ready, the old ones will be removed. — Khi pod mới sẵn sàng, pod cũ sẽ bị gỡ.
- After that, update the version number in the manifest. — Sau đó, cập nhật số phiên bản trong tệp manifest.
- Finally, confirm that the website is working. — Cuối cùng, xác nhận trang web hoạt động.
- Be careful not to delete the production namespace. — Cẩn thận đừng xóa namespace production.
- Do not skip the backup step. — Đừng bỏ qua bước sao lưu.
- Make sure you are working in the right environment. — Hãy chắc chắn bạn đang làm đúng môi trường.

**Trao đổi trong nhóm**
- Why did we choose Kubernetes instead of virtual machines? — Vì sao chúng ta chọn Kubernetes thay vì máy ảo?
- It saves time because we don't have to configure servers by hand. — Nó tiết kiệm thời gian vì không phải cấu hình máy chủ bằng tay.
- The more services we add, the harder it is to manage them. — Càng thêm nhiều dịch vụ, việc quản lý càng khó.
- We use autoscaling so that we don't pay for unused servers. — Chúng tôi dùng tự động co giãn để không phải trả tiền cho máy chủ không dùng.
- In order to reduce cost, we shut down staging at night. — Để giảm chi phí, chúng tôi tắt staging vào ban đêm.
- I'd suggest using a module rather than copying the code. — Tôi đề xuất dùng mô-đun thay vì sao chép mã.
- It works on my machine, but not in the cluster. — Chạy được trên máy tôi nhưng không chạy trong cụm.
- Could you walk me through the setup? — Bạn hướng dẫn tôi qua cách thiết lập được không?

## 3. Ngữ pháp

### a. Câu mệnh lệnh và từ nối thứ tự trong hướng dẫn (runbook)

| Từ nối | Ví dụ | Nghĩa |
|---|---|---|
| **First, / To begin with,** | **First,** back up the database. | Đầu tiên, sao lưu cơ sở dữ liệu. |
| **Then / Next,** | **Next,** run the plan. | Tiếp theo, chạy plan. |
| **After that,** | **After that,** apply the changes. | Sau đó, áp dụng thay đổi. |
| **Once + mệnh đề** | **Once** the pods are ready, test the site. | Khi pod sẵn sàng, hãy kiểm tra trang. |
| **Before + V-ing** | Check the logs **before restarting**. | Xem nhật ký trước khi khởi động lại. |
| **Finally,** | **Finally,** close the ticket. | Cuối cùng, đóng ticket. |
| **Do not / Never + V** | **Never** edit the production state file. | Không bao giờ sửa tệp trạng thái production. |
| **Make sure (that) ...** | **Make sure** you have access. | Hãy chắc chắn bạn có quyền truy cập. |

> Câu mệnh lệnh dùng **động từ nguyên mẫu không to**, không có chủ ngữ: *Restart the pod.* Lịch sự hơn thì thêm **please**.
>
> Sau **once / when / after / as soon as** dùng **hiện tại đơn**, không dùng *will*: ✗ *Once the pods will be ready* → ✓ *Once the pods **are** ready*.
>
> Sau **before / after** (giới từ) dùng **V-ing**: ✗ *before to restart* → ✓ *before **restarting***.

### b. Bị động với động từ khuyết thiếu: should / must / can / will + be + V3

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **will be + V3** | The old pods **will be removed**. | Pod cũ sẽ bị gỡ. |
| **should be + V3** | Secrets **should be encrypted**. | Secret nên được mã hóa. |
| **must be + V3** | Every change **must be reviewed**. | Mọi thay đổi phải được xem xét. |
| **can / could be + V3** | The cluster **can be scaled** easily. | Cụm có thể mở rộng dễ dàng. |
| **may / might be + V3** | The pod **might be evicted**. | Pod có thể bị đuổi khỏi node. |
| **has / have been + V3** | The image **has been updated**. | Ảnh đã được cập nhật. |
| **is being + V3** | The cluster **is being upgraded**. | Cụm đang được nâng cấp. |

> Dùng bị động khi **đối tượng bị tác động quan trọng hơn người làm**, rất phổ biến trong tài liệu kỹ thuật và thông báo: *The service was restarted.*
>
> Dạng phủ định: **should not / cannot be + V3**: *Passwords **should not be stored** in plain text.*
>
> Dạng câu hỏi: **Can the cluster be scaled?** (đảo động từ khuyết thiếu lên trước chủ ngữ).

### c. Chỉ mục đích: to / in order to / so that

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **to + V** | We use modules **to save** time. | Chúng tôi dùng mô-đun để tiết kiệm thời gian. |
| **in order to + V** | **In order to reduce** cost, we scale down at night. | Để giảm chi phí, chúng tôi thu hẹp vào ban đêm. |
| **so as not to + V** | Take a backup **so as not to lose** data. | Sao lưu để không mất dữ liệu. |
| **so that + mệnh đề** | We use autoscaling **so that** the site stays online. | Chúng tôi dùng tự động co giãn để trang luôn hoạt động. |
| **so that + can / will** | Write a runbook **so that** others **can** follow it. | Viết runbook để người khác có thể làm theo. |
| **for + V-ing / danh từ** | This tool is **for deploying** apps. | Công cụ này dùng để triển khai ứng dụng. |

> **to V / in order to V** dùng khi **cùng một chủ ngữ**; **so that** dùng được khi **chủ ngữ khác nhau**.
>
> Phủ định: ✗ *in order to not lose* (ít tự nhiên) → ✓ ***in order not to** lose* / ***so as not to** lose*.
>
> **for + V-ing** nói về **chức năng của vật**; **to V** nói về **mục đích của người**: *We use Terraform **to create** servers.* / *Terraform is **for creating** servers.*

### d. Động từ + V-ing hay to V: remember / forget / stop / try

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **remember to + V** | **Remember to tear down** the test environment. | Nhớ gỡ môi trường thử nghiệm (việc cần làm). |
| **remember + V-ing** | I **remember deleting** that file. | Tôi nhớ đã xóa tệp đó (việc đã làm). |
| **forget to + V** | I **forgot to save** the state file. | Tôi quên lưu tệp trạng thái. |
| **stop + V-ing** | Please **stop deploying** to production. | Hãy ngừng triển khai lên production. |
| **stop to + V** | He **stopped to check** the logs. | Anh ấy dừng lại để xem nhật ký. |
| **try + V-ing** | **Try restarting** the pod. | Thử khởi động lại pod xem (thử nghiệm). |
| **try to + V** | I'll **try to fix** it today. | Tôi sẽ cố gắng sửa hôm nay. |
| **avoid / suggest + V-ing** | I **suggest using** a module. | Tôi đề xuất dùng mô-đun. |

> **to V** = việc **sắp/cần làm**; **V-ing** = việc **đã xảy ra** hoặc **đang thử**: *Remember to lock* (nhớ khóa) ≠ *Remember locking* (nhớ là đã khóa).
>
> Các động từ **avoid, suggest, recommend, consider, finish, keep** luôn theo sau bởi **V-ing**: ✗ *I suggest to use* → ✓ *I suggest **using***.

### e. So sánh kép: the more ..., the more ...

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **The + so sánh hơn, the + so sánh hơn** | **The more** pods we add, **the higher** the cost. | Càng thêm nhiều pod, chi phí càng cao. |
| **The + tính từ ngắn-er, the + tính từ ngắn-er** | **The bigger** the cluster, **the harder** it is to manage. | Cụm càng lớn càng khó quản lý. |
| **The + more + tính từ dài, the + more + tính từ dài** | **The more complex** the system, **the more risky** the change. | Hệ thống càng phức tạp, thay đổi càng rủi ro. |
| **The sooner, the better** | Fix it now. **The sooner, the better.** | Sửa ngay đi, càng sớm càng tốt. |
| **as ... as** | The staging cluster is **as large as** production. | Cụm staging lớn bằng production. |
| **not as ... as** | Dev is **not as stable as** prod. | Dev không ổn định bằng prod. |

> Cả hai vế đều bắt đầu bằng **the + so sánh hơn**, ngăn bằng dấu phẩy.
>
> Có thể dùng với danh từ: ***The more** traffic we get, **the more** servers we need.*
>
> Với tính từ ngắn dùng **-er**: *faster, bigger, cheaper*; tính từ dài dùng **more**: *more reliable, more expensive*.

## 4. Hội thoại mẫu

**Pod bị lỗi khởi động lặp lại:**

> **Lan:** The payment pod keeps restarting. Could you take a look?
>
> **Minh:** Sure. Let me check the logs first.
>
> **Minh:** It looks like the container ran out of memory.
>
> **Lan:** Has anything changed since the last deployment?
>
> **Minh:** Yes, the traffic has increased. I'll raise the memory limit and try restarting it.

**Review thay đổi Terraform:**

> **Nam:** Could you review my Terraform changes?
>
> **Hà:** Sure. Did you run the plan?
>
> **Nam:** Yes. The plan shows that one resource will be destroyed.
>
> **Hà:** Please double-check that before we apply. We mustn't lose the production database.
>
> **Nam:** Good catch. I'll fix it and push again.
>
> **Hà:** Great. I'll approve it once the pipeline is green.

**Mở rộng trước đợt khuyến mãi:**

> **Manager:** The sale starts on Friday. Are we ready?
>
> **Tom:** Not yet. I'd like to scale up to five replicas so that the site can handle more traffic.
>
> **Manager:** Is autoscaling enabled?
>
> **Tom:** Yes, but I want extra capacity in order to avoid delays.
>
> **Manager:** Okay. Remember to scale down afterwards to reduce cost.

**Môi trường bị lệch cấu hình (drift):**

> **Hà:** The staging cluster behaves differently from production.
>
> **Nam:** Someone may have made a manual change.
>
> **Hà:** That would explain the drift. The state file doesn't match the real servers.
>
> **Nam:** Let's run the plan and apply the code again. Direct changes should not be allowed.

**Hướng dẫn đồng nghiệp mới:**

> **Minh:** Could you walk me through the deployment process?
>
> **Lan:** Of course. First, merge your pull request. Then the pipeline builds the image.
>
> **Minh:** What happens after that?
>
> **Lan:** Once the image is ready, the rolling update starts. Finally, check that all pods are healthy.

**Họp bàn về lựa chọn kiến trúc:**

> **Tom:** Why did we choose Kubernetes instead of virtual machines?
>
> **Lan:** It saves time because we don't have to configure servers by hand.
>
> **Tom:** But the more services we add, the harder it is to manage them.
>
> **Lan:** True. That's why I suggest using modules rather than copying the code.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. cluster → **cụm máy chủ**
2. replica → **bản sao**
3. rolling update → **cập nhật cuốn chiếu**
4. drift → **sai lệch giữa mã và hạ tầng thực tế**
5. runbook → **tài liệu hướng dẫn vận hành từng bước**
6. single point of failure → **điểm lỗi duy nhất**

**Bài 2.** Viết lại câu ở thể bị động:
1. We must review every change. → **Every change must be reviewed.**
2. They will remove the old pods. → **The old pods will be removed.**
3. Someone has updated the image. → **The image has been updated.**
4. You should not store passwords in plain text. → **Passwords should not be stored in plain text.**
5. We can scale the cluster easily. → **The cluster can be scaled easily.**

**Bài 3.** Điền **to / in order to / so that / for / so as not to**:
1. We use modules ___ save time. → **to** (hoặc **in order to**)
2. Write a runbook ___ others can follow it. → **so that**
3. Take a backup ___ lose data. → **so as not to**
4. This tool is ___ deploying apps. → **for**
5. ___ reduce cost, we shut down staging at night. → **In order to**

**Bài 4.** Chọn dạng đúng của động từ trong ngoặc:
1. Remember ___ the test environment afterwards. (tear down) → **to tear down**
2. I suggest ___ a module. (use) → **using**
3. Please stop ___ to production. (deploy) → **deploying**
4. Try ___ the pod if it freezes. (restart) → **restarting**
5. I forgot ___ the state file. (save) → **to save**

**Bài 5.** Hoàn thành câu với so sánh kép (the more ..., the ...):
1. We add more pods. The cost is higher. → **The more pods we add, the higher the cost is.**
2. The cluster is bigger. It is harder to manage. → **The bigger the cluster is, the harder it is to manage.**
3. We fix the bug sooner. It is better. → **The sooner we fix the bug, the better.**
4. The system is more complex. The change is riskier. → **The more complex the system is, the riskier the change is.**

**Bài 6.** Viết tự do: Viết 4-5 câu hướng dẫn đồng nghiệp mới cách triển khai một bản cập nhật lên Kubernetes (dùng First, Then, Once, Finally).
→ **Mẫu:** First, merge your pull request after it has been approved. Then the pipeline builds a new image and pushes it to the registry. Once the image is ready, update the version number in the manifest and apply the change. The rolling update will start automatically. Finally, check the logs and make sure all pods are healthy.
