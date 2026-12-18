# Bài 241: Hạ tầng mạng và máy chủ, xử lý sự cố kết nối (Network and Server Troubleshooting)

## 1. Từ vựng

### Mạng và kết nối

| Tiếng Anh | Nghĩa |
|---|---|
| **network** | mạng |
| **Wi-Fi / wireless** | mạng không dây |
| **router** | bộ định tuyến (router) |
| **switch** | bộ chuyển mạch |
| **firewall** | tường lửa |
| **VPN (virtual private network)** | mạng riêng ảo |
| **IP address** | địa chỉ IP |
| **DNS** | hệ thống phân giải tên miền |
| **bandwidth** | băng thông |
| **latency / lag** | độ trễ |
| **packet loss** | mất gói tin |
| **connection** | kết nối |
| **signal** | tín hiệu |
| **cable** | dây cáp |

### Máy chủ và hạ tầng

| Tiếng Anh | Nghĩa |
|---|---|
| **server** | máy chủ |
| **data center** | trung tâm dữ liệu |
| **uptime / downtime** | thời gian hoạt động / thời gian ngừng hoạt động |
| **load / traffic** | tải / lưu lượng truy cập |
| **CPU / memory (RAM)** | bộ xử lý / bộ nhớ |
| **disk space** | dung lượng ổ đĩa |
| **bottleneck** | điểm nghẽn |
| **load balancer** | bộ cân bằng tải |
| **patch / firmware** | bản vá / phần mềm điều khiển thiết bị |
| **configuration** | cấu hình |
| **log file** | tệp nhật ký |
| **remote access** | truy cập từ xa |
| **maintenance window** | khung giờ bảo trì |

### Động từ thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **to connect to** | kết nối với |
| **to disconnect** | ngắt kết nối |
| **to reboot / restart** | khởi động lại |
| **to ping** | kiểm tra kết nối bằng lệnh ping |
| **to reset** | đặt lại |
| **to configure** | cấu hình |
| **to time out** | hết thời gian chờ |
| **to drop** | rớt (kết nối) |
| **to block / allow** | chặn / cho phép |
| **to restore** | khôi phục |
| **to troubleshoot** | xử lý sự cố, tìm lỗi |
| **to slow down** | chạy chậm lại |

## 2. Mẫu câu

**Báo sự cố mạng**
- I can't connect to the Wi-Fi. — Tôi không kết nối được Wi-Fi.
- The internet seems to be very slow today. — Hôm nay mạng có vẻ rất chậm.
- My VPN keeps disconnecting every few minutes. — VPN của tôi cứ ngắt kết nối vài phút một lần.
- I can open some websites, but not others. — Tôi mở được một số trang web, nhưng không mở được trang khác.
- The connection drops whenever I join a video call. — Kết nối bị rớt mỗi khi tôi vào cuộc gọi video.
- I get a "request timed out" error. — Tôi nhận được lỗi "hết thời gian chờ yêu cầu".
- Nobody on the third floor can get online. — Không ai ở tầng ba vào được mạng.
- The shared drive is not accessible from my laptop. — Ổ đĩa dùng chung không truy cập được từ laptop của tôi.

**Hỏi để chẩn đoán**
- Is anyone else having the same problem? — Có ai khác gặp vấn đề tương tự không?
- When did the problem start? — Sự cố bắt đầu từ khi nào?
- Have you tried restarting your router? — Bạn đã thử khởi động lại router chưa?
- Are you connected by cable or by Wi-Fi? — Bạn kết nối bằng dây hay bằng Wi-Fi?
- Can you ping the server from your computer? — Bạn ping được máy chủ từ máy tính của bạn không?
- Do you know whether the firewall rules were changed? — Bạn có biết quy tắc tường lửa có bị thay đổi không?
- Did you install any updates before this happened? — Bạn có cài bản cập nhật nào trước khi chuyện này xảy ra không?
- What error message do you see on the screen? — Bạn thấy thông báo lỗi nào trên màn hình?

