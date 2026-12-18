# Bài 298: Phát triển web: Front-end và Back-end (Web Development: Front-end & Back-end)

> Ở **Bài 297** bạn đã học hỏi lại và xác nhận đã hiểu. Bài này giúp bạn **mô tả một trang web**, **nói về giao diện (front-end) và phần xử lý phía sau (back-end)**, **trao đổi với đồng nghiệp về lỗi và hiệu năng** và **giải thích công nghệ đang dùng** bằng tiếng Anh. Rất hữu ích khi làm việc với lập trình viên, designer, khách hàng hoặc đối tác nước ngoài.

## 1. Từ vựng

### Front-end (phần giao diện)

| Tiếng Anh | Nghĩa |
|---|---|
| **front-end** | phần giao diện người dùng nhìn thấy |
| **layout** | bố cục |
| **responsive** | tự thích ứng với nhiều kích thước màn hình |
| **browser** | trình duyệt |
| **component** | thành phần giao diện (dùng lại được) |
| **form** | biểu mẫu |
| **button** | nút bấm |
| **dropdown menu** | menu xổ xuống |
| **navigation bar** | thanh điều hướng |
| **font** | phông chữ |
| **animation** | hiệu ứng chuyển động |
| **cross-browser** | chạy được trên nhiều trình duyệt |

### Back-end (phần xử lý phía sau)

| Tiếng Anh | Nghĩa |
|---|---|
| **back-end** | phần xử lý phía máy chủ |
| **server** | máy chủ |
| **database** | cơ sở dữ liệu |
| **endpoint** | điểm cuối của API |
| **request / response** | yêu cầu / phản hồi |
| **authentication** | xác thực (đăng nhập) |
| **session** | phiên làm việc |
| **cache** | bộ nhớ đệm |
| **framework** | khung phần mềm |
| **library** | thư viện |
| **full-stack** | làm cả front-end lẫn back-end |
| **hosting** | dịch vụ lưu trữ web |

### Công việc và lỗi thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **render** | hiển thị (trang, thành phần) |
| **load** | tải (trang) |
| **crash** | bị treo, bị sập |
| **glitch** | lỗi nhỏ, trục trặc |
| **broken link** | liên kết hỏng |
| **404 error** | lỗi không tìm thấy trang |
| **slow to load** | tải chậm |
| **clear the cache** | xóa bộ nhớ đệm |
| **hard refresh** | tải lại trang không dùng cache |
| **mockup** | bản thiết kế mẫu |
| **hand off** | bàn giao |
| **go live** | chính thức đưa lên chạy |

### Cách diễn đạt thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **under the hood** | bên trong (cách hoạt động) |
| **behind the scenes** | phía sau hậu trường |
| **works as expected** | chạy đúng như mong đợi |
| **doesn't work on mobile** | không chạy trên điện thoại |
| **looks off** | trông hơi lệch, sai sai |
| **out of scope** | ngoài phạm vi |
| **a quick fix** | cách sửa nhanh |
| **on my end** | ở phía tôi |

## 2. Mẫu câu

**Mô tả trang web**
- The front-end is what the user sees and clicks. — Front-end là phần người dùng nhìn thấy và bấm vào.
- The back-end handles data, logins and payments. — Back-end xử lý dữ liệu, đăng nhập và thanh toán.
- Our website has a home page, a product page and a contact form. — Website của chúng tôi có trang chủ, trang sản phẩm và biểu mẫu liên hệ.
- The navigation bar stays at the top of every page. — Thanh điều hướng luôn nằm ở đầu mỗi trang.
- The site is responsive, so it works on phones and tablets. — Trang web thích ứng, nên chạy được trên điện thoại và máy tính bảng.
- Users log in with their email and password. — Người dùng đăng nhập bằng email và mật khẩu.
- When you click "Submit", the form sends a request to the server. — Khi bấm "Submit", biểu mẫu gửi yêu cầu đến máy chủ.
- The server sends the data back in a few milliseconds. — Máy chủ gửi dữ liệu lại trong vài mili giây.

