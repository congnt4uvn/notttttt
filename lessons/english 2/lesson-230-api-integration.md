# Bài 230: Thiết kế API và tích hợp hệ thống (API Design and System Integration)

## 1. Từ vựng

### API và thành phần

| Tiếng Anh | Nghĩa |
|---|---|
| **API (Application Programming Interface)** | giao diện lập trình ứng dụng |
| **endpoint** | điểm cuối (địa chỉ URL của một chức năng API) |
| **request** | yêu cầu gửi đi |
| **response** | phản hồi trả về |
| **client** | bên gọi (ứng dụng/máy khách) |
| **server** | máy chủ, bên xử lý |
| **payload / request body** | dữ liệu gửi kèm trong yêu cầu |
| **header** | phần đầu của yêu cầu/phản hồi |
| **parameter** | tham số |
| **status code** | mã trạng thái |
| **JSON** | định dạng dữ liệu JSON |
| **schema** | cấu trúc, lược đồ dữ liệu |
| **version** | phiên bản |
| **SDK** | bộ công cụ phát triển phần mềm |
| **webhook** | cơ chế tự động gọi về khi có sự kiện |

### Tích hợp và bảo mật

| Tiếng Anh | Nghĩa |
|---|---|
| **integration** | sự tích hợp |
| **third-party service** | dịch vụ của bên thứ ba |
| **authentication** | xác thực (bạn là ai) |
| **authorization** | phân quyền (bạn được làm gì) |
| **API key** | khóa API |
| **access token** | mã truy cập |
| **rate limit** | giới hạn số lượt gọi |
| **timeout** | hết thời gian chờ |
| **retry** | thử lại |
| **pagination** | phân trang dữ liệu |
| **sandbox** | môi trường thử nghiệm |
| **backward compatible** | tương thích ngược |
| **deprecated** | đã lỗi thời, sắp bị gỡ bỏ |
| **breaking change** | thay đổi gây lỗi cho bên đang dùng |
| **mock** | dữ liệu/dịch vụ giả để thử |

### Động từ thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **to call / to invoke** | gọi (API) |
| **to return** | trả về |
| **to retrieve / to fetch** | lấy dữ liệu |
| **to create / to update / to delete** | tạo / cập nhật / xóa |
| **to validate** | kiểm tra tính hợp lệ |
| **to handle (errors)** | xử lý (lỗi) |
| **to authenticate** | xác thực |
| **to integrate with** | tích hợp với |
| **to expose** | mở ra, cung cấp (cho bên ngoài dùng) |
| **to map** | ánh xạ (dữ liệu) |
| **to throttle** | hạn chế tốc độ gọi |
| **to migrate** | chuyển sang (phiên bản/hệ thống mới) |

### Phương thức HTTP và mã trạng thái

| Tiếng Anh | Nghĩa |
|---|---|
| **GET** | lấy dữ liệu |
| **POST** | tạo mới |
| **PUT / PATCH** | cập nhật toàn bộ / một phần |
| **DELETE** | xóa |
| **200 OK** | thành công |
| **201 Created** | đã tạo thành công |
| **400 Bad Request** | yêu cầu sai |
| **401 Unauthorized** | chưa xác thực |
| **403 Forbidden** | không đủ quyền |
| **404 Not Found** | không tìm thấy |
| **429 Too Many Requests** | gọi quá nhiều lần |
| **500 Internal Server Error** | lỗi phía máy chủ |

## 2. Mẫu câu

