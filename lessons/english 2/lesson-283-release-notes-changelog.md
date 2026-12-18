# Bài 283: Viết ghi chú phát hành và nhật ký thay đổi (Release Notes & Changelog)

> Ở **Bài 282** bạn đã học cách xin lỗi và nhận trách nhiệm. Bài này giúp bạn **viết release notes và changelog**: **thông báo tính năng mới**, **liệt kê lỗi đã sửa**, **cảnh báo thay đổi gây lỗi (breaking changes)**, **hướng dẫn nâng cấp** và **giải thích ngắn gọn cho người dùng**.

## 1. Từ vựng

### Các loại thay đổi (types of changes)

| Tiếng Anh | Nghĩa |
|---|---|
| **release notes** | ghi chú phát hành (cho người dùng) |
| **changelog** | nhật ký thay đổi (danh sách thay đổi theo phiên bản) |
| **version number** | số phiên bản |
| **new feature** | tính năng mới |
| **enhancement** | cải tiến |
| **bug fix** | sửa lỗi |
| **improvement** | sự cải thiện |
| **breaking change** | thay đổi gây lỗi tương thích ngược |
| **deprecated** | không còn khuyến khích dùng, sẽ bị loại bỏ |
| **removed** | đã bị gỡ bỏ |
| **security fix** | bản vá bảo mật |
| **known issue** | lỗi đã biết (chưa sửa xong) |

### Phát hành và nâng cấp (release and upgrade)

| Tiếng Anh | Nghĩa |
|---|---|
| **release** | phát hành; bản phát hành |
| **patch** | bản vá |
| **major / minor release** | bản phát hành lớn / nhỏ |
| **backward compatible** | tương thích ngược |
| **upgrade** | nâng cấp |
| **migrate** | chuyển đổi, di chuyển sang |
| **migration guide** | hướng dẫn chuyển đổi |
| **rollout** | triển khai dần |
| **availability** | tình trạng sẵn có |
| **requirement** | yêu cầu (hệ thống) |
| **compatibility** | tính tương thích |
| **end of support** | hết hỗ trợ |

### Từ dùng khi viết (writing words)

| Tiếng Anh | Nghĩa |
|---|---|
| **highlights** | điểm nổi bật |
| **overview** | tổng quan |
| **summary** | bản tóm tắt |
| **affected** | bị ảnh hưởng |
| **resolved** | đã được giải quyết |
| **introduced** | được giới thiệu, đưa vào |
| **improved** | được cải thiện |
| **noticeable** | dễ nhận thấy |
| **concise** | ngắn gọn, súc tích |
| **user-facing** | hướng tới người dùng |
| **for more details** | để biết thêm chi tiết |
| **stay tuned** | hãy đón chờ, theo dõi tiếp |

## 2. Mẫu câu

**Mở đầu ghi chú phát hành**
- We're excited to announce version 2.5. — Chúng tôi vui mừng thông báo phiên bản 2.5.
- Version 3.0 is now available. — Phiên bản 3.0 đã sẵn có.
- This release includes several new features and bug fixes. — Bản phát hành này gồm nhiều tính năng mới và sửa lỗi.
- Here's what's new in this version. — Đây là những điều mới trong phiên bản này.
- This update focuses on performance and security. — Bản cập nhật này tập trung vào hiệu năng và bảo mật.
- Release date: December 18, 2026. — Ngày phát hành: 18/12/2026.
- Thank you for your feedback. Many of these changes came from you. — Cảm ơn phản hồi của bạn. Nhiều thay đổi đến từ bạn.

**Tính năng mới**
- You can now export reports as PDF. — Giờ bạn có thể xuất báo cáo dạng PDF.
- We've added a dark mode. — Chúng tôi đã thêm chế độ tối.
- Introducing a new dashboard. — Giới thiệu bảng điều khiển mới.
- Users can now log in with their Google account. — Người dùng giờ có thể đăng nhập bằng tài khoản Google.
- A new search filter helps you find files faster. — Bộ lọc tìm kiếm mới giúp bạn tìm tệp nhanh hơn.
- The app now supports multiple languages. — Ứng dụng giờ hỗ trợ nhiều ngôn ngữ.
- Notifications can be customized in Settings. — Có thể tùy chỉnh thông báo trong phần Cài đặt.
- This feature is available to all Pro users. — Tính năng này có cho mọi người dùng Pro.