**Hỏi về công nghệ đang dùng**
- Which framework are you using for the front-end? — Bạn đang dùng framework nào cho front-end?
- What database does the project use? — Dự án dùng cơ sở dữ liệu nào?
- Are you a front-end or a back-end developer? — Bạn là lập trình viên front-end hay back-end?
- Who is responsible for the login page? — Ai phụ trách trang đăng nhập?
- Where is the website hosted? — Website được lưu trữ ở đâu?
- Is the API ready for the front-end team? — API đã sẵn sàng cho nhóm front-end chưa?
- Do we have a design mockup for this page? — Chúng ta có bản thiết kế mẫu cho trang này chưa?
- How does the site connect to the database? — Trang web kết nối với cơ sở dữ liệu thế nào?

**Báo lỗi giao diện**
- The button doesn't work on mobile. — Nút bấm không chạy trên điện thoại.
- The page looks off in Safari. — Trang trông bị lệch trên Safari.
- The menu overlaps the logo on small screens. — Menu đè lên logo trên màn hình nhỏ.
- The image is too big to fit on the screen. — Hình ảnh quá lớn nên không vừa màn hình.
- The text is too small to read. — Chữ quá nhỏ để đọc.
- I get a 404 error when I click this link. — Tôi gặp lỗi 404 khi bấm liên kết này.
- The form doesn't show an error message when the email is wrong. — Biểu mẫu không hiện thông báo lỗi khi email sai.
- The page takes too long to load. — Trang mất quá nhiều thời gian để tải.

**Báo lỗi back-end**
- The server returns an error when I submit the form. — Máy chủ trả về lỗi khi tôi gửi biểu mẫu.
- The login request fails with a 500 error. — Yêu cầu đăng nhập thất bại với lỗi 500.
- The API is returning empty data. — API đang trả về dữ liệu rỗng.
- The database connection timed out. — Kết nối cơ sở dữ liệu bị quá thời gian.
- Users are being logged out after a few minutes. — Người dùng bị đăng xuất sau vài phút.
- The new endpoint doesn't return the right fields. — Endpoint mới không trả về đúng các trường.
- It works on my end. Can you clear your cache and try again? — Ở phía tôi thì chạy được. Bạn xóa cache rồi thử lại nhé?
- Could you send me the error message from the console? — Bạn gửi tôi thông báo lỗi trong console được không?

**Đề xuất và thảo luận giải pháp**
- We should use a library so that we don't write everything from scratch. — Chúng ta nên dùng thư viện để không phải viết mọi thứ từ đầu.
- We need a cache in order to make the site faster. — Chúng ta cần cache để trang web nhanh hơn.
- Unless we compress the images, the page will stay slow. — Nếu không nén hình ảnh thì trang sẽ vẫn chậm.
- As long as the API is stable, we can start the front-end work. — Miễn là API ổn định thì chúng ta có thể bắt đầu làm front-end.
- It's a quick fix, but it's not a long-term solution. — Đó là cách sửa nhanh nhưng không phải giải pháp lâu dài.
- Let's test it on Chrome, Firefox and Safari before we go live. — Hãy kiểm thử trên Chrome, Firefox và Safari trước khi chính thức chạy.
- That feature is out of scope for this release. — Tính năng đó nằm ngoài phạm vi bản phát hành này.
- Could you hand off the mockups to the developers by Monday? — Bạn bàn giao bản thiết kế mẫu cho lập trình viên trước thứ Hai được không?

**Làm việc giữa designer, front-end và back-end**
- Could you make the button a bit bigger? — Bạn làm nút to hơn một chút được không?
- The design looks great, but it's hard to build exactly like this. — Thiết kế rất đẹp nhưng khó làm đúng như vậy.
- I'll build the component first, and then connect it to the API. — Tôi sẽ làm thành phần giao diện trước, rồi kết nối với API.
- Please tell me when the endpoint is ready. — Hãy báo tôi khi endpoint sẵn sàng nhé.
- I need the data in JSON format. — Tôi cần dữ liệu ở định dạng JSON.
- Which fields should the response include? — Phản hồi nên có những trường nào?
- We can reuse this component on other pages. — Chúng ta có thể dùng lại thành phần này ở các trang khác.
- I'll update the page as soon as the design is approved. — Tôi sẽ cập nhật trang ngay khi thiết kế được duyệt.

