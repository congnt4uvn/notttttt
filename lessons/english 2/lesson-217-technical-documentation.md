# Bài 217: Viết tài liệu kỹ thuật (Technical Documentation)

## 1. Từ vựng

### Các loại tài liệu

| Tiếng Anh | Nghĩa |
|---|---|
| **documentation (docs)** | tài liệu (kỹ thuật) |
| **user guide / manual** | hướng dẫn sử dụng |
| **README file** | tệp giới thiệu dự án |
| **API reference** | tài liệu tham chiếu API |
| **release notes** | ghi chú phát hành |
| **changelog** | nhật ký thay đổi |
| **FAQ (Frequently Asked Questions)** | câu hỏi thường gặp |
| **tutorial** | bài hướng dẫn từng bước |
| **troubleshooting guide** | hướng dẫn xử lý sự cố |
| **knowledge base** | kho kiến thức |

### Cấu trúc nội dung

| Tiếng Anh | Nghĩa |
|---|---|
| **overview** | tổng quan |
| **prerequisite** | điều kiện tiên quyết |
| **step-by-step instructions** | hướng dẫn từng bước |
| **example / code snippet** | ví dụ / đoạn mã mẫu |
| **parameter** | tham số |
| **syntax** | cú pháp |
| **note / warning / tip** | lưu ý / cảnh báo / mẹo |
| **diagram / screenshot** | sơ đồ / ảnh chụp màn hình |
| **table of contents** | mục lục |
| **version history** | lịch sử phiên bản |

### Viết và biên tập

| Tiếng Anh | Nghĩa |
|---|---|
| **to document** | ghi lại thành tài liệu |
| **to outline** | phác thảo dàn ý |
| **to proofread** | đọc soát lỗi |
| **to update / to revise** | cập nhật / chỉnh sửa |
| **to deprecate** | ngừng khuyến khích dùng (tính năng cũ) |
| **to refer to** | tham khảo / nhắc đến |
| **clear / concise** | rõ ràng / ngắn gọn |
| **up to date / outdated** | cập nhật / lỗi thời |
| **audience** | đối tượng người đọc |
| **consistent** | nhất quán |

## 2. Mẫu câu

**Bàn về tài liệu trong nhóm**
- Who is responsible for the documentation? — Ai chịu trách nhiệm về tài liệu?
- Do we have a README for this project? — Dự án này đã có README chưa?
- The docs are out of date. — Tài liệu đã lỗi thời.
- Where can I find the API reference? — Tôi có thể tìm tài liệu API ở đâu?
- Let's write the guide for beginners first. — Hãy viết hướng dẫn cho người mới trước.
- Who is the target audience of this document? — Đối tượng đọc của tài liệu này là ai?
- We should add more examples. — Chúng ta nên thêm nhiều ví dụ hơn.
- Could you review my draft before I publish it? — Bạn xem bản nháp của tôi trước khi tôi đăng được không?
- Please update the docs whenever you change the code. — Hãy cập nhật tài liệu mỗi khi bạn đổi mã nguồn.
- New team members can learn the system from this page. — Thành viên mới có thể học hệ thống từ trang này.

**Viết hướng dẫn từng bước**
- First, install the latest version of Node.js. — Đầu tiên, cài đặt phiên bản Node.js mới nhất.
- Open the terminal and run the following command. — Mở terminal và chạy lệnh sau.
- Click **Settings**, then select **Security**. — Nhấp vào **Settings**, sau đó chọn **Security**.
- Enter your username and password, and click **Log in**. — Nhập tên đăng nhập và mật khẩu, rồi nhấp **Log in**.
- Make sure the server is running before you continue. — Đảm bảo máy chủ đang chạy trước khi tiếp tục.
- Do not close the window until the installation is complete. — Đừng đóng cửa sổ cho đến khi cài đặt xong.
- Repeat steps 2 and 3 for each user. — Lặp lại bước 2 và 3 cho từng người dùng.
- After that, restart the application. — Sau đó, khởi động lại ứng dụng.
- If you see an error message, go to the troubleshooting section. — Nếu thấy thông báo lỗi, hãy xem phần xử lý sự cố.
- You should now see the dashboard. — Bây giờ bạn sẽ thấy bảng điều khiển.