**Giải thích cách API hoạt động**
- The client sends a request to the server. — Bên gọi gửi yêu cầu đến máy chủ.
- The server returns a response in JSON format. — Máy chủ trả về phản hồi dạng JSON.
- This endpoint returns a list of all orders. — Endpoint này trả về danh sách mọi đơn hàng.
- You need to pass the customer ID as a parameter. — Bạn cần truyền mã khách hàng làm tham số.
- Use a POST request to create a new user. — Dùng yêu cầu POST để tạo người dùng mới.
- Every request must include an access token in the header. — Mọi yêu cầu phải có mã truy cập trong phần header.
- The API supports pagination, so you can get 50 records per page. — API hỗ trợ phân trang nên bạn lấy được 50 bản ghi mỗi trang.
- The response contains the order status and the total amount. — Phản hồi chứa trạng thái đơn hàng và tổng tiền.
- Our API is documented in Swagger. — API của chúng tôi được mô tả bằng Swagger.
- You can test it in the sandbox first. — Bạn có thể thử trong môi trường sandbox trước.

**Hỏi về API của đối tác**
- Do you have API documentation? — Bên bạn có tài liệu API không?
- Which authentication method do you use? — Bên bạn dùng phương thức xác thực nào?
- Is there a sandbox environment for testing? — Có môi trường sandbox để thử không?
- What is the rate limit per minute? — Giới hạn mỗi phút là bao nhiêu lượt gọi?
- Does the API return data in JSON or XML? — API trả dữ liệu dạng JSON hay XML?
- How do we get an API key? — Làm sao để lấy khóa API?
- Can we receive notifications through a webhook? — Chúng tôi nhận thông báo qua webhook được không?
- Will the old version still be supported? — Phiên bản cũ có còn được hỗ trợ không?
- Is the new version backward compatible? — Phiên bản mới có tương thích ngược không?
- Who should we contact if the API goes down? — Nếu API ngừng hoạt động thì liên hệ ai?
- What is the expected response time? — Thời gian phản hồi dự kiến là bao lâu?
- Are there any breaking changes in this release? — Bản phát hành này có thay đổi gây lỗi nào không?

**Báo lỗi khi gọi API**
- I'm getting a 401 error when I call the endpoint. — Tôi bị lỗi 401 khi gọi endpoint này.
- The request failed with a 500 error. — Yêu cầu thất bại với lỗi 500.
- The API doesn't return any data. — API không trả về dữ liệu nào.
- The request timed out after 30 seconds. — Yêu cầu bị hết thời gian chờ sau 30 giây.
- We've exceeded the rate limit. — Chúng tôi đã vượt quá giới hạn số lượt gọi.
- The response format has changed since yesterday. — Định dạng phản hồi đã đổi từ hôm qua.
- The token seems to have expired. — Có vẻ mã truy cập đã hết hạn.
- The field "email" is missing in the response. — Trường "email" bị thiếu trong phản hồi.
- It works in the sandbox, but not in production. — Nó chạy được ở sandbox nhưng không chạy ở môi trường thật.
- Could you check the logs on your side? — Bạn kiểm tra nhật ký bên bạn giúp được không?
- Could you send me the request ID so I can trace it? — Bạn gửi mã yêu cầu để tôi truy vết được không?

**Thiết kế và góp ý**
- I suggest we use a RESTful design. — Tôi đề xuất dùng thiết kế RESTful.
- The endpoint names should be clear and consistent. — Tên endpoint nên rõ ràng và nhất quán.
- We should return meaningful error messages. — Chúng ta nên trả về thông báo lỗi dễ hiểu.
- Let's add a version number to the URL, like /v2/orders. — Hãy thêm số phiên bản vào URL, ví dụ /v2/orders.
- We shouldn't expose sensitive data in the response. — Chúng ta không nên để lộ dữ liệu nhạy cảm trong phản hồi.
- We need to validate the input before saving it. — Ta cần kiểm tra dữ liệu đầu vào trước khi lưu.
- Retrying failed requests is a good idea. — Thử lại các yêu cầu thất bại là một ý hay.
- Should we cache the response to reduce the load? — Ta có nên lưu đệm phản hồi để giảm tải không?
- This field is optional, but that one is required. — Trường này tùy chọn, còn trường kia bắt buộc.