**Cải tiến**
- The page now loads 40% faster. — Trang giờ tải nhanh hơn 40%.
- We've improved the search accuracy. — Chúng tôi đã cải thiện độ chính xác của tìm kiếm.
- The interface has been redesigned for clarity. — Giao diện đã được thiết kế lại cho rõ ràng hơn.
- Memory usage has been reduced. — Mức dùng bộ nhớ đã giảm.
- Error messages are now easier to understand. — Thông báo lỗi giờ dễ hiểu hơn.
- The installation process is now simpler. — Quá trình cài đặt giờ đơn giản hơn.

**Sửa lỗi**
- Fixed an issue where the app crashed on startup. — Đã sửa lỗi ứng dụng bị sập khi khởi động.
- Resolved a bug that caused duplicate emails. — Đã giải quyết lỗi gây email trùng lặp.
- Fixed a typo in the settings menu. — Đã sửa lỗi chính tả trong menu cài đặt.
- Users were unable to upload files larger than 10 MB. This has been fixed. — Người dùng không tải được tệp lớn hơn 10 MB. Lỗi này đã được sửa.
- Fixed a security vulnerability in the login page. — Đã sửa lỗ hổng bảo mật ở trang đăng nhập.
- The sync problem on Android has been resolved. — Vấn đề đồng bộ trên Android đã được giải quyết.
- Corrected the date format in exported files. — Đã chỉnh định dạng ngày trong tệp xuất ra.

**Thay đổi gây lỗi và ngừng hỗ trợ**
- Breaking change: the old API endpoint has been removed. — Thay đổi gây lỗi: điểm cuối API cũ đã bị gỡ.
- This option is deprecated and will be removed in version 4.0. — Tùy chọn này không còn khuyến khích và sẽ bị gỡ ở phiên bản 4.0.
- Support for Windows 7 has ended. — Đã hết hỗ trợ Windows 7.
- Please update your code to use the new method. — Vui lòng cập nhật mã để dùng phương thức mới.
- This version is not backward compatible. — Phiên bản này không tương thích ngược.
- You'll need to reset your API key after upgrading. — Bạn cần đặt lại khóa API sau khi nâng cấp.
- Existing settings will be migrated automatically. — Cài đặt hiện có sẽ được chuyển đổi tự động.

**Hướng dẫn nâng cấp**
- To upgrade, run the following command. — Để nâng cấp, hãy chạy lệnh sau.
- Back up your data before you upgrade. — Hãy sao lưu dữ liệu trước khi nâng cấp.
- The upgrade takes about 10 minutes. — Việc nâng cấp mất khoảng 10 phút.
- See the migration guide for step-by-step instructions. — Xem hướng dẫn chuyển đổi để biết từng bước.
- This version requires Node.js 18 or later. — Phiên bản này yêu cầu Node.js 18 trở lên.
- If you run into any problems, contact support. — Nếu gặp bất kỳ vấn đề nào, hãy liên hệ bộ phận hỗ trợ.
- The rollout will take place over the next week. — Việc triển khai sẽ diễn ra trong tuần tới.

**Lỗi đã biết và thông báo kế tiếp**
- Known issue: dark mode may not work in older browsers. — Lỗi đã biết: chế độ tối có thể không chạy trên trình duyệt cũ.
- We're working on a fix and will release it soon. — Chúng tôi đang sửa và sẽ phát hành sớm.
- A workaround is to clear your browser cache. — Cách tạm thời là xóa bộ nhớ đệm trình duyệt.
- Stay tuned for more updates. — Hãy đón chờ các cập nhật tiếp theo.
- For more details, see the full changelog. — Để biết thêm chi tiết, xem nhật ký thay đổi đầy đủ.
- We'd love to hear your feedback. — Chúng tôi rất muốn nghe phản hồi của bạn.

