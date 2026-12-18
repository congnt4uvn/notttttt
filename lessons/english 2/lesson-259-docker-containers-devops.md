# Bài 259: Docker, container và DevOps hằng ngày (Docker, Containers and Everyday DevOps)

> Ở **Bài 258** bạn đã quản trị máy chủ Linux bằng dòng lệnh. Bài này đi tiếp sang cách các nhóm IT **đóng gói và chạy ứng dụng bằng container**: build image, chạy container, đọc log, cấu hình biến môi trường, chia sẻ môi trường chạy giống nhau cho cả nhóm và trao đổi với đồng nghiệp bằng tiếng Anh.

## 1. Từ vựng

### Container và hạ tầng (containers and infrastructure)

| Tiếng Anh | Nghĩa |
|---|---|
| **container** | container (hộp chứa ứng dụng và mọi thứ nó cần để chạy) |
| **image** | image (bản mẫu để tạo container) |
| **Dockerfile** | tệp mô tả cách build image |
| **to build an image** | build (tạo) một image |
| **to pull / to push an image** | tải / đẩy một image |
| **registry** | kho lưu trữ image |
| **tag / version tag** | nhãn phiên bản |
| **volume** | ổ lưu dữ liệu gắn vào container |
| **port mapping** | ánh xạ cổng |
| **environment variable** | biến môi trường |
| **configuration file** | tệp cấu hình |
| **base image** | image gốc |
| **dependency** | thư viện / gói phụ thuộc |
| **cluster** | cụm máy chủ |
| **orchestration** | điều phối container (ví dụ Kubernetes) |

### Vận hành và triển khai (operations and deployment)

| Tiếng Anh | Nghĩa |
|---|---|
| **to run / to stop a container** | chạy / dừng container |
| **to restart a container** | khởi động lại container |
| **container logs** | log của container |
| **to crash / crash loop** | bị sập / sập lặp đi lặp lại |
| **health check** | kiểm tra tình trạng hoạt động |
| **resource limit** | giới hạn tài nguyên |
| **out of memory (OOM)** | hết bộ nhớ |
| **replica** | bản sao chạy song song |
| **to scale up / scale down** | tăng / giảm quy mô |
| **rolling update** | cập nhật cuốn chiếu (từng phần) |
| **to roll back** | quay lại phiên bản trước |
| **staging / production environment** | môi trường thử nghiệm / môi trường thật |
| **"works on my machine"** | "chạy được trên máy tôi" (câu đùa quen thuộc) |
| **consistent / reproducible** | nhất quán / có thể tái tạo |
| **lightweight** | nhẹ |

## 2. Mẫu câu

**Giải thích container là gì**
- A container packages the app with everything it needs to run. — Container đóng gói ứng dụng cùng mọi thứ nó cần để chạy.
- It works the same way on every machine. — Nó chạy giống nhau trên mọi máy.
- Containers are much lighter than virtual machines. — Container nhẹ hơn máy ảo rất nhiều.
- An image is like a template, and a container is a running copy of it. — Image giống như bản mẫu, còn container là bản sao đang chạy của nó.
- With Docker, you don't have to install everything by hand. — Với Docker, bạn không phải cài mọi thứ bằng tay.
- That's the easiest way to set up the same environment for everyone. — Đó là cách dễ nhất để dựng cùng một môi trường cho mọi người.
- Each service runs in its own container. — Mỗi dịch vụ chạy trong container riêng.
- Containers start in a few seconds. — Container khởi động trong vài giây.
- It solves the "works on my machine" problem. — Nó giải quyết vấn đề "chạy được trên máy tôi".
- Think of it as a small, isolated computer inside your computer. — Hãy coi nó như một máy tính nhỏ, tách biệt bên trong máy bạn.

