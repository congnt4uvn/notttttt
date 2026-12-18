# Bài 278: Phát triển và phát hành ứng dụng di động (Mobile App Development & Release)

> Ở **Bài 277** bạn đã học báo cáo tiến độ. Bài này giúp bạn nói về **tính năng ứng dụng di động**, **phiên bản và cập nhật**, **thử nghiệm trên thiết bị**, **đưa app lên App Store / Google Play** và **xử lý đánh giá của người dùng** bằng tiếng Anh.

## 1. Từ vựng

### Ứng dụng và thiết bị (apps and devices)

| Tiếng Anh | Nghĩa |
|---|---|
| **mobile app** | ứng dụng di động |
| **native app** | ứng dụng viết riêng cho từng hệ điều hành |
| **cross-platform** | đa nền tảng (một mã chạy nhiều hệ điều hành) |
| **iOS / Android** | hai hệ điều hành di động phổ biến |
| **screen size** | kích thước màn hình |
| **emulator / simulator** | máy ảo giả lập điện thoại |
| **real device** | thiết bị thật |
| **offline mode** | chế độ không cần mạng |
| **push notification** | thông báo đẩy |
| **permission** | quyền truy cập (camera, vị trí...) |
| **battery drain** | hao pin |
| **app crash** | ứng dụng bị văng/đóng đột ngột |

### Phát hành (release)

| Tiếng Anh | Nghĩa |
|---|---|
| **build** | bản dựng ứng dụng |
| **version number** | số phiên bản |
| **release notes** | ghi chú phát hành |
| **beta testing** | thử nghiệm bản beta |
| **app store review** | quá trình kiểm duyệt của cửa hàng ứng dụng |
| **rejected / approved** | bị từ chối / được duyệt |
| **hotfix** | bản vá khẩn |
| **rollout** | triển khai dần ra người dùng |
| **force update** | bắt buộc cập nhật |
| **backward compatible** | tương thích ngược với bản cũ |
| **store listing** | trang giới thiệu app trên cửa hàng |
| **screenshot** | ảnh chụp màn hình |

### Người dùng và dữ liệu (users and data)

| Tiếng Anh | Nghĩa |
|---|---|
| **user rating** | điểm đánh giá của người dùng |
| **review** | nhận xét |
| **download / install** | lượt tải / cài đặt |
| **active users** | người dùng đang hoạt động |
| **retention rate** | tỉ lệ giữ chân người dùng |
| **onboarding screen** | màn hình hướng dẫn lần đầu |
| **sign up / log in** | đăng ký / đăng nhập |
| **in-app purchase** | mua hàng trong ứng dụng |
| **crash report** | báo cáo lỗi văng app |
| **analytics** | phân tích dữ liệu sử dụng |
| **user feedback** | phản hồi của người dùng |
| **privacy policy** | chính sách quyền riêng tư |

## 2. Mẫu câu

**Mô tả ứng dụng và tính năng**
- We're building a mobile app for online ordering. — Chúng tôi đang xây dựng app di động để đặt hàng trực tuyến.
- The app lets users track their orders in real time. — Ứng dụng cho phép người dùng theo dõi đơn hàng theo thời gian thực.
- Users can sign in with their email or phone number. — Người dùng có thể đăng nhập bằng email hoặc số điện thoại.
- The app works offline and syncs when you're back online. — Ứng dụng chạy được khi không có mạng và đồng bộ khi có mạng lại.
- You can turn off notifications in the settings. — Bạn có thể tắt thông báo trong phần cài đặt.
- The app is available on both iOS and Android. — Ứng dụng có trên cả iOS và Android.
- This feature is only available for premium users. — Tính năng này chỉ dành cho người dùng trả phí.