**Hỏi và thảo luận trong nhóm**
- Who's writing the release notes this time? — Lần này ai viết release notes?
- Can you review the changelog before we publish? — Bạn xem lại changelog trước khi chúng ta đăng được không?
- Should we mention this as a breaking change? — Có nên ghi cái này là thay đổi gây lỗi không?
- Let's keep it short and clear for users. — Hãy viết ngắn gọn và rõ ràng cho người dùng.
- Is this fix user-facing? — Bản sửa này có ảnh hưởng tới người dùng không?
- Which version number should we use? — Chúng ta nên dùng số phiên bản nào?

## 3. Ngữ pháp

### a. Đặt số phiên bản: Semantic Versioning (MAJOR.MINOR.PATCH)

| Phần | Khi nào tăng | Ví dụ | Nghĩa |
|---|---|---|---|
| **MAJOR** (3.0.0) | Có breaking change | **2.4.1 → 3.0.0** | Bản lớn, không tương thích ngược. |
| **MINOR** (2.5.0) | Thêm tính năng, vẫn tương thích | **2.4.1 → 2.5.0** | Bản nhỏ, có tính năng mới. |
| **PATCH** (2.4.2) | Chỉ sửa lỗi | **2.4.1 → 2.4.2** | Bản vá. |

> Đọc số: **2.5.0** → "two point five point zero"; **v3.1.4** → "version three point one point four".

### b. Thì hiện tại hoàn thành và bị động trong release notes

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have / has + V3** (chủ động) | We **have added** dark mode. | Chúng tôi đã thêm chế độ tối. |
| **has / have been + V3** (bị động) | The bug **has been fixed**. | Lỗi đã được sửa. |
| **is / are now + V3** | Reports **are now sent** automatically. | Báo cáo giờ được gửi tự động. |
| **will be + V3** (kế hoạch) | This option **will be removed** in 4.0. | Tùy chọn này sẽ bị gỡ ở 4.0. |
| **was / were + V3** (lỗi cũ) | Files **were not saved** correctly. | Tệp đã không được lưu đúng. |

> Bị động giúp **tập trung vào kết quả**, hợp với changelog vì người đọc không cần biết ai sửa.

### c. Viết mục changelog: dùng động từ quá khứ hoặc dạng danh từ ngắn

| Kiểu | Ví dụ | Nghĩa |
|---|---|---|
| **V2 (quá khứ) ở đầu dòng** | **Added** export to CSV. | Đã thêm xuất CSV. |
| | **Fixed** login timeout. | Đã sửa lỗi hết hạn đăng nhập. |
| | **Improved** search speed. | Đã cải thiện tốc độ tìm kiếm. |
| | **Removed** the old API. | Đã gỡ API cũ. |
| | **Updated** the privacy policy. | Đã cập nhật chính sách bảo mật. |
| **Nhóm tiêu đề** | **Added / Changed / Fixed / Deprecated / Removed / Security** | Thêm / Thay đổi / Sửa / Không khuyến khích / Gỡ / Bảo mật |

> Mỗi dòng bắt đầu bằng **động từ**, **không cần chủ ngữ** và **không dùng "We"**: *Fixed a crash on startup.* ✔ — *We fixed a crash on startup.* (cũng được, nhưng dài hơn).

### d. now và no longer / not anymore: nói về thay đổi

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **can now + V** | You **can now** export to PDF. | Giờ bạn có thể xuất PDF. |
| **no longer + V / N** | The app **no longer** crashes on startup. | Ứng dụng không còn sập khi khởi động. |
| **is no longer + V3 / adj** | Windows 7 **is no longer supported**. | Windows 7 không còn được hỗ trợ. |
| **not ... anymore** | You **don't** need to restart **anymore**. | Bạn không cần khởi động lại nữa. |
| **instead of + N / V-ing** | Use the new method **instead of** the old one. | Dùng phương thức mới thay cho cái cũ. |