**Build và chạy container**
- Let's build the image from the Dockerfile. — Hãy build image từ Dockerfile.
- Which base image are we using? — Chúng ta đang dùng base image nào?
- I've tagged the image as version 1.4. — Tôi đã gắn nhãn image là phiên bản 1.4.
- Pull the latest image from the registry. — Tải image mới nhất từ kho.
- Run the container and map port 8080 to port 80. — Chạy container và ánh xạ cổng 8080 sang cổng 80.
- Mount a volume so the data isn't lost. — Gắn một volume để dữ liệu không bị mất.
- Pass the database password as an environment variable. — Truyền mật khẩu cơ sở dữ liệu bằng biến môi trường.
- The build takes too long because the image is too big. — Build mất quá lâu vì image quá lớn.
- We should use a smaller base image. — Chúng ta nên dùng base image nhỏ hơn.
- Push the image to the registry when the build passes. — Đẩy image lên kho khi build thành công.

**Kiểm tra và xử lý sự cố container**
- Is the container still running? — Container vẫn đang chạy chứ?
- The container keeps restarting. — Container cứ khởi động lại liên tục.
- Let's check the container logs. — Hãy xem log của container.
- It must be a configuration problem. — Chắc là lỗi cấu hình.
- It can't be a network issue because other containers work. — Không thể là lỗi mạng vì các container khác vẫn chạy.
- It might have run out of memory. — Có thể nó đã hết bộ nhớ.
- The log says "exited with code 137". — Log báo "exited with code 137".
- The health check is failing. — Kiểm tra tình trạng đang thất bại.
- I was checking the logs when the container crashed again. — Tôi đang xem log thì container lại sập.
- I've been trying to fix this for two hours. — Tôi đã cố sửa việc này hai tiếng rồi.

**Triển khai và quy mô**
- We deploy a new version every Friday. — Chúng tôi triển khai phiên bản mới vào mỗi thứ Sáu.
- The rolling update won't cause any downtime. — Cập nhật cuốn chiếu sẽ không gây gián đoạn.
- We're running three replicas of the service. — Chúng tôi đang chạy ba bản sao của dịch vụ.
- Let's scale up to five replicas during the sale. — Hãy tăng lên năm bản sao trong đợt giảm giá.
- Traffic has been growing faster than we expected. — Lưu lượng tăng nhanh hơn chúng tôi dự đoán.
- If the new version fails, it rolls back automatically. — Nếu phiên bản mới lỗi, nó tự quay lại bản cũ.
- Test it on staging before it goes to production. — Hãy thử trên staging trước khi lên production.
- Who approved the release? — Ai đã duyệt bản phát hành?
- Don't deploy to production on a Friday afternoon. — Đừng triển khai lên production vào chiều thứ Sáu.
- The deployment finished at 6 p.m. without errors. — Việc triển khai kết thúc lúc 6 giờ chiều mà không có lỗi.

**Cấu hình, bảo mật và tài nguyên**
- Never store passwords inside the image. — Đừng bao giờ lưu mật khẩu bên trong image.
- Keep the secrets in a secure vault. — Hãy giữ các bí mật (secret) trong kho an toàn.
- Each container has a memory limit of 512 MB. — Mỗi container có giới hạn bộ nhớ 512 MB.
- There's not enough memory for the new service. — Không đủ bộ nhớ cho dịch vụ mới.
- Too many containers are running on one server. — Có quá nhiều container đang chạy trên một máy chủ.
- Please update the base image to fix the security issue. — Vui lòng cập nhật base image để vá lỗi bảo mật.
- Remove the images that we no longer use. — Xóa các image chúng ta không còn dùng.
- Make sure the configuration is the same in every environment. — Hãy đảm bảo cấu hình giống nhau ở mọi môi trường.
- This version is more secure than the previous one. — Phiên bản này an toàn hơn phiên bản trước.
- It's the most stable image we've ever built. — Đó là image ổn định nhất chúng tôi từng build.