**Chọn công nghệ**
- Should we build native apps or a cross-platform one? — Ta nên làm app native hay đa nền tảng?
- A cross-platform app will save us time and money. — App đa nền tảng sẽ giúp tiết kiệm thời gian và tiền.
- Native apps usually perform better. — App native thường chạy tốt hơn.
- Which framework is your team most familiar with? — Nhóm bạn quen framework nào nhất?
- We need to support iOS 15 and above. — Chúng ta cần hỗ trợ iOS 15 trở lên.
- Let's start with Android, then move to iOS. — Hãy bắt đầu với Android, rồi sang iOS.

**Thử nghiệm trên thiết bị**
- It works on the emulator, but not on a real device. — Chạy được trên máy ảo nhưng không chạy trên thiết bị thật.
- The layout breaks on small screens. — Giao diện bị vỡ trên màn hình nhỏ.
- The app crashes when I open the camera. — Ứng dụng bị văng khi tôi mở camera.
- Could you test it on an older phone? — Bạn thử trên điện thoại đời cũ giúp được không?
- The app drains the battery too fast. — Ứng dụng hao pin quá nhanh.
- It loads slowly on a weak network. — Nó tải chậm khi mạng yếu.
- I can't reproduce the crash on my phone. — Tôi không tái hiện được lỗi văng trên điện thoại của mình.
- The bug only happens on Android 12. — Lỗi chỉ xảy ra trên Android 12.

**Phát hành bản beta và bản chính thức**
- We're releasing the beta version to 100 testers. — Chúng tôi phát hành bản beta cho 100 người thử nghiệm.
- The new build is ready for testing. — Bản dựng mới đã sẵn sàng để kiểm thử.
- We plan to submit the app to the store on Monday. — Chúng tôi dự định nộp app lên cửa hàng vào thứ Hai.
- The review usually takes one to three days. — Việc kiểm duyệt thường mất từ một đến ba ngày.
- The release is scheduled for next Friday. — Bản phát hành được lên lịch vào thứ Sáu tuần sau.
- We'll roll it out to 10% of users first. — Chúng tôi sẽ triển khai trước cho 10% người dùng.
- If there are no problems, we'll release it to everyone. — Nếu không có vấn đề, chúng tôi sẽ phát hành cho mọi người.
- Please update the version number to 2.1.0. — Hãy cập nhật số phiên bản lên 2.1.0.

**Bị từ chối và sửa lỗi**
- Our app was rejected by the App Store. — Ứng dụng của chúng tôi bị App Store từ chối.
- They said we need a privacy policy link. — Họ nói chúng tôi cần đường dẫn chính sách quyền riêng tư.
- The reviewer couldn't log in with the test account. — Người kiểm duyệt không đăng nhập được bằng tài khoản thử.
- We need to fix this and resubmit the app. — Chúng ta cần sửa việc này và nộp lại.
- We should prepare a hotfix for the login bug. — Ta nên chuẩn bị bản vá khẩn cho lỗi đăng nhập.
- The update was approved this morning. — Bản cập nhật đã được duyệt sáng nay.

**Ghi chú phát hành và thông báo cho người dùng**
- What's new in version 2.1: dark mode and faster loading. — Có gì mới ở bản 2.1: chế độ tối và tải nhanh hơn.
- We fixed several bugs and improved performance. — Chúng tôi đã sửa nhiều lỗi và cải thiện hiệu năng.
- Please update to the latest version to get the new features. — Hãy cập nhật bản mới nhất để dùng tính năng mới.
- This update requires Android 10 or later. — Bản cập nhật này yêu cầu Android 10 trở lên.
- Thank you for your feedback! — Cảm ơn phản hồi của bạn!
- Your account data will not be affected. — Dữ liệu tài khoản của bạn sẽ không bị ảnh hưởng.

**Phân tích số liệu và đánh giá người dùng**
- The app has been downloaded over 50,000 times. — Ứng dụng đã được tải hơn 50.000 lần.
- Our average rating is 4.5 stars. — Điểm đánh giá trung bình của chúng tôi là 4,5 sao.
- Many users complain about the slow login. — Nhiều người dùng phàn nàn về việc đăng nhập chậm.
- Most users leave the app after the first day. — Hầu hết người dùng bỏ app sau ngày đầu.
- Retention has improved since the last update. — Tỉ lệ giữ chân đã cải thiện từ bản cập nhật trước.
- Let's check the crash reports first. — Hãy xem báo cáo lỗi văng trước.
- Which feature do people use the most? — Người dùng dùng tính năng nào nhiều nhất?