**Chuẩn bị đưa website lên chạy**
- Is the website ready to go live? — Website đã sẵn sàng chạy chính thức chưa?
- We will go live on Friday night to avoid disturbing users. — Chúng tôi sẽ chạy chính thức vào tối thứ Sáu để tránh làm phiền người dùng.
- Before launch, we need to check all the links and forms. — Trước khi ra mắt, chúng ta cần kiểm tra mọi liên kết và biểu mẫu.
- The domain name has been connected to the new server. — Tên miền đã được trỏ về máy chủ mới.
- We have to test the site on both desktop and mobile. — Chúng ta phải kiểm thử trên cả máy tính và điện thoại.
- If anything goes wrong, we can roll back to the previous version. — Nếu có sự cố, chúng ta có thể quay về phiên bản trước.
- Please monitor the site for the first hour after launch. — Hãy theo dõi trang web trong giờ đầu sau khi ra mắt.
- Congratulations, the website is finally live! — Chúc mừng, website cuối cùng cũng đã chạy rồi!

## 3. Ngữ pháp

### a. Mệnh đề quan hệ (Relative clauses): who / which / that

| Dùng cho | Từ nối | Ví dụ | Nghĩa |
|---|---|---|---|
| Người | **who / that** | A front-end developer is a person **who** builds the user interface. | Lập trình viên front-end là người xây dựng giao diện. |
| Vật, sự việc | **which / that** | A framework is a tool **which** helps you build apps faster. | Framework là công cụ giúp bạn làm ứng dụng nhanh hơn. |
| Sở hữu | **whose** | I work with a designer **whose** mockups are very clear. | Tôi làm việc với một designer có bản thiết kế rất rõ ràng. |
| Nơi chốn | **where** | This is the server **where** we store the images. | Đây là máy chủ nơi chúng tôi lưu hình ảnh. |

> Dùng để **định nghĩa** hoặc **giải thích** một thuật ngữ cho người khác: *"An endpoint is a URL **that** receives requests."*
>
> **who** chỉ dùng cho người; **which** chỉ dùng cho vật; **that** dùng được cho cả hai trong mệnh đề xác định.
>
> Không nhắc lại đại từ: ✗ *The page that it loads slowly...* → ✓ *The page **that loads slowly**...*

### b. Nói về mục đích: to / in order to / so that

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **to + V** | We use a cache **to speed up** the site. | Chúng tôi dùng cache để tăng tốc trang web. |
| **in order to + V** | We compress images **in order to reduce** the loading time. | Chúng tôi nén hình ảnh để giảm thời gian tải. |
| **so that + mệnh đề** | I wrote a guide **so that** new developers can start quickly. | Tôi viết hướng dẫn để lập trình viên mới có thể bắt đầu nhanh. |
| **be used for + V-ing** | A database **is used for storing** data. | Cơ sở dữ liệu được dùng để lưu trữ dữ liệu. |
| **be used to + V** | This tool **is used to test** APIs. | Công cụ này được dùng để kiểm thử API. |

> **to + V** và **in order to + V** dùng khi **cùng một người** làm và có mục đích; **so that** dùng khi **chủ ngữ khác nhau**.
>
> Phủ định: *in order **not to** break the page*; *so that users **can't** see the data*.
>
> Đừng nhầm **be used to + V** (được dùng để) với **be used to + V-ing** (quen với): *I'm used to working remotely.*

### c. Quá... để không thể / đủ... để: too, enough, so... that

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **too + tính từ + to + V** | The image is **too large to load** quickly. | Hình ảnh quá lớn nên không tải nhanh được. |
| **tính từ + enough + to + V** | The server is **fast enough to handle** 1,000 users. | Máy chủ đủ nhanh để xử lý 1.000 người dùng. |
| **enough + danh từ + to + V** | We don't have **enough time to test** everything. | Chúng tôi không đủ thời gian để kiểm thử mọi thứ. |
| **so + tính từ + that + mệnh đề** | The page is **so slow that** users leave. | Trang chậm đến mức người dùng bỏ đi. |
| **such a/an + danh từ + that** | It's **such a big bug that** we must fix it today. | Đây là lỗi lớn đến mức phải sửa hôm nay. |

> **enough** đứng **sau tính từ** nhưng **trước danh từ**: *good **enough***, *enough **memory***.
>
> **too** mang nghĩa **tiêu cực** (quá mức nên không được); **very** chỉ nhấn mạnh: *very fast* (tốt), *too fast* (nhanh quá, có vấn đề).