**Hướng dẫn xử lý**
- Please turn the router off and on again. — Vui lòng tắt router rồi bật lại.
- Try connecting to a different network. — Hãy thử kết nối với mạng khác.
- Make sure the cable is plugged in properly. — Hãy chắc là dây cáp đã được cắm chắc chắn.
- Open the command prompt and type "ping" followed by the address. — Mở command prompt và gõ "ping" kèm theo địa chỉ.
- Forget the network and connect to it again. — Hãy xóa mạng đã lưu rồi kết nối lại.
- I'll reset your password so you can log in to the VPN. — Tôi sẽ đặt lại mật khẩu để bạn đăng nhập được VPN.
- Don't unplug anything until I tell you. — Đừng rút bất cứ thứ gì cho đến khi tôi bảo.
- Let me connect to your computer remotely. — Để tôi kết nối từ xa vào máy tính của bạn.

**Chẩn đoán nguyên nhân**
- It looks like the DNS server is not responding. — Có vẻ máy chủ DNS không phản hồi.
- It might be a problem with the router. — Có thể là sự cố ở router.
- The cable could have been damaged during the office move. — Dây cáp có thể đã bị hỏng khi dọn văn phòng.
- It can't be the firewall, because nothing has been changed. — Không thể là tường lửa, vì chưa có gì bị thay đổi.
- The server must have run out of disk space. — Máy chủ chắc hẳn đã hết dung lượng ổ đĩa.
- It seems as if too many people are using the same Wi-Fi. — Có vẻ như quá nhiều người đang dùng chung một Wi-Fi.
- The logs show that the connection timed out at 9:15. — Nhật ký cho thấy kết nối bị hết thời gian chờ lúc 9:15.
- The problem appears to be on the provider's side. — Sự cố có vẻ nằm ở phía nhà cung cấp dịch vụ.

**Báo cáo tình hình máy chủ**
- The server has been running at 95% CPU since this morning. — Máy chủ chạy ở mức 95% CPU từ sáng nay.
- We are running out of disk space on the main server. — Chúng ta sắp hết dung lượng ổ đĩa trên máy chủ chính.
- The website is still loading slowly. — Trang web vẫn tải chậm.
- Traffic has doubled since the new campaign started. — Lưu lượng truy cập đã tăng gấp đôi từ khi chiến dịch mới bắt đầu.
- The load balancer is distributing traffic across three servers. — Bộ cân bằng tải đang phân phối lưu lượng cho ba máy chủ.
- We need to add more memory to avoid another outage. — Chúng ta cần thêm bộ nhớ để tránh một lần ngừng hoạt động nữa.
- Uptime for this quarter is 99.9%. — Thời gian hoạt động quý này là 99,9%.
- The patch has been installed on all servers. — Bản vá đã được cài trên tất cả máy chủ.

**Thông báo bảo trì và cập nhật tiến độ**
- The network will be down for maintenance on Saturday night. — Mạng sẽ ngừng để bảo trì vào tối thứ Bảy.
- The maintenance window is from 11 p.m. to 2 a.m. — Khung giờ bảo trì là từ 11 giờ đêm đến 2 giờ sáng.
- Please save your work before the network goes down. — Vui lòng lưu công việc trước khi mạng ngừng hoạt động.
- We are still working on restoring the connection. — Chúng tôi vẫn đang khôi phục kết nối.
- The connection is back to normal now. — Kết nối đã trở lại bình thường.
- We apologize for the inconvenience. — Chúng tôi xin lỗi vì sự bất tiện này.
- I'll let you know as soon as we find the cause. — Tôi sẽ báo bạn ngay khi tìm ra nguyên nhân.
- Please contact us again if the problem comes back. — Vui lòng liên hệ lại nếu sự cố xuất hiện trở lại.

## 3. Ngữ pháp