**Trao đổi với đồng nghiệp trong nhóm**
- He said that the build had failed. — Anh ấy nói rằng build đã thất bại.
- She asked me whether I had pulled the latest image. — Cô ấy hỏi tôi đã tải image mới nhất chưa.
- The lead told us to use the same version tag. — Trưởng nhóm bảo chúng tôi dùng cùng nhãn phiên bản.
- Could you share your Dockerfile with me? — Bạn chia sẻ Dockerfile cho tôi được không?
- I'll add the setup steps to the README. — Tôi sẽ thêm các bước cài đặt vào README.
- Can you walk me through the deployment process? — Bạn hướng dẫn tôi quy trình triển khai được không?
- What's the difference between an image and a container? — Image và container khác nhau thế nào?
- I'm new to Docker, so please explain it simply. — Tôi mới dùng Docker, nên hãy giải thích đơn giản.
- It's much easier than I thought. — Nó dễ hơn tôi tưởng nhiều.
- Let's document this so the next person doesn't struggle. — Hãy ghi lại để người sau không phải vất vả.

**Họp và báo cáo trạng thái**
- We've been moving our services to containers since January. — Chúng tôi đã chuyển các dịch vụ sang container từ tháng Một.
- Half of the services have already been migrated. — Một nửa số dịch vụ đã được chuyển xong.
- Deployment time has dropped from an hour to five minutes. — Thời gian triển khai đã giảm từ một giờ xuống năm phút.
- The main challenge is learning the new tools. — Thách thức chính là học các công cụ mới.
- We need a bit more time to test everything. — Chúng tôi cần thêm chút thời gian để kiểm thử mọi thứ.
- There are a few risks we should discuss. — Có vài rủi ro chúng ta nên bàn.
- I suggest that we start with the least critical service. — Tôi đề xuất bắt đầu từ dịch vụ ít quan trọng nhất.
- The team needs some training before we go live. — Nhóm cần được đào tạo trước khi chúng ta chạy thật.
- If we containerize the app, new developers can start working on day one. — Nếu container hóa ứng dụng, lập trình viên mới có thể làm việc ngay từ ngày đầu.
- I'll send a summary after the meeting. — Tôi sẽ gửi bản tóm tắt sau cuộc họp.

## 3. Ngữ pháp

### a. Hiện tại hoàn thành tiếp diễn: have/has been + V-ing

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have/has been + V-ing** (việc kéo dài đến bây giờ) | I **have been fixing** this bug all morning. | Tôi đã sửa lỗi này cả buổi sáng. |
| **for + khoảng thời gian** | We**'ve been using** Docker **for** a year. | Chúng tôi dùng Docker được một năm. |
| **since + mốc thời gian** | The server **has been crashing since** Monday. | Máy chủ cứ sập từ thứ Hai. |
| **How long have you been ...?** | **How long have you been** waiting? | Bạn đã đợi bao lâu rồi? |
| **Nhấn mạnh kết quả nhìn thấy** | The build is slow. I**'ve been** testing it. | Build chậm. Tôi đang thử nó mà. |
| **Hoàn thành (kết quả) so với tiếp diễn** | I**'ve built** three images. / I**'ve been building** images. | Tôi đã build ba image. / Tôi đã build image suốt (nhấn mạnh quá trình). |

> Dùng **tiếp diễn** khi nhấn mạnh **quá trình / thời gian kéo dài**; dùng **hoàn thành đơn** khi nhấn mạnh **số lượng / kết quả**. Các động từ trạng thái như *know, have (sở hữu), want* **không** dùng tiếp diễn.

### b. Câu so sánh hơn và so sánh nhất

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **Tính từ ngắn + -er + than** | This image is **smaller than** the old one. | Image này nhỏ hơn cái cũ. |
| **more + tính từ dài + than** | It's **more secure than** the old version. | Nó an toàn hơn phiên bản cũ. |
| **the + tính từ ngắn + -est** | It's **the fastest** option. | Đó là lựa chọn nhanh nhất. |
| **the most + tính từ dài** | This is **the most stable** image. | Đây là image ổn định nhất. |
| **as + tính từ + as** | It's **as fast as** a virtual machine. | Nó nhanh bằng máy ảo. |
| **less / the least + tính từ** | It's **less complicated** than Kubernetes. | Nó ít phức tạp hơn Kubernetes. |
| **Bất quy tắc** | good → **better** → **the best**; bad → **worse** → **the worst** | tốt → tốt hơn → tốt nhất; xấu → tệ hơn → tệ nhất |
| **much / a lot / slightly + so sánh hơn** | It's **much easier** than I thought. | Nó dễ hơn tôi tưởng nhiều. |