**Trao đổi với nhóm và khách hàng**
- Can we add a dark mode in the next version? — Ta thêm chế độ tối ở bản sau được không?
- That would require another week of work. — Việc đó cần thêm một tuần làm việc.
- Let's keep the first version simple. — Hãy giữ bản đầu tiên đơn giản.
- The design team will send the new icons tomorrow. — Nhóm thiết kế sẽ gửi icon mới vào ngày mai.
- Do we have the screenshots for the store listing? — Chúng ta đã có ảnh chụp màn hình cho trang cửa hàng chưa?
- Who is responsible for the release notes? — Ai chịu trách nhiệm ghi chú phát hành?

## 3. Ngữ pháp

### a. Thể bị động: nói về app, bản build và quy trình

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **is / are + V3** (hiện tại) | The app **is updated** every month. | App được cập nhật mỗi tháng. |
| **was / were + V3** (quá khứ) | The app **was rejected** yesterday. | App bị từ chối hôm qua. |
| **will be + V3** (tương lai) | The update **will be released** on Friday. | Bản cập nhật sẽ được phát hành thứ Sáu. |
| **has / have been + V3** | The bug **has been fixed**. | Lỗi đã được sửa. |
| **can / must be + V3** | The app **must be tested** first. | App phải được kiểm thử trước. |

> Dùng **bị động** khi **vật được tác động** quan trọng hơn người làm: *The build was uploaded.* Muốn nêu người làm thì thêm **by**: *by the QA team*.

### b. Cho phép và khả năng: let / allow / enable / be able to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **let + người + V** | The app **lets** users **share** photos. | App cho phép người dùng chia sẻ ảnh. |
| **allow + người + to V** | The app **allows** users **to share** photos. | (như trên, trang trọng hơn) |
| **enable + người + to V** | This option **enables** you **to work** offline. | Tùy chọn này giúp bạn làm việc offline. |
| **be able to + V** | Users **are able to** reset passwords. | Người dùng có thể đặt lại mật khẩu. |

> Sau **let** dùng **V nguyên mẫu không "to"**; sau **allow / enable** dùng **to V**: *let users share* ✔, *let users to share* ✘.

### c. So sánh: nhanh hơn, tốt hơn, nhiều nhất

| Dạng | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| So sánh hơn (ngắn) | **adj-er + than** | The new version is **faster than** the old one. | Bản mới nhanh hơn bản cũ. |
| So sánh hơn (dài) | **more + adj + than** | This design is **more modern than** the old one. | Thiết kế này hiện đại hơn. |
| So sánh nhất | **the + adj-est / the most + adj** | It's **the most popular** feature. | Đó là tính năng phổ biến nhất. |
| Bằng nhau | **as + adj + as** | iOS is **as important as** Android for us. | iOS quan trọng như Android với chúng tôi. |
| Bất quy tắc | good → **better** → **the best** | The new UI is **better**. | Giao diện mới tốt hơn. |

> Dùng **the** trước dạng so sánh nhất: *the most useful*, *the fastest*.

### d. Đếm được và không đếm được: how many / how much

| Loại | Từ chỉ lượng | Ví dụ | Nghĩa |
|---|---|---|---|
| Đếm được (**users, bugs, downloads**) | **many, a few, fewer** | **How many** users are active? | Có bao nhiêu người dùng đang hoạt động? |
| Không đếm được (**storage, data, traffic**) | **much, a little, less** | **How much** storage does it use? | Nó dùng bao nhiêu dung lượng? |
| Cả hai | **a lot of, some, any** | We have **a lot of** feedback. | Chúng tôi có rất nhiều phản hồi. |