**Mô tả chức năng và tham số**
- This function returns a list of active users. — Hàm này trả về danh sách người dùng đang hoạt động.
- The `id` parameter is required. — Tham số `id` là bắt buộc.
- The `limit` parameter is optional and defaults to 10. — Tham số `limit` là tùy chọn và mặc định là 10.
- This endpoint is used to create a new account. — Endpoint này dùng để tạo tài khoản mới.
- The request must include a valid token. — Yêu cầu phải có token hợp lệ.
- Passwords can be changed in the profile page. — Mật khẩu có thể được đổi ở trang hồ sơ.
- Data is stored in an encrypted format. — Dữ liệu được lưu ở dạng mã hóa.
- If the request fails, the API returns an error code. — Nếu yêu cầu thất bại, API trả về mã lỗi.
- This feature is only available in the premium plan. — Tính năng này chỉ có trong gói trả phí.
- This method is deprecated; use `getUser()` instead. — Phương thức này đã bị ngừng khuyến khích; hãy dùng `getUser()`.

**Cảnh báo, lưu ý và mẹo**
- Note: this action cannot be undone. — Lưu ý: hành động này không thể hoàn tác.
- Warning: all data will be deleted permanently. — Cảnh báo: toàn bộ dữ liệu sẽ bị xóa vĩnh viễn.
- Tip: use a shortcut to save time. — Mẹo: dùng phím tắt để tiết kiệm thời gian.
- Back up your files before updating. — Hãy sao lưu tệp trước khi cập nhật.
- Be careful not to share your API key. — Cẩn thận đừng chia sẻ khóa API của bạn.
- This step may take several minutes. — Bước này có thể mất vài phút.
- It is recommended that you use the latest version. — Khuyến nghị bạn dùng phiên bản mới nhất.
- For more details, refer to the user guide. — Để biết thêm chi tiết, hãy tham khảo hướng dẫn sử dụng.

**Ghi chú phát hành và nhật ký thay đổi**
- Version 2.1 includes several bug fixes. — Phiên bản 2.1 bao gồm một số bản sửa lỗi.
- We have added a dark mode option. — Chúng tôi đã thêm tùy chọn chế độ tối.
- The login page has been redesigned. — Trang đăng nhập đã được thiết kế lại.
- A bug that caused the app to crash has been fixed. — Lỗi khiến ứng dụng bị treo đã được sửa.
- Performance has been improved by 30%. — Hiệu năng đã được cải thiện 30%.
- The old export feature will be removed in version 3.0. — Tính năng xuất cũ sẽ bị gỡ bỏ ở phiên bản 3.0.
- Known issues: the print preview may load slowly. — Lỗi đã biết: bản xem trước khi in có thể tải chậm.
- Thanks to everyone who reported problems. — Cảm ơn tất cả những ai đã báo lỗi.

**Góp ý và biên tập tài liệu**
- This sentence is too long. Could you shorten it? — Câu này quá dài. Bạn rút gọn được không?
- The instructions are unclear to me. — Phần hướng dẫn này chưa rõ với tôi.
- Please use the same terms throughout the document. — Vui lòng dùng thuật ngữ thống nhất trong toàn bộ tài liệu.
- We need a screenshot to make this step clearer. — Chúng ta cần ảnh chụp màn hình để bước này rõ hơn.
- I found a typo in the second paragraph. — Tôi thấy một lỗi chính tả ở đoạn thứ hai.
- Avoid technical jargon if the readers are beginners. — Tránh thuật ngữ chuyên ngành nếu người đọc là người mới.
- The link to the download page is broken. — Liên kết đến trang tải xuống bị hỏng.
- I'll proofread it and send it back by noon. — Tôi sẽ đọc soát và gửi lại trước trưa.