**Lên kế hoạch tích hợp**
- We plan to integrate with the payment gateway next month. — Chúng tôi dự định tích hợp cổng thanh toán vào tháng sau.
- The integration will take about two weeks. — Việc tích hợp sẽ mất khoảng hai tuần.
- We have to map our data fields to theirs. — Chúng tôi phải ánh xạ các trường dữ liệu của mình sang của họ.
- The old API will be deprecated in June. — API cũ sẽ bị ngừng hỗ trợ vào tháng Sáu.
- All clients must migrate to version 2 by then. — Mọi bên dùng phải chuyển sang phiên bản 2 trước thời điểm đó.
- We'll notify partners before making any breaking changes. — Chúng tôi sẽ báo các đối tác trước khi có thay đổi gây lỗi.
- Let's schedule a call to go through the technical details. — Hãy đặt một cuộc gọi để xem qua chi tiết kỹ thuật.
- Please send us the test credentials. — Vui lòng gửi chúng tôi thông tin đăng nhập để thử.

## 3. Ngữ pháp

### a. Mạo từ a / an / the / không mạo từ

| Mạo từ | Dùng khi | Ví dụ | Nghĩa |
|---|---|---|---|
| **a / an** | nói đến **một** thứ chưa xác định, lần đầu nhắc đến | The client sends **a** request. | Bên gọi gửi một yêu cầu. |
| **the** | thứ đã xác định, đã nhắc trước đó, hoặc duy nhất | **The** request contains **an** API key. | Yêu cầu đó chứa một khóa API. |
| **không mạo từ** | danh từ số nhiều hoặc không đếm được nói chung | **Servers** return **data**. | Máy chủ trả về dữ liệu. |

> **an** đứng trước âm nguyên âm: **an** endpoint, **an** API, **an** error. Chú ý theo **cách đọc**: **a** user (đọc "yu"), **an** hour.
> Nhắc lần đầu dùng **a**, nhắc lại dùng **the**: We have **an** error. **The** error is in **the** login endpoint.
> Dùng **the** với thứ duy nhất: **the** internet, **the** database (đang bàn đến).
> Thường **không dùng mạo từ** với: tên công ty, ngôn ngữ, danh từ không đếm được nói chung (**information, data, software, feedback**).

### b. Hiện tại đơn mô tả quy trình và cách hệ thống hoạt động

Khi giải thích hệ thống chạy thế nào, ta dùng **hiện tại đơn** và từ nối trình tự.

| Bước | Ví dụ | Nghĩa |
|---|---|---|
| **First** | **First**, the app sends a login request. | Đầu tiên, ứng dụng gửi yêu cầu đăng nhập. |
| **Then / Next** | **Then**, the server checks the password. | Sau đó, máy chủ kiểm tra mật khẩu. |
| **After that** | **After that**, it returns an access token. | Tiếp theo, nó trả về mã truy cập. |
| **If ... , ...** | **If** the token is invalid, the API returns 401. | Nếu mã không hợp lệ, API trả về 401. |
| **Finally** | **Finally**, the app stores the token. | Cuối cùng, ứng dụng lưu mã lại. |

> Với chủ ngữ ngôi thứ ba số ít (**it, the server, the API**), động từ thêm **-s**: The API **returns** data. The servers **return** data.
> Phủ định: The API **doesn't** return an error (không phải ~~doesn't returns~~).
> Câu hỏi: **Does** the endpoint **support** filtering?

### c. Bị động để mô tả dữ liệu và hành động hệ thống

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **is / are + V3** | Requests **are validated** before they are processed. | Yêu cầu được kiểm tra trước khi xử lý. |
| **was / were + V3** | The data **was sent** twice. | Dữ liệu đã bị gửi hai lần. |
| **can / must / should + be + V3** | Passwords **must be encrypted**. | Mật khẩu phải được mã hóa. |
| **will be + V3** | The old API **will be deprecated** in June. | API cũ sẽ bị ngừng hỗ trợ vào tháng Sáu. |
| **has / have been + V3** | The endpoint **has been updated**. | Endpoint đã được cập nhật. |