> **data, feedback, information, software** là danh từ **không đếm được**: *a lot of feedback* ✔, *many feedbacks* ✘. Muốn đếm, dùng *a piece of feedback*.

### e. Câu điều kiện loại 2: giả định, ít khả năng

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **If + quá khứ đơn, would + V** | **If** we **had** more time, we **would add** dark mode. | Nếu có thêm thời gian, ta sẽ thêm chế độ tối. |
| **If I were you, I would + V** | **If I were you, I would** test it on a real device. | Nếu là bạn, tôi sẽ thử trên thiết bị thật. |
| **Would it be better if + quá khứ?** | **Would it be better if** we released it later? | Phát hành muộn hơn có tốt hơn không? |

> Với **be** trong câu điều kiện loại 2, thường dùng **were** cho mọi ngôi: *If I **were** you...*

### f. Nguyên nhân và mục đích: so that / in order to / to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **to + V** | We use analytics **to understand** our users. | Chúng tôi dùng phân tích để hiểu người dùng. |
| **in order to + V** | **In order to** pass the review, add a privacy policy. | Để qua kiểm duyệt, hãy thêm chính sách riêng tư. |
| **so that + mệnh đề** | We test early **so that** we can find bugs sooner. | Chúng tôi test sớm để tìm lỗi sớm hơn. |
| **so as not to + V** | We roll out slowly **so as not to** affect everyone. | Triển khai chậm để không ảnh hưởng mọi người. |

### g. Mệnh đề quan hệ: who / which / that

| Từ | Dùng cho | Ví dụ | Nghĩa |
|---|---|---|---|
| **who** | người | Users **who** update early get new features. | Người dùng cập nhật sớm nhận tính năng mới. |
| **which** | vật | The bug **which** causes crashes is fixed. | Lỗi gây văng app đã được sửa. |
| **that** | người/vật | The app **that** we released is popular. | App mà chúng tôi phát hành rất được ưa chuộng. |
| **where** | nơi chốn/tình huống | This is the screen **where** users log in. | Đây là màn hình nơi người dùng đăng nhập. |

### h. Cụm động từ (phrasal verbs) khi làm app

| Phrasal verb | Nghĩa | Ví dụ |
|---|---|---|
| **roll out** | triển khai dần | We'll **roll out** the update next week. |
| **roll back** | quay về bản cũ | We had to **roll back** the release. |
| **sign up** | đăng ký | Users **sign up** with their email. |
| **log in / log out** | đăng nhập / đăng xuất | Please **log in** again. |
| **opt in / opt out** | đồng ý / từ chối tham gia | Users can **opt out** of emails. |
| **set up** | thiết lập | **Set up** your profile first. |
| **crash out / shut down** | văng/đóng đột ngột | The app **shut down** suddenly. |
| **pop up** | hiện lên | A message **popped up** on the screen. |
| **swipe up / down** | vuốt lên / xuống | **Swipe down** to refresh. |
| **sync up** | đồng bộ | The data **syncs up** automatically. |
| **find out** | tìm ra | We need to **find out** why it crashes. |
| **come up with** | nghĩ ra | Let's **come up with** a better onboarding. |

## 4. Hội thoại mẫu

**Chọn công nghệ cho app mới:**

> **Client:** We want an app for our delivery service. Should it be native or cross-platform?
>
> **Nam (Developer):** A cross-platform app will be cheaper and faster to build.
>
> **Client:** Will it perform as well as a native app?
>
> **Nam:** For this kind of app, yes. If you needed heavy 3D graphics, I would recommend native.
>
> **Client:** Great. Can we launch on iOS and Android at the same time?
>
> **Nam:** Yes. We'll release the beta in six weeks.

**Báo lỗi khi thử nghiệm:**

> **Lan (Tester):** The app crashes when I open the camera on my Android phone.
>
> **Minh (Developer):** Which model and version are you using?
>
> **Lan:** A Samsung with Android 12.
>
> **Minh:** I can't reproduce it on the emulator. Could you send me the crash report?
>
> **Lan:** Sure. I'll send it in a minute. It also drains the battery too fast.
>
> **Minh:** Thanks. I'll look into both issues today.