> Tính từ **1 âm tiết** thêm **-er / -est** (*fast → faster*); tính từ **từ 2 âm tiết trở lên** dùng **more / the most** (*secure → more secure*). Nếu muốn nhấn mạnh mức chênh lệch, dùng **much / a lot / slightly** trước so sánh hơn, **không** dùng *very*.

### c. Suy đoán nguyên nhân: must / might / could / can't + động từ

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **must be** (gần như chắc chắn) | It **must be** a configuration problem. | Chắc chắn là lỗi cấu hình. |
| **might / may / could be** (có thể) | It **might be** a memory issue. | Có thể là vấn đề bộ nhớ. |
| **can't be** (không thể) | It **can't be** the network. | Không thể là mạng. |
| **must have + V3** (suy đoán quá khứ) | Someone **must have changed** the settings. | Chắc ai đó đã đổi cài đặt. |
| **might have + V3** | It **might have run** out of memory. | Có thể nó đã hết bộ nhớ. |
| **can't have + V3** | I **can't have deleted** it. I didn't touch it. | Không thể là tôi xóa. Tôi đâu có đụng vào. |

> Cách nói độ chắc chắn: **must** (khoảng 90%) > **might / could** (khoảng 50%) > **can't** (gần như 0%). Chỉ dùng **can't** để suy đoán điều **không thể**; dạng phủ định của *must* trong suy đoán là **can't**, không phải *mustn't*.

### d. Quá khứ tiếp diễn và quá khứ đơn: while / when

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **was/were + V-ing** (đang diễn ra trong quá khứ) | I **was reading** the logs. | Tôi đang đọc log. |
| **When + quá khứ đơn, quá khứ tiếp diễn** | **When** the alert came, I **was having** lunch. | Khi cảnh báo đến, tôi đang ăn trưa. |
| **While + quá khứ tiếp diễn, quá khứ đơn** | **While** I **was deploying**, the server **crashed**. | Trong lúc tôi đang triển khai thì máy chủ sập. |
| **Hai việc song song** | He **was fixing** the bug while I **was updating** the docs. | Anh ấy sửa lỗi trong khi tôi cập nhật tài liệu. |
| **Hỏi** | What **were** you **doing** when it failed? | Bạn đang làm gì khi nó lỗi? |
| **Phủ định** | We **weren't using** containers then. | Lúc đó chúng tôi chưa dùng container. |

> **Quá khứ tiếp diễn** là việc **đang diễn ra (nền)**; **quá khứ đơn** là việc **xảy ra chen vào**. Cả hai việc đều ngắn và nối tiếp nhau thì dùng quá khứ đơn: *The build finished, and then I pushed the image.*

### e. Câu tường thuật (Reported speech): lùi thì

| Câu gốc | Câu tường thuật | Nghĩa |
|---|---|---|
| "The build **failed**." | He said (that) the build **had failed**. | Anh ấy nói build đã thất bại. |
| "I **am** testing it." | She said she **was testing** it. | Cô ấy nói đang thử nó. |
| "I **will** deploy tonight." | He said he **would** deploy tonight. | Anh ấy nói sẽ triển khai tối nay. |
| "Have you **pulled** the image?" | She asked **if / whether** I **had pulled** the image. | Cô ấy hỏi tôi đã tải image chưa. |
| "Where **is** the file?" | He asked where the file **was**. | Anh ấy hỏi tệp ở đâu. |
| "**Use** the same tag." | He told us **to use** the same tag. | Anh ấy bảo chúng tôi dùng cùng nhãn. |
| "**Don't** deploy today." | She told me **not to deploy** today. | Cô ấy bảo tôi đừng triển khai hôm nay. |