### a. Seem / appear / look like / as if (có vẻ như)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **seem + adj** | The network **seems slow**. | Mạng có vẻ chậm. |
| **seem / appear + to V** | The server **appears to be** down. | Máy chủ có vẻ đang ngừng hoạt động. |
| **It seems that + mệnh đề** | **It seems that** the cable is loose. | Có vẻ dây cáp bị lỏng. |
| **look like + N** | It **looks like** a DNS problem. | Trông giống như sự cố DNS. |
| **look like / as if + mệnh đề** | It **looks as if** someone changed the settings. | Có vẻ như ai đó đã đổi cài đặt. |

> Sau **seem** dùng tính từ, không dùng trạng từ: *seems slow* (không phải *seems slowly*). **look like** + danh từ; **look** + tính từ (*looks broken*).

### b. Suy đoán về quá khứ: must have / might have / could have / can't have + V3

| Cấu trúc | Mức chắc chắn | Ví dụ | Nghĩa |
|---|---|---|---|
| **must have + V3** | rất chắc | The server **must have crashed**. | Máy chủ chắc hẳn đã bị sập. |
| **might / may / could have + V3** | có thể | Someone **might have unplugged** the cable. | Có thể ai đó đã rút dây cáp. |
| **can't / couldn't have + V3** | chắc là không | It **can't have been** the firewall. | Không thể là do tường lửa. |

| Hiện tại | Quá khứ |
|---|---|
| The router **might be** broken. — Router có thể đang hỏng. | The router **might have broken** last night. — Router có thể đã hỏng tối qua. |
| It **must be** a DNS problem. — Chắc là sự cố DNS. | It **must have been** a DNS problem. — Chắc hẳn đó là sự cố DNS. |

> Dùng để đoán nguyên nhân sau khi sự cố đã xảy ra. Khác với **should have + V3** (đáng lẽ nên làm): *We should have installed the patch earlier.*

### c. If / whether trong mệnh đề (có... hay không)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **know + if / whether + mệnh đề** | Do you know **if** the VPN is working? | Bạn có biết VPN có đang hoạt động không? |
| **check + whether** | Please check **whether** the cable is connected. | Vui lòng kiểm tra xem dây cáp có được cắm không. |
| **whether ... or not** | I'm not sure **whether** it's the router **or not**. | Tôi không chắc có phải router không. |
| **whether + to V** | I can't decide **whether to** restart the server. | Tôi không quyết định được có nên khởi động lại máy chủ không. |
| **if** (sau giới từ → dùng whether) | It depends on **whether** the patch is ready. | Còn tùy bản vá đã sẵn sàng chưa. |

> Mệnh đề sau **if / whether** giữ trật tự **chủ ngữ + động từ** (như câu khẳng định): *Can you tell me **if the server is down**?*; không nói *if is the server down*.

### d. Keep + V-ing / still / stop / start (diễn tả sự lặp lại và kéo dài)

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **keep + V-ing** | The Wi-Fi **keeps dropping**. | Wi-Fi cứ rớt liên tục. |
| **be still + V-ing** | The page **is still loading**. | Trang vẫn đang tải. |
| **stop + V-ing** | The server **stopped responding**. | Máy chủ ngừng phản hồi. |
| **start / begin + V-ing / to V** | The connection **started dropping** at noon. | Kết nối bắt đầu rớt lúc trưa. |
| **continue + V-ing / to V** | The error **continues to appear**. | Lỗi vẫn tiếp tục xuất hiện. |
| **no longer / any more** | The VPN **no longer works**. | VPN không còn hoạt động nữa. |

> Muốn phàn nàn về điều lặp lại gây khó chịu, dùng **keep + V-ing**: *My laptop keeps freezing.*

### e. Giới từ và cụm cố định trong IT