### e. Mệnh lệnh để hướng dẫn nâng cấp

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **V (nguyên mẫu)** | **Back up** your data. | Hãy sao lưu dữ liệu. |
| **Please + V** | **Please update** your API key. | Vui lòng cập nhật khóa API. |
| **Do not + V** | **Do not close** the window during the upgrade. | Đừng đóng cửa sổ trong lúc nâng cấp. |
| **Make sure (that) + mệnh đề** | **Make sure** you have the latest version. | Hãy đảm bảo bạn có phiên bản mới nhất. |
| **Before / After + V-ing** | **Before upgrading**, read the guide. | Trước khi nâng cấp, hãy đọc hướng dẫn. |
| **First / Then / Finally** | **First**, back up. **Then**, run the command. **Finally**, restart. | Trước hết sao lưu. Sau đó chạy lệnh. Cuối cùng khởi động lại. |

### f. Mệnh đề quan hệ "an issue where / a bug that" khi mô tả lỗi

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **an issue where + mệnh đề** | Fixed **an issue where** users couldn't log in. | Sửa lỗi người dùng không đăng nhập được. |
| **a bug that + V** | Resolved **a bug that** caused duplicate emails. | Giải quyết lỗi gây email trùng. |
| **a problem with + N** | Fixed **a problem with** file uploads. | Sửa vấn đề với việc tải tệp. |
| **when + mệnh đề** | The app crashed **when** users opened Settings. | Ứng dụng sập khi người dùng mở Cài đặt. |
| **which + mệnh đề** (bổ sung) | We added filters, **which** makes search faster. | Chúng tôi thêm bộ lọc, giúp tìm nhanh hơn. |

### g. Từ nối khi giải thích nhiều thay đổi

| Từ | Dùng để | Ví dụ | Nghĩa |
|---|---|---|---|
| **In addition** | thêm ý | **In addition**, we fixed several bugs. | Ngoài ra, chúng tôi sửa nhiều lỗi. |
| **Also** | thêm ý (thân mật) | We **also** improved performance. | Chúng tôi cũng cải thiện hiệu năng. |
| **However** | đối lập | **However**, this option is deprecated. | Tuy nhiên, tùy chọn này bị loại bỏ dần. |
| **As a result** | kết quả | **As a result**, pages load faster. | Kết quả là trang tải nhanh hơn. |
| **Therefore** | vì vậy | **Therefore**, please upgrade today. | Vì vậy hãy nâng cấp hôm nay. |
| **Note that** | lưu ý | **Note that** this change is permanent. | Lưu ý thay đổi này là vĩnh viễn. |

### h. Viết ngắn gọn cho người dùng, tránh biệt ngữ

| Quá kỹ thuật | Dễ hiểu hơn | Nghĩa |
|---|---|---|
| *Refactored the auth module.* | **Login is now faster and more secure.** | Đăng nhập giờ nhanh và an toàn hơn. |
| *Fixed NPE in the payment service.* | **Fixed a crash during checkout.** | Sửa lỗi sập khi thanh toán. |
| *Optimized DB queries.* | **Reports now open twice as fast.** | Báo cáo mở nhanh gấp đôi. |
| *Bumped dependencies.* | **Updated libraries to improve security.** | Cập nhật thư viện để tăng bảo mật. |

> Hãy trả lời câu hỏi người dùng quan tâm: **"Điều này có ích gì cho tôi?"**

## 4. Hội thoại mẫu

**Chuẩn bị release notes:**

> **Lan:** Hi Nam, are you ready to write the release notes for version 2.5?
>
> **Nam:** Almost. We added three new features and fixed about ten bugs.
>
> **Lan:** Great. Let's start with the highlights. What's the biggest change?
>
> **Nam:** You can now export reports as PDF. Users have asked for it for months.
>
> **Lan:** Perfect. Please keep the notes short and clear.

**Thảo luận breaking change:**