> Khi tường thuật, **lùi một thì** (*is → was; will → would; failed → had failed*) và đổi đại từ, trạng từ (*today → that day*). Câu hỏi tường thuật dùng **trật tự câu thường** (không đảo): *He asked where the file **was*** (không phải *where was the file*).

### f. Lượng từ: much / many / enough / too / a few / a little

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **many + danh từ đếm được số nhiều** | **Too many** containers are running. | Quá nhiều container đang chạy. |
| **much + danh từ không đếm được** | We don't have **much** memory. | Chúng ta không có nhiều bộ nhớ. |
| **a lot of / lots of** (cả hai loại) | It uses **a lot of** memory. | Nó dùng rất nhiều bộ nhớ. |
| **too + tính từ / too much, too many** | The image is **too big**. | Image quá lớn. |
| **enough + danh từ / tính từ + enough** | There's **enough** disk space. / It's fast **enough**. | Đủ dung lượng ổ đĩa. / Nó đủ nhanh. |
| **a few / a little** (một ít, đủ dùng) | I have **a few** ideas. / We need **a little** time. | Tôi có vài ý tưởng. / Chúng tôi cần chút thời gian. |
| **few / little** (rất ít, gần như không đủ) | We have **little** time left. | Chúng ta còn rất ít thời gian. |

> Danh từ **đếm được** (*container, image, server*) dùng **many / a few / few**; danh từ **không đếm được** (*memory, time, traffic, data*) dùng **much / a little / little**. **Too** mang nghĩa **quá mức, tiêu cực**; **enough** mang nghĩa **vừa đủ**; **enough** đứng **sau** tính từ nhưng **trước** danh từ.

## 4. Hội thoại mẫu

**Giải thích Docker cho người mới:**

> **Hana (Junior):** Tom, I'm new to Docker. What's the difference between an image and a container?
>
> **Tom (DevOps):** An image is like a template. A container is a running copy of that image.
>
> **Hana:** So why do we use containers?
>
> **Tom:** They work the same way on every machine, so we don't hear "it works on my machine" anymore.
>
> **Hana:** That sounds much easier than installing everything by hand.
>
> **Tom:** It is. Also, containers are lighter than virtual machines and start in a few seconds.

**Container cứ khởi động lại liên tục:**

> **Nam:** The payment container keeps restarting. I've been looking at it for two hours.
>
> **Tom:** Let's check the logs. What does it say?
>
> **Nam:** It says "exited with code 137".
>
> **Tom:** That must be an out-of-memory error. What's the memory limit?
>
> **Nam:** 512 MB. It's probably too small for the new version.
>
> **Tom:** Increase the limit to 1 GB and restart it. It can't be a network problem, because the other containers are fine.
>
> **Nam:** Done. The health check is passing now. Thanks!

**Chạy container đầu tiên:**

> **Tom:** First, pull the latest image from the registry.
>
> **Hana:** Okay. Now what?
>
> **Tom:** Run the container and map port 8080 to port 80.
>
> **Hana:** Should I put the database password in the command?
>
> **Tom:** No, never store passwords in the image. Pass them as environment variables instead.
>
> **Hana:** Got it. I can open the site in my browser now.
>
> **Tom:** Great. Mount a volume next time so the data isn't lost.

**Kể lại sự cố khi triển khai:**

> **Lan (Manager):** What happened during the deployment yesterday?
>
> **Nam:** While I was deploying the new version, the server crashed.
>
> **Lan:** What did the logs show?
>
> **Nam:** They showed that someone had changed the configuration file.
>
> **Lan:** It might have been a manual change. Did anyone tell you about it?
>
> **Nam:** Tom said that he hadn't touched it. We rolled back, and the service was back in five minutes.
>
> **Lan:** Good. From now on, let's make sure the configuration is the same in every environment.

**Truyền đạt lại lời đồng nghiệp:**

> **Hana:** Did you talk to Tom about the build?
>
> **Nam:** Yes. He said that the build had failed because of a missing dependency.
>
> **Hana:** What did he tell us to do?
>
> **Nam:** He told us to use the same version tag and to rebuild the image.
>
> **Hana:** He also asked whether we had pulled the latest base image.
>
> **Nam:** I'll check that now. I'll update the README so that nobody forgets.