| Cụm | Ví dụ | Nghĩa |
|---|---|---|
| **connect to** | **Connect to** the office network. | Kết nối với mạng văn phòng. |
| **log in to / log out of** | **Log in to** the VPN first. | Đăng nhập VPN trước. |
| **access to / access + N** | Do you have **access to** the server? | Bạn có quyền truy cập máy chủ không? |
| **run out of** | We **ran out of** disk space. | Chúng tôi đã hết dung lượng ổ đĩa. |
| **be down / be up** | The server **is down**. | Máy chủ đang ngừng hoạt động. |
| **be on the same network** | We **are on the same network**. | Chúng ta dùng chung mạng. |
| **on the provider's side** | The fault is **on the provider's side**. | Lỗi ở phía nhà cung cấp. |
| **by cable / over Wi-Fi** | I'm connected **by cable**. | Tôi kết nối bằng dây. |
| **respond to / in response to** | The server doesn't **respond to** pings. | Máy chủ không phản hồi lệnh ping. |
| **at peak hours / during maintenance** | Traffic is high **at peak hours**. | Lưu lượng cao vào giờ cao điểm. |

### f. Bị động trong thông báo kỹ thuật

| Dạng | Ví dụ | Nghĩa |
|---|---|---|
| **Hiện tại hoàn thành bị động** | The patch **has been installed**. | Bản vá đã được cài. |
| **Tương lai bị động** | The network **will be shut down** at 11 p.m. | Mạng sẽ bị tắt lúc 11 giờ đêm. |
| **Hiện tại tiếp diễn bị động** | The servers **are being updated** now. | Các máy chủ đang được cập nhật. |
| **Modal bị động** | Passwords **must be changed** after the reset. | Mật khẩu phải được đổi sau khi đặt lại. |
| **Quá khứ đơn bị động** | The cable **was damaged** during the move. | Dây cáp bị hỏng khi chuyển văn phòng. |

> Dùng bị động khi người làm không quan trọng hoặc không biết: *The firewall was misconfigured.*

## 4. Hội thoại mẫu

**Báo mạng chậm với bộ phận IT:**

> **Anna:** Hi, this is Anna from Accounting. I can't connect to the shared drive.
>
> **Dan (IT):** Hi Anna. Is anyone else in your team having the same problem?
>
> **Anna:** Yes, it seems that nobody on our floor can open it.
>
> **Dan:** When did it start?
>
> **Anna:** About 30 minutes ago. The Wi-Fi keeps dropping, too.
>
> **Dan:** I see. It might be a problem with the switch on your floor. Could you check whether the cable is plugged in properly?
>
> **Anna:** It looks fine. The lights are green.
>
> **Dan:** OK, I'll check the logs. I'll let you know as soon as I find the cause.

**Chẩn đoán sự cố máy chủ:**

> **Nick (Manager):** The website is still loading slowly. What's going on?
>
> **Mai (System Admin):** The server has been running at 95% CPU since this morning. Traffic has doubled since the new campaign started.
>
> **Nick:** Could it have been caused by the update last night?
>
> **Mai:** It can't have been the update, because the CPU was normal after it. It looks like the traffic is the problem.
>
> **Nick:** What do you suggest?
>
> **Mai:** We should add a second server and use a load balancer. The server must have been too small for this traffic.
>
> **Nick:** Please send me the cost by this afternoon.

**Thông báo bảo trì với nhân viên:**

> **Leo (IT):** Good afternoon, everyone. The network will be down for maintenance on Saturday night.
>
> **Sara:** What time exactly? I might be working that evening.
>
> **Leo:** The maintenance window is from 11 p.m. to 2 a.m. Please save your work before the network goes down.
>
> **Sara:** Will the VPN also be affected?
>
> **Leo:** Yes. The servers are being updated, so remote access won't be available.
>
> **Sara:** Understood. Thanks for letting us know.
>
> **Leo:** No problem. We apologize for the inconvenience.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. firewall → **tường lửa**
2. bandwidth → **băng thông**
3. latency → **độ trễ**
4. bottleneck → **điểm nghẽn**
5. maintenance window → **khung giờ bảo trì**
6. to time out → **hết thời gian chờ**

**Bài 2.** Điền **seems / appears to / looks like / looks as if**:
1. The server ___ be down. → **appears to**
2. It ___ a DNS problem. → **looks like**
3. The network ___ very slow today. → **seems**
4. It ___ someone changed the router settings. → **looks as if**
5. It ___ that the cable is loose. → **seems**