## 3. Ngữ pháp

### a. Câu mệnh lệnh và cấu trúc song song trong hướng dẫn

Hướng dẫn từng bước dùng **động từ nguyên mẫu ở đầu câu** (không có chủ ngữ). Các bước nên có **cùng một dạng** (song song).

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **V + O** (mệnh lệnh) | **Open** the file. | Mở tệp. |
| **Do not + V** (cấm) | **Do not delete** this folder. | Đừng xóa thư mục này. |
| **Make sure (that) + S + V** | **Make sure** the cable is connected. | Đảm bảo cáp đã được cắm. |
| **Trình tự: First, / Next, / Then, / Finally,** | **First**, log in. **Then**, click Save. | Đầu tiên, đăng nhập. Sau đó, nhấp Save. |
| **Song song** | You can **create**, **edit** and **delete** reports. | Bạn có thể tạo, sửa và xóa báo cáo. |

> Sai song song: ✗ The tool is fast, easy to use and has a low cost. → ✓ The tool is **fast**, **easy to use** and **cheap**.

### b. Bị động với động từ khuyết thiếu: can / must / should / will + be + V3

Tài liệu kỹ thuật thường dùng bị động để tập trung vào **đối tượng**, không nói rõ ai làm.

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **can be + V3** | Files **can be uploaded** from your computer. | Tệp có thể được tải lên từ máy tính. |
| **must be + V3** | The password **must be changed** every 90 days. | Mật khẩu phải được đổi mỗi 90 ngày. |
| **should be + V3** | The docs **should be updated** after each release. | Tài liệu nên được cập nhật sau mỗi bản phát hành. |
| **will be + V3** | This option **will be removed** in the next version. | Tùy chọn này sẽ bị gỡ ở phiên bản sau. |
| **Phủ định: cannot be / must not be + V3** | This action **cannot be undone**. | Hành động này không thể hoàn tác. |
| **has been / have been + V3** | The bug **has been fixed**. | Lỗi đã được sửa. |

> Chỉ thêm tác nhân khi cần: The report **is generated by** the system every night. (by + tác nhân)

### c. Danh từ ghép và danh động từ làm chủ ngữ

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **N + N** (danh từ đứng trước bổ nghĩa, giữ dạng số ít) | **error message**, **user guide**, **password policy** | thông báo lỗi, hướng dẫn sử dụng, chính sách mật khẩu |
| **N + N + N** | **database backup schedule** | lịch sao lưu cơ sở dữ liệu |
| **Số + N (gạch nối, số ít)** | a **10-page** guide, a **two-step** process | hướng dẫn 10 trang, quy trình hai bước |
| **V-ing làm chủ ngữ** | **Writing** clear docs saves time. | Viết tài liệu rõ ràng giúp tiết kiệm thời gian. |
| **V-ing sau giới từ** | Thank you for **reading** this guide. | Cảm ơn bạn đã đọc hướng dẫn này. |

> Không thêm **s** cho danh từ đứng trước: ✗ a users guide → ✓ a **user** guide. ✗ a 10-pages file → ✓ a **10-page** file.

### d. Mệnh đề rút gọn bằng V-ing và V3 (Participle clauses)

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **N + V-ing** (chủ động, = which/that + V) | The function **returning** the user list is slow. | Hàm trả về danh sách người dùng chạy chậm. |
| **N + V3** (bị động, = which/that + be + V3) | The files **stored** in the cloud are encrypted. | Các tệp được lưu trên đám mây đều được mã hóa. |
| **V-ing, S + V** (hai hành động cùng chủ ngữ) | **Using** this command, you can restart the server. | Dùng lệnh này, bạn có thể khởi động lại máy chủ. |
| **After / Before / When + V-ing** | **Before installing** the tool, check your system. | Trước khi cài công cụ, hãy kiểm tra hệ thống. |
| **Given / Provided + N** | **Provided** you have admin rights, you can edit it. | Miễn là bạn có quyền quản trị, bạn có thể sửa. |