> Dùng bị động khi **đối tượng bị tác động** quan trọng hơn người làm.
> Câu hỏi bị động: **Is** the data **encrypted**? **Were** the requests **logged**?
> Khác bài trước: ở đây tập trung vào **mô tả hành vi hệ thống**, không phải ghi biên bản.

### d. Cụm động từ + danh từ (Collocations) hay gặp với API

| Động từ | Danh từ đi kèm | Ví dụ |
|---|---|---|
| **send / make** | a request | The app **sends a request** every 5 seconds. |
| **return / receive** | a response | The API **returns a response** in 200 ms. |
| **handle** | errors, exceptions | We need to **handle errors** properly. |
| **throw / log** | an error / an exception | The code **throws an exception**. |
| **exceed** | the rate limit | We **exceeded the rate limit**. |
| **set up** | authentication | Please **set up authentication** first. |
| **pass** | a parameter | **Pass** the ID **as a parameter**. |
| **make** | a change / a call | They **made a breaking change**. |
| **run** | a test | **Run a test** in the sandbox. |
| **meet** | a requirement | The design **meets** all requirements. |

> Chú ý giới từ: **integrate with** (không phải ~~integrate to~~), **depend on**, **respond to**, **authenticate with**, **return to**, **migrate from A to B**, **compatible with**.
> **Make** dùng với change / call / mistake / decision; **do** dùng với work / research / a test (trong đời thường); trong IT ta thường nói **run a test**.

### e. be able to / be unable to / be required to

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **be able to + V** | Clients **are able to** filter results by date. | Bên dùng có thể lọc kết quả theo ngày. |
| **be unable to + V** | We **were unable to** connect to the server. | Chúng tôi không thể kết nối đến máy chủ. |
| **be required to + V** | Partners **are required to** use HTTPS. | Đối tác bắt buộc phải dùng HTTPS. |
| **be allowed to + V** | Free users **are allowed to** make 100 calls a day. | Người dùng miễn phí được gọi 100 lần mỗi ngày. |
| **be not allowed to + V** | You **aren't allowed to** delete other users' data. | Bạn không được xóa dữ liệu của người dùng khác. |

> **be able to** có thể dùng ở mọi thì: We **will be able to** test it tomorrow. We **haven't been able to** reproduce the error.
> **can** chỉ dùng ở hiện tại; quá khứ dùng **could** hoặc **was able to**. Khi nói đã làm được một lần cụ thể, dùng **was able to**: We **were able to** fix it last night.

## 4. Hội thoại mẫu

> **Mai (backend developer):** Hi Tom, thanks for joining the call. We want to integrate our app with your payment API.
>
> **Tom (partner):** Sure. Have you read the documentation yet?
>
> **Mai:** Yes, I have. But I have a few questions. First, is there a sandbox environment for testing?
>
> **Tom:** Yes, there is. You can request a test API key from our portal.
>
> **Mai:** Great. Which authentication method do you use?
>
> **Tom:** We use OAuth 2.0. Your app sends a request, and the server returns an access token. After that, you must include the token in the header of every call.
>
> **Mai:** Understood. What is the rate limit?
>
> **Tom:** It's 100 requests per minute. If you exceed it, the API returns a 429 error.
>
> **Mai:** Okay. We should add a retry mechanism, then. Also, does the API support webhooks?
>
> **Tom:** Yes. You'll receive a notification as soon as a payment is completed.
>
> **Mai:** Perfect. One more thing: will the current version be supported for long?
>
> **Tom:** Version 1 will be deprecated in June, so you'll need to use version 2. It's backward compatible, but there is one breaking change in the refund endpoint.
>
> **Mai:** Thanks for letting me know. Could you send me the test credentials and the change log?
>
> **Tom:** Of course. I'll send them by email this afternoon.
>
> **Mai:** Thank you. We plan to finish the integration in two weeks, and we'll contact you if we get stuck.