### d. Điều kiện: unless / as long as / provided that / in case

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **unless + mệnh đề** (= if... not) | **Unless** you log in, you can't see the dashboard. | Nếu không đăng nhập, bạn không xem được bảng điều khiển. |
| **as long as + mệnh đề** | **As long as** the tests pass, we can deploy. | Miễn là kiểm thử đạt, chúng ta có thể triển khai. |
| **provided (that) + mệnh đề** | **Provided that** the client approves, we will launch on Monday. | Với điều kiện khách hàng duyệt, chúng tôi sẽ ra mắt thứ Hai. |
| **in case + mệnh đề** | Take a backup **in case** something goes wrong. | Hãy sao lưu phòng khi có sự cố. |
| **if + hiện tại, will + V** | **If** the API fails, the page **will show** an error. | Nếu API lỗi, trang sẽ hiện thông báo lỗi. |

> **unless** đã mang nghĩa phủ định, **không** thêm *not*: ✗ *unless you don't log in* → ✓ *unless you log in*.
>
> Sau **if / unless / as long as / in case** dùng **hiện tại đơn** cho tương lai: ✗ *as long as the API will be ready* → ✓ *as long as the API **is** ready*.
>
> **in case** = phòng khi (chuẩn bị trước); **if** = nếu (hành động xảy ra sau khi điều kiện đúng).

### e. Bị động khi mô tả hệ thống (Passive voice)

| Chủ động | Bị động | Nghĩa |
|---|---|---|
| The server **stores** the data. | The data **is stored** on the server. | Dữ liệu được lưu trên máy chủ. |
| The system **sends** an email. | An email **is sent** to the user. | Một email được gửi đến người dùng. |
| We **fixed** the bug yesterday. | The bug **was fixed** yesterday. | Lỗi đã được sửa hôm qua. |
| They **will release** the site next week. | The site **will be released** next week. | Trang web sẽ được phát hành tuần sau. |
| Someone **has changed** the design. | The design **has been changed**. | Thiết kế đã bị thay đổi. |

> Công thức: **be + V3**. Đổi **be** theo thì: *is/are stored*, *was/were fixed*, *will be released*, *has/have been changed*.
>
> Dùng bị động khi **không cần biết hoặc không quan trọng ai làm**, rất phổ biến trong báo cáo và tài liệu kỹ thuật.
>
> Muốn nói rõ người làm, thêm **by**: *The report **was written by** Lan.*

## 4. Hội thoại mẫu

**Giải thích front-end và back-end cho người mới:**

> **Hà:** Sorry, I'm new here. What's the difference between front-end and back-end?
>
> **Tom:** The front-end is the part that users see, like buttons and menus. The back-end is the part that works behind the scenes, like the server and the database.
>
> **Hà:** I see. So when I click "Log in", the front-end sends a request to the back-end?
>
> **Tom:** Exactly. The back-end checks the password and sends a response.
>
> **Hà:** That makes sense now. Thanks!

**Báo lỗi hiển thị trên điện thoại:**

> **Anna:** Nam, the menu doesn't work on mobile.
>
> **Nam:** Which phone are you using?
>
> **Anna:** An iPhone. The menu overlaps the logo, so I can't click anything.
>
> **Nam:** Thanks. Could you send me a screenshot? It works on my end.
>
> **Anna:** Sure. I just sent it to you.
>
> **Nam:** Got it. I'll fix it today, and I'll let you know when it's done.

**Front-end và back-end phối hợp:**

> **Lan:** Minh, is the API ready? I need it in order to finish the product page.
>
> **Minh:** Almost. The endpoint is ready, but it returns empty data.
>
> **Lan:** Do you know when it will be fixed?
>
> **Minh:** I'll fix it by this afternoon. As long as the database is stable, it won't take long.
>
> **Lan:** Great. Which fields will the response include?
>
> **Minh:** Name, price and image. I'll send you an example in JSON format.

**Làm việc với khách hàng về tốc độ trang web:**

> **Client:** Our website is too slow. Customers are leaving.
>
> **Nam:** I understand. The page takes five seconds to load, which is too long.
>
> **Client:** Can you make it faster?
>
> **Nam:** Yes. We will compress the images and use a cache so that the pages load quickly.
>
> **Client:** How long will it take?
>
> **Nam:** About three days, provided that we get access to the server today.
>
> **Client:** OK. I'll send you the login details now.