> Chỉ rút gọn khi **chủ ngữ hai vế giống nhau**. ✗ Using this command, the server restarts. (server không "dùng" lệnh) → ✓ **Using** this command, **you** can restart the server.

## 4. Hội thoại mẫu

> **Lan (Developer):** Hi Tom, do you have a minute? I've just finished the new API, but the documentation hasn't been written yet.
>
> **Tom (Technical Writer):** Sure. First, who is the target audience: internal developers or customers?
>
> **Lan:** Mostly customers' developers, so the guide should be clear and easy to follow.
>
> **Tom:** Got it. I'll start with an overview, then the prerequisites, and then step-by-step instructions with code snippets.
>
> **Lan:** Great. Don't forget to mention that the access token must be renewed every 24 hours.
>
> **Tom:** Of course. I'll put it in a warning box. Is the `limit` parameter required?
>
> **Lan:** No, it's optional and defaults to 20.
>
> **Tom:** OK. And what about the old endpoint, `/getUsers`?
>
> **Lan:** It has been deprecated and will be removed in version 3.0. Please tell users to use `/users` instead.
>
> **Tom:** Understood. Could you review my draft before I publish it? Some sentences may be too technical for beginners.
>
> **Lan:** No problem. Please send me the link, and I'll check it this afternoon.
>
> **Tom:** Thanks. After publishing, I'll add the changes to the changelog and update the FAQ.
>
> **Lan:** Perfect. Good documentation saves a lot of support time. Thank you, Tom!

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. changelog → **nhật ký thay đổi**
2. prerequisite → **điều kiện tiên quyết**
3. to deprecate → **ngừng khuyến khích dùng**
4. troubleshooting guide → **hướng dẫn xử lý sự cố**
5. outdated → **lỗi thời**

**Bài 2.** Viết lại thành câu mệnh lệnh cho bước hướng dẫn:
1. You should open the Settings menu. → **Open the Settings menu.**
2. You must not close the window. → **Do not close the window.**
3. You need to make sure the server is running. → **Make sure the server is running.**
4. You should click Save at the end. → **Finally, click Save.**

**Bài 3.** Chuyển sang câu bị động với động từ khuyết thiếu:
1. You can change passwords in the profile page. → **Passwords can be changed in the profile page.**
2. Users must update the software every month. → **The software must be updated every month.**
3. We will remove this feature in version 3.0. → **This feature will be removed in version 3.0.**
4. You cannot undo this action. → **This action cannot be undone.**

**Bài 4.** Sửa lỗi danh từ ghép:
1. a users guide → **a user guide**
2. a 10-pages manual → **a 10-page manual**
3. an errors message → **an error message**
4. a three-steps process → **a three-step process**

**Bài 5.** Rút gọn mệnh đề bằng V-ing hoặc V3:
1. The function which returns the user list is slow. → **The function returning the user list is slow.**
2. The files that are stored in the cloud are encrypted. → **The files stored in the cloud are encrypted.**
3. Before you install the tool, check your system. → **Before installing the tool, check your system.**
4. The bug which was reported yesterday has been fixed. → **The bug reported yesterday has been fixed.**

**Bài 6.** Viết 4–5 câu hướng dẫn người dùng cách đặt lại mật khẩu (dùng câu mệnh lệnh có First/Then/Finally, một câu bị động với can/must, và một lời cảnh báo).

→ **Mẫu:** First, click **Forgot password** on the login page. Then, enter your email address and click **Send**. Open the email and click the reset link; the link must be used within 30 minutes. Finally, create a new password and click **Save**. Note: your old password cannot be recovered, so do not share the new one.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: thuyết trình demo sản phẩm, làm việc từ xa, hỗ trợ khách hàng qua chat, đàm phán hợp đồng, quản lý cơ sở dữ liệu, kiểm thử phần mềm, onboarding nhân viên mới, báo cáo doanh thu, đánh giá hiệu suất nhân viên...)