**Họp tiến độ chuyển sang container:**

> **Lan:** How long have you been moving the services to containers?
>
> **Tom:** We've been working on it since January. Half of the services have already been migrated.
>
> **Lan:** What has changed so far?
>
> **Tom:** Deployment time has dropped from an hour to five minutes, and it's more stable than before.
>
> **Lan:** What's the main challenge?
>
> **Tom:** The team needs some training. I suggest that we start with the least critical service.
>
> **Lan:** Good plan. Please send me a summary after the meeting.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. image → **bản mẫu để tạo container**
2. registry → **kho lưu trữ image**
3. volume → **ổ lưu dữ liệu gắn vào container**
4. replica → **bản sao chạy song song**
5. rolling update → **cập nhật cuốn chiếu**
6. health check → **kiểm tra tình trạng hoạt động**

**Bài 2.** Chia động từ đúng (hiện tại hoàn thành tiếp diễn):
1. We ___ (use) Docker for a year. → **have been using**
2. The server ___ (crash) since Monday. → **has been crashing**
3. How long ___ you ___ (wait)? → **have / been waiting**
4. She ___ (test) the new image all morning. → **has been testing**
5. I ___ (try) to fix this bug for two hours. → **have been trying**
6. They ___ (move) services to containers since January. → **have been moving**

**Bài 3.** Điền dạng so sánh đúng của tính từ trong ngoặc:
1. This image is ___ than the old one. (small) → **smaller**
2. It's ___ than the old version. (secure) → **more secure**
3. This is ___ image we've ever built. (stable) → **the most stable**
4. Docker is ___ than I thought. (easy) → **easier**
5. This is ___ option. (fast) → **the fastest**
6. The new build is ___ than the old one. (bad) → **worse**

**Bài 4.** Chọn must / might / can't cho đúng ý:
1. The log says exit code 137, so it ___ be an out-of-memory error. (gần như chắc chắn) → **must**
2. Other containers work, so it ___ be a network problem. (không thể) → **can't**
3. I'm not sure, but it ___ be a disk issue. (có thể) → **might**
4. The settings are different, so someone ___ have changed them. (chắc chắn) → **must**
5. I didn't touch the file, so I ___ have deleted it. (không thể) → **can't**
6. It ___ have run out of memory, but I need to check. (có thể) → **might**

**Bài 5.** Chuyển sang câu tường thuật:
1. "The build failed." → He said that ___. → **the build had failed**
2. "I will deploy tonight." → She said that ___. → **she would deploy tonight**
3. "Have you pulled the image?" → He asked me ___. → **if / whether I had pulled the image**
4. "Where is the file?" → She asked ___. → **where the file was**
5. "Use the same tag." → The lead told us ___. → **to use the same tag**
6. "Don't deploy today." → Tom told me ___. → **not to deploy today**

**Bài 6.** Chọn đáp án đúng trong ngoặc:
1. Too (many / much) containers are running on one server. → **many**
2. We don't have (many / much) memory. → **much**
3. There isn't (enough memory / memory enough) for the new service. → **enough memory**
4. The image is (too big / big too). → **too big**
5. We have (few / a few) ideas, so let's discuss them. → **a few**
6. While I (deployed / was deploying), the server crashed. → **was deploying**

**Bài 7.** Viết tự do: bạn giải thích Docker cho một đồng nghiệp văn phòng chưa biết gì về IT. Hãy viết 5-6 câu: (1) container là gì, (2) vì sao nó hữu ích (dùng một câu so sánh), (3) một lời khuyên về bảo mật.
→ **Mẫu:** A container packages the app with everything it needs to run. It works the same way on every machine, so it solves the "works on my machine" problem. Containers are much lighter than virtual machines, and they start in a few seconds. With Docker, new team members can set up the environment faster than before. You should never store passwords inside the image. Keep them in a secure vault instead.