**Tin nhắn báo lỗi trong kênh chat nhóm:**

> **Mai:** Hi team, the payment API returns a 500 error in production, but it works in the sandbox.
>
> **Long:** Did the request time out, or did it fail immediately?
>
> **Mai:** It failed immediately. I've attached the request ID and the logs.
>
> **Long:** Thanks. I'll ask Tom's team to check their logs. In the meantime, let's enable retries so that customers aren't affected.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối cụm tiếng Anh với nghĩa tiếng Việt:
1. endpoint → **điểm cuối của API**
2. rate limit → **giới hạn số lượt gọi**
3. authentication → **xác thực**
4. deprecated → **đã lỗi thời, sắp bị gỡ bỏ**
5. backward compatible → **tương thích ngược**
6. 404 Not Found → **không tìm thấy**

**Bài 2.** Điền mạo từ **a / an / the** hoặc **X** (không mạo từ):
1. The client sends ___ request to the server. → **a**
2. ___ request contains an API key. → **The**
3. We have ___ error in the login endpoint. → **an**
4. APIs return ___ data in JSON format. → **X**
5. I'm waiting for ___ response from the partner. → **a**
6. ___ API we use is very stable. → **The**

**Bài 3.** Chia động từ ở hiện tại đơn (chủ động hoặc bị động):
1. The server ___ (return) a token after login. → **returns**
2. The API ___ (not support) XML. → **doesn't support**
3. Requests ___ (validate) before they are processed. → **are validated**
4. Passwords must ___ (encrypt). → **be encrypted**
5. ___ the endpoint ___ (support) filtering? → **Does ... support**
6. The old API will ___ (deprecate) in June. → **be deprecated**

**Bài 4.** Chọn cụm đúng:
1. We want to integrate (with / to) the payment gateway. → **with**
2. The new version is compatible (with / to) the old one. → **with**
3. They (made / did) a breaking change. → **made**
4. We (exceeded / reached up) the rate limit. → **exceeded**
5. Please (pass / put) the ID as a parameter. → **pass**
6. We need to migrate (from / of) version 1 to version 2. → **from**

**Bài 5.** Điền **be able to / be unable to / be required to / be allowed to** ở dạng phù hợp:
1. Partners ___ use HTTPS. (bắt buộc) → **are required to**
2. We ___ connect to the server last night. (không thể) → **were unable to**
3. Free users ___ make only 100 calls a day. (được phép) → **are allowed to**
4. We ___ test it tomorrow. (sẽ có thể) → **will be able to**
5. We ___ reproduce the error yet. (chưa thể, hiện tại hoàn thành) → **haven't been able to**

**Bài 6.** Viết tự do:
1. Viết 3–4 câu giải thích cách đăng nhập qua API (dùng **First, Then, After that, If**).

→ **Mẫu:** First, the app sends a login request to the server. Then, the server checks the username and password. If they are correct, it returns an access token. After that, the app includes the token in every request.

2. Viết một tin nhắn ngắn (3–4 câu) báo lỗi API cho đối tác và nhờ họ kiểm tra.

→ **Mẫu:** Hi Tom, we're getting a 401 error when we call the orders endpoint. The token was generated an hour ago, so it may have expired. Could you check the logs on your side? I've attached the request ID so you can trace it.

3. Viết 3 câu hỏi để hỏi đối tác trước khi tích hợp API của họ.

→ **Mẫu:** Do you have API documentation? Is there a sandbox environment for testing? What is the rate limit per minute?

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: hỗ trợ khách hàng qua chat/ticket, quản lý ngân sách dự án, thuyết trình demo sản phẩm, quản lý thay đổi và phê duyệt, đi công tác và hội nghị, sao lưu và khôi phục dữ liệu, viết CV và thư xin việc, đàm phán với nhà cung cấp...)