**Họp trước khi chính thức chạy website:**

> **Manager:** Is the website ready to go live?
>
> **Tom:** Almost. We have tested it on Chrome and Firefox, but we haven't tested it on Safari yet.
>
> **Manager:** Please test it before we launch. Unless it works on all browsers, we can't go live.
>
> **Tom:** Understood. I'll finish by tomorrow morning.
>
> **Manager:** And please take a backup in case something goes wrong.
>
> **Tom:** Will do. If anything fails, we can roll back to the old version.

**Thảo luận thay đổi thiết kế:**

> **Designer:** Could you make the button a bit bigger?
>
> **Hà:** Sure. Is it OK on mobile? The screen is too small for a very large button.
>
> **Designer:** Good point. Let's make it big enough to tap easily, but not so big that it covers the text.
>
> **Hà:** Agreed. I'll update the component and send you a new version.
>
> **Designer:** Thanks. That looks great!

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. responsive → **tự thích ứng với nhiều kích thước màn hình**
2. endpoint → **điểm cuối của API**
3. cache → **bộ nhớ đệm**
4. go live → **chính thức đưa lên chạy**
5. full-stack → **làm cả front-end lẫn back-end**
6. hand off → **bàn giao**

**Bài 2.** Điền who / which / where / whose:
1. A back-end developer is a person ___ works on the server. → **who**
2. A database is a system ___ stores data. → **which**
3. This is the folder ___ we keep all the mockups. → **where**
4. I know a designer ___ work is very clean. → **whose**
5. An API is a tool ___ lets two programs talk to each other. → **which**

**Bài 3.** Điền to / in order to / so that / too / enough:
1. We use a cache ___ speed up the website. → **to** (hoặc **in order to**)
2. I wrote a guide ___ new developers can start quickly. → **so that**
3. The image is ___ large to load fast. → **too**
4. The server is fast ___ to handle 1,000 users. → **enough**
5. We don't have ___ time to test everything. → **enough**

**Bài 4.** Chọn từ đúng:
1. (Unless / If) you log in, you can't see the page. → **Unless**
2. We can deploy (as long as / unless) the tests pass. → **as long as**
3. Take a backup (in case / unless) something goes wrong. → **in case**
4. (If / Unless) the API fails, the page will show an error. → **If**
5. We will launch on Monday (provided that / in case) the client approves. → **provided that**

**Bài 5.** Chuyển sang câu bị động:
1. The server stores the data. → **The data is stored on the server.**
2. We fixed the bug yesterday. → **The bug was fixed yesterday.**
3. They will release the site next week. → **The site will be released next week.**
4. Someone has changed the design. → **The design has been changed.**
5. The system sends an email to users. → **An email is sent to users.**

**Bài 6.** Sửa lỗi sai trong mỗi câu:
1. The page that it loads slowly is the home page. → **The page that loads slowly is the home page.**
2. Unless you don't log in, you can't see the data. → **Unless you log in, you can't see the data.**
3. The image is too large for loading quickly. → **The image is too large to load quickly.**
4. As long as the API will be ready, we can start. → **As long as the API is ready, we can start.**
5. The site was fix yesterday. → **The site was fixed yesterday.**

**Bài 7.** Chọn câu phù hợp nhất cho từng tình huống:
1. Bạn báo nút bấm không chạy trên điện thoại → **The button doesn't work on mobile.**
2. Bạn muốn biết API đã sẵn sàng chưa → **Is the API ready for the front-end team?**
3. Bạn yêu cầu đồng nghiệp xóa bộ nhớ đệm → **It works on my end. Can you clear your cache and try again?**
4. Bạn nhắc kiểm thử trước khi ra mắt → **We have to test the site on all browsers before we go live.**

**Bài 8.** Viết tự do: Em viết 4-5 câu mô tả một trang web em hay dùng (ví dụ trang bán hàng hoặc trang công ty): trang có những phần nào, người dùng làm gì, và em nghĩ cần cải thiện điều gì. Dùng ít nhất một câu với **who/which/that** và một câu với **so that** hoặc **in order to**.
→ **Mẫu:** The website has a home page, a product page and a contact form. It is a site which sells shoes online. Users can log in with their email so that they can see their orders. The product page is too slow to load on mobile. In order to improve it, the team should compress the images.