**Bài 3.** Chọn **must have / might have / can't have** + V3:
1. The server is not responding. It (crash) → **must have crashed**
2. I'm not sure, but someone (unplug) the cable. → **might have unplugged**
3. Nothing was changed, so it (be) the firewall. → **can't have been**
4. The disk is full. We (run out of) space last night. → **must have run out of**
5. Maybe the provider (have) a problem. → **might have had**

**Bài 4.** Điền **if / whether** hoặc dạng **whether to**:
1. Do you know ___ the VPN is working? → **if / whether**
2. It depends on ___ the patch is ready. → **whether**
3. I can't decide ___ restart the server now. → **whether to**
4. Please check ___ the cable is connected or not. → **whether**
5. Can you tell me ___ the server is down? → **if / whether**

**Bài 5.** Chia động từ trong ngoặc (keep / stop / start / still):
1. My laptop keeps (freeze). → **freezing**
2. The server stopped (respond) at 9 a.m. → **responding**
3. The page is still (load). → **loading**
4. The connection started (drop) at noon. → **dropping**
5. The error continues (appear). → **to appear / appearing**

**Bài 6.** Điền giới từ đúng (**to / of / on / by / at**):
1. Please connect ___ the office network. → **to**
2. We ran out ___ disk space. → **of**
3. The fault is ___ the provider's side. → **on**
4. I'm connected ___ cable, not Wi-Fi. → **by**
5. Traffic is high ___ peak hours. → **at**

**Bài 7.** Chuyển sang câu bị động:
1. We installed the patch on all servers. → **The patch has been installed on all servers.** (hoặc *was installed*)
2. They will shut down the network at 11 p.m. → **The network will be shut down at 11 p.m.**
3. Someone damaged the cable. → **The cable was damaged.**
4. We are updating the servers now. → **The servers are being updated now.**

**Bài 8.** Sửa lỗi sai trong mỗi câu:
1. The network seems slowly. → **The network seems slow.**
2. Do you know if is the server down? → **Do you know if the server is down?**
3. The Wi-Fi keeps to drop. → **The Wi-Fi keeps dropping.**
4. It can't be the firewall last night. → **It can't have been the firewall last night.**
5. We ran out from disk space. → **We ran out of disk space.**

**Bài 9.** Sắp xếp thành câu đúng:
1. keeps / my / VPN / disconnecting → **My VPN keeps disconnecting.**
2. like / looks / DNS / a / it / problem → **It looks like a DNS problem.**
3. if / the / know / server / you / is / do / down → **Do you know if the server is down?**
4. before / save / the / network / your / goes / work / down → **Save your work before the network goes down.**

**Bài 10.** Viết tự do:
1. Viết 3 câu báo cho bộ phận IT rằng bạn không vào được mạng (nêu sự cố, thời điểm, bạn đã thử gì).

→ **Mẫu:** I can't connect to the Wi-Fi, and the problem started about an hour ago. I have already restarted my laptop, but it didn't help. Could you check it for me, please?

2. Viết 4 câu đoán nguyên nhân khiến website chạy chậm (dùng **might have / must have / looks like / seems**).

→ **Mẫu:** It looks like the traffic has increased a lot. The server must have run out of memory. Someone might have changed the configuration yesterday. The load balancer seems to be working normally.

3. Viết 3–4 câu thông báo bảo trì mạng gửi toàn công ty (thời gian, ảnh hưởng, việc cần làm, lời xin lỗi).

→ **Mẫu:** The network will be down for maintenance on Saturday from 11 p.m. to 2 a.m. The VPN and the shared drive will not be available. Please save your work before the maintenance starts. We apologize for the inconvenience.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: đi công tác và hội nghị, viết CV và thư xin việc, xử lý xung đột trong nhóm, quản lý hợp đồng với nhà cung cấp, networking và giới thiệu bản thân với đối tác, xin nghỉ phép và thông báo vắng mặt, tự động hóa quy trình và script, AI và công cụ thông minh trong công việc, họp với khách hàng nước ngoài...)