> **Hoa:** Tuấn, the old API endpoint has been removed in this release.
>
> **Tuấn:** Then it's a breaking change. We should bump the version to 3.0.0.
>
> **Hoa:** Agreed. Should we add a migration guide?
>
> **Tuấn:** Yes. Also, let's announce it by email a week before the release.
>
> **Hoa:** Good idea. I'll write the first draft today.

**Xem lại changelog:**

> **Minh:** Can you review the changelog before we publish it?
>
> **Lan:** Sure. "Refactored the auth module" is too technical for users.
>
> **Minh:** You're right. How about "Login is now faster and more secure"?
>
> **Lan:** Much better. One more thing: please add the known issue about dark mode.
>
> **Minh:** Done. I'll publish it at 3 p.m.

**Hỗ trợ người dùng sau nâng cấp:**

> **Customer:** Hello, I upgraded to the new version, but my API key doesn't work.
>
> **Support:** Thanks for letting us know. After the upgrade, you'll need to reset your API key. It's mentioned in the release notes.
>
> **Customer:** Oh, I missed that. Where can I find it?
>
> **Support:** Go to Settings, then click Reset API Key. I'll also send you the migration guide.
>
> **Customer:** Thank you. That was quick!

**Thông báo cho cả nhóm:**

> **Quản lý:** Everyone, version 2.5 is now live. Please check the release notes.
>
> **Dev:** Did the rollout go smoothly?
>
> **Quản lý:** Yes. It will reach all users over the next three days. If you see any issues, report them in the support channel.
>
> **QA:** Is the Android sync problem resolved?
>
> **Quản lý:** Yes, it has been fixed. Thanks, everyone, for your hard work!

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. changelog → **nhật ký thay đổi**
2. breaking change → **thay đổi gây lỗi tương thích ngược**
3. deprecated → **không còn khuyến khích dùng, sẽ bị loại bỏ**
4. known issue → **lỗi đã biết (chưa sửa xong)**
5. migration guide → **hướng dẫn chuyển đổi**
6. backward compatible → **tương thích ngược**

**Bài 2.** Chọn tăng MAJOR, MINOR hay PATCH:
1. 2.4.1 → 2.4.2, chỉ sửa một lỗi nhỏ. → **PATCH**
2. 2.4.2 → 2.5.0, thêm chế độ tối, vẫn tương thích. → **MINOR**
3. 2.5.0 → 3.0.0, gỡ API cũ. → **MAJOR**
4. 3.0.0 → 3.0.1, sửa lỗi chính tả. → **PATCH**

**Bài 3.** Chuyển sang câu bị động:
1. We have fixed the bug. → **The bug has been fixed.**
2. We removed the old API. → **The old API was removed.**
3. We will remove this option in 4.0. → **This option will be removed in 4.0.**
4. We have improved the search accuracy. → **The search accuracy has been improved.**

**Bài 4.** Điền can now / no longer / anymore:
1. You ___ export reports as PDF. → **can now**
2. The app ___ crashes on startup. → **no longer**
3. You don't need to restart ___. → **anymore**
4. Windows 7 is ___ supported. → **no longer**

**Bài 5.** Viết lại cho dễ hiểu với người dùng:
1. Optimized DB queries. → **Reports now open twice as fast.** (hoặc câu tương tự)
2. Fixed NPE in the payment service. → **Fixed a crash during checkout.**
3. Bumped dependencies. → **Updated libraries to improve security.**
4. Refactored the auth module. → **Login is now faster and more secure.**

**Bài 6.** Viết tự do: Em vừa phát hành phiên bản 2.6 gồm: thêm bộ lọc tìm kiếm, sửa lỗi sập khi tải tệp lớn, và gỡ tùy chọn cũ ở 3.0. Viết release notes 5-6 dòng bằng tiếng Anh.
→ **Mẫu:** Version 2.6 is now available. **Added:** A new search filter helps you find files faster. **Fixed:** Resolved an issue where the app crashed when users uploaded large files. **Deprecated:** The old export option will be removed in version 3.0. Please use the new export method instead. For more details, see the full changelog.