**App bị từ chối khi kiểm duyệt:**

> **Hoa (Project Manager):** Bad news. Our app was rejected by the App Store this morning.
>
> **Minh:** What was the reason?
>
> **Hoa:** The reviewer couldn't log in with our test account. They also said we need a privacy policy link.
>
> **Minh:** I can fix both today. If I resubmit by noon, it should be reviewed tomorrow.
>
> **Hoa:** Please do. The release is scheduled for Friday.

**Triển khai dần bản cập nhật:**

> **Manager:** Is version 2.1 ready to go?
>
> **Hoa:** Yes. It was approved on both stores. We'll roll it out to 10% of users first.
>
> **Manager:** Why not release it to everyone?
>
> **Hoa:** So that we can check the crash reports before more users get it.
>
> **Manager:** Good idea. If there are no problems, release it to everyone on Monday.
>
> **Hoa:** Understood. If something goes wrong, we'll roll back right away.

**Phân tích đánh giá người dùng:**

> **Nam:** Our rating dropped from 4.5 to 4.1 stars. What happened?
>
> **Lan:** Many users complain that the app is slower since the last update.
>
> **Nam:** How many reviews mention it?
>
> **Lan:** About 40 this week. Most of them are on older phones.
>
> **Nam:** Let's prepare a hotfix. Could you reply to those reviews and thank the users?
>
> **Lan:** Of course. I'll also add the fix to the release notes.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. push notification → **thông báo đẩy**
2. rollout → **triển khai dần ra người dùng**
3. release notes → **ghi chú phát hành**
4. retention rate → **tỉ lệ giữ chân người dùng**
5. hotfix → **bản vá khẩn**
6. emulator → **máy ảo giả lập điện thoại**

**Bài 2.** Chuyển sang câu bị động:
1. The QA team tested the app. → **The app was tested by the QA team.**
2. We will release the update on Friday. → **The update will be released on Friday.**
3. They have fixed the bug. → **The bug has been fixed.**
4. The store rejected our app. → **Our app was rejected by the store.**
5. Developers update the app every month. → **The app is updated by developers every month.** (hoặc **The app is updated every month.**)

**Bài 3.** Điền let / allow / enable / to / so that / in order to:
1. The app ___ users share photos. → **lets**
2. This option ___ you to work offline. → **enables** (hoặc **allows**)
3. We test early ___ we can find bugs sooner. → **so that**
4. ___ pass the review, add a privacy policy. → **In order to**
5. We use analytics ___ understand our users. → **to**

**Bài 4.** Chọn từ đúng trong ngoặc:
1. The new version is (fast / faster) than the old one. → **faster**
2. It's (the most / most) popular feature in the app. → **the most**
3. How (many / much) users are active today? → **many**
4. We received a lot of (feedback / feedbacks). → **feedback**
5. If I (am / were) you, I would test it on a real device. → **were**
6. Users (who / which) update early get new features. → **who**

**Bài 5.** Sắp xếp từ thành câu hoàn chỉnh:
1. rolled out / the update / will be / next week → **The update will be rolled out next week.**
2. crashes / the app / I open / when / the camera → **The app crashes when I open the camera.**
3. we had / if / more time / we would / dark mode / add → **If we had more time, we would add dark mode.**
4. can't / on my phone / I / the crash / reproduce → **I can't reproduce the crash on my phone.**

**Bài 6.** Viết tự do: Em là lập trình viên. Viết 5-6 câu báo cáo cho quản lý về việc app bị App Store từ chối: nêu lý do, cách sửa và thời gian nộp lại.
→ **Mẫu:** Hi Hoa, I'd like to update you on the app release. Our app was rejected by the App Store this morning. The reviewer couldn't log in with the test account, and we also need a privacy policy link. I've already created a new test account and added the link. I'll resubmit the app by noon today. If it's approved, we can still release on Friday.
