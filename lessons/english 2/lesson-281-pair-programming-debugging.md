# Bài 281: Lập trình cặp và gỡ lỗi cùng đồng nghiệp (Pair Programming & Debugging Together)

> Ở **Bài 280** bạn đã học viết thông báo nội bộ. Bài này giúp bạn **nói chuyện trực tiếp khi cùng đồng nghiệp tìm lỗi**: **chia sẻ màn hình**, **đưa ra giả thuyết**, **đề xuất cách thử**, **hướng dẫn thao tác** và **giải thích điều đã tìm ra**.

## 1. Từ vựng

### Lập trình cặp (pair programming)

| Tiếng Anh | Nghĩa |
|---|---|
| **pair programming** | lập trình cặp (hai người cùng làm một việc) |
| **driver** | người gõ code |
| **navigator** | người định hướng, xem và gợi ý |
| **share my screen** | chia sẻ màn hình của tôi |
| **take over** | tiếp quản, đổi người gõ |
| **session** | buổi làm việc |
| **walk through** | đi lần lượt qua từng bước |
| **on the same page** | cùng hiểu một ý, đồng thuận |
| **quick fix** | cách sửa nhanh |
| **proper solution** | giải pháp đúng đắn, triệt để |
| **take a break** | nghỉ giải lao |
| **fresh pair of eyes** | cái nhìn mới mẻ từ người khác |

### Gỡ lỗi (debugging)

| Tiếng Anh | Nghĩa |
|---|---|
| **debug** | gỡ lỗi |
| **breakpoint** | điểm dừng (khi chạy từng bước) |
| **stack trace** | vết gọi hàm khi lỗi xảy ra |
| **error message** | thông báo lỗi |
| **log / logs** | nhật ký hệ thống |
| **console output** | nội dung hiện ra ở console |
| **reproduce** | tái hiện (lỗi) |
| **expected / actual result** | kết quả mong đợi / thực tế |
| **null pointer / null value** | giá trị rỗng (null) |
| **typo** | lỗi gõ sai chính tả |
| **infinite loop** | vòng lặp vô hạn |
| **memory leak** | rò rỉ bộ nhớ |

### Thao tác và công cụ (actions and tools)

| Tiếng Anh | Nghĩa |
|---|---|
| **scroll down / up** | cuộn xuống / lên |
| **zoom in** | phóng to |
| **highlight** | bôi đậm, tô sáng |
| **comment out** | tạm vô hiệu hóa dòng code bằng comment |
| **print / log a value** | in / ghi ra một giá trị |
| **step into / step over** | vào trong / bỏ qua hàm khi chạy từng bước |
| **rerun** | chạy lại |
| **revert** | quay về bản trước |
| **clear the cache** | xóa bộ nhớ đệm |
| **restart the server** | khởi động lại máy chủ |
| **environment variable** | biến môi trường |
| **dependency** | thư viện phụ thuộc |

## 2. Mẫu câu

**Bắt đầu buổi làm việc cùng nhau**
- Do you have a few minutes to look at something with me? — Bạn có vài phút xem giúp mình cái này không?
- Can I share my screen? — Mình chia sẻ màn hình được không?
- Can you see my screen okay? — Bạn thấy màn hình mình rõ chứ?
- Let me walk you through the problem. — Để mình giải thích từng bước vấn đề.
- I'm stuck on this bug. — Mình đang bí với lỗi này.
- I could use a fresh pair of eyes. — Mình cần người khác nhìn giúp.
- Shall I drive, or do you want to? — Mình gõ nhé, hay bạn gõ?
- Let's switch roles in 20 minutes. — Hai mình đổi vai sau 20 phút nhé.

**Mô tả vấn đề**
- The page crashes when I click the Save button. — Trang bị sập khi mình nhấn nút Save.
- I'm getting a null pointer error on line 42. — Mình gặp lỗi null pointer ở dòng 42.
- It worked yesterday, but it doesn't work today. — Hôm qua chạy được, hôm nay thì không.
- It only happens on the production server. — Lỗi chỉ xảy ra trên máy chủ production.
- The test passes on my machine, but it fails on the server. — Test chạy được trên máy mình nhưng lỗi trên máy chủ.
- I expected it to return a list, but it returns nothing. — Mình mong nó trả về danh sách, nhưng nó không trả gì.
- I can't reproduce the error every time. — Mình không tái hiện được lỗi lúc nào cũng vậy.
- Nothing has changed since the last deployment. — Không có gì thay đổi từ lần triển khai trước.

**Đưa ra giả thuyết**
- It might be a problem with the database connection. — Có thể là vấn đề kết nối cơ sở dữ liệu.
- It must be a typo somewhere. — Chắc chắn là gõ sai chỗ nào đó.
- It can't be the network, because other pages work. — Không thể là mạng, vì các trang khác vẫn chạy.
- It looks like the variable is empty. — Có vẻ biến đang rỗng.
- It seems that the API is returning an error. — Có vẻ API đang trả về lỗi.
- I suspect the cache is the problem. — Mình nghi vấn đề là bộ nhớ đệm.
- My guess is that the config file is wrong. — Mình đoán là tệp cấu hình sai.
- That would explain why the page is so slow. — Điều đó giải thích vì sao trang chậm như vậy.

**Đề xuất cách thử**
- Let's check the logs first. — Hãy xem log trước.
- Why don't we add a breakpoint here? — Sao ta không đặt breakpoint ở đây?
- How about printing the value to the console? — Thử in giá trị ra console thì sao?
- Could you try restarting the server? — Bạn thử khởi động lại máy chủ được không?
- We should isolate the problem first. — Ta nên cô lập vấn đề trước.
- Let's comment out this block and see what happens. — Hãy comment đoạn này lại xem sao.
- Try running it again with the debug flag. — Thử chạy lại với cờ debug.
- If we revert the last commit, we can find out if that caused it. — Nếu hoàn tác commit cuối, ta biết được nó có gây lỗi không.

**Hướng dẫn thao tác khi chia sẻ màn hình**
- Could you scroll down a bit? — Bạn cuộn xuống một chút được không?
- Can you zoom in? The text is too small. — Bạn phóng to được không? Chữ nhỏ quá.
- Click on the second tab. — Nhấn vào tab thứ hai.
- Open the file called config.json. — Mở tệp config.json.
- Go back to the previous function. — Quay lại hàm trước đó.
- Stop there. That's the line I'm talking about. — Dừng ở đó. Đó là dòng mình đang nói.
- Could you highlight that part? — Bạn bôi đậm đoạn đó được không?
- Step into this function, please. — Làm ơn step into hàm này.

**Khi tìm ra nguyên nhân**
- Found it! — Tìm ra rồi!
- Look at this line. We're missing a comma. — Nhìn dòng này. Chúng ta thiếu dấu phẩy.
- The variable was never initialized. — Biến chưa từng được khởi tạo.
- That's the root cause. — Đó là nguyên nhân gốc.
- So that's why it kept failing. — Thì ra đó là lý do nó cứ lỗi.
- I can't believe it was just a typo. — Không tin được chỉ là lỗi gõ sai.
- The fix is easy: we just need to add a null check. — Cách sửa dễ thôi: chỉ cần thêm kiểm tra null.
- Let me rerun the tests to confirm. — Để mình chạy lại test để xác nhận.

**Kết thúc và cảm ơn**
- Thanks for your help. I couldn't have solved it alone. — Cảm ơn bạn. Mình không tự giải quyết nổi.
- I'll write a test so this doesn't happen again. — Mình sẽ viết test để lỗi này không tái diễn.
- Let's add a comment to explain the fix. — Hãy thêm comment giải thích cách sửa.
- Can you review my pull request later? — Lát nữa bạn xem giúp pull request của mình nhé?
- I'll update the ticket with what we found. — Mình sẽ cập nhật ticket với những gì ta tìm ra.
- Let's call it a day. — Hôm nay dừng ở đây nhé.

## 3. Ngữ pháp

### a. Đề xuất và gợi ý: Let's / Why don't we / How about / Shall we / We could / We should

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **Let's + V** | **Let's check** the logs. | Hãy xem log nhé. |
| **Why don't we + V?** | **Why don't we add** a breakpoint? | Sao ta không đặt breakpoint? |
| **How about + V-ing?** | **How about restarting** the server? | Khởi động lại máy chủ thì sao? |
| **Shall we + V?** | **Shall we take** a break? | Ta nghỉ chút nhé? |
| **We could + V** | **We could try** a different approach. | Ta có thể thử cách khác. |
| **We should + V** | **We should write** a test. | Ta nên viết test. |
| **Could you + V?** | **Could you scroll** down? | Bạn cuộn xuống được không? |

> **How about** + **V-ing** (không dùng to V): *How about **adding** a log?* ✔

### b. Phỏng đoán mức độ chắc chắn: must / might / could / can't

| Từ | Mức chắc chắn | Ví dụ | Nghĩa |
|---|---|---|---|
| **must + V** | rất chắc (~90%) | It **must be** a typo. | Chắc chắn là gõ sai. |
| **should + V** | khá chắc | It **should work** now. | Giờ chắc là chạy được. |
| **might / may / could + V** | có thể (~50%) | It **might be** the cache. | Có thể là cache. |
| **can't / couldn't + V** | chắc là không | It **can't be** the network. | Không thể là mạng. |

> Muốn nói về quá khứ: **must / might / can't + have + V3**. *Someone **must have changed** the config.* — Chắc ai đó đã đổi cấu hình. *It **can't have been** my code.* — Không thể là code của mình.

### c. Câu điều kiện loại 0 và loại 1: If + hiện tại

| Loại | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| **Loại 0** (luôn đúng) | If + hiện tại, hiện tại | **If** the value is null, the app **crashes**. | Nếu giá trị là null, ứng dụng sập. |
| **Loại 1** (có thể xảy ra) | If + hiện tại, **will + V** | **If** we revert the commit, the error **will disappear**. | Nếu hoàn tác commit, lỗi sẽ biến mất. |
| **Lệnh / gợi ý** | If + hiện tại, V / **let's** | **If** it fails again, **let's check** the logs. | Nếu lại lỗi, hãy xem log. |
| **unless** (= if not) | **Unless** + hiện tại, will + V | **Unless** we fix this, the release **will be** late. | Trừ khi sửa cái này, bản phát hành sẽ trễ. |

> Sau **if** không dùng **will**: *If it **fails**, ...* ✔ — *If it will fail, ...* ✘.

### d. try + V-ing và try + to V

| Cấu trúc | Nghĩa | Ví dụ |
|---|---|---|
| **try + V-ing** | thử làm gì (để xem kết quả) | **Try restarting** the server. — Thử khởi động lại máy chủ. |
| **try + to V** | cố gắng làm gì (khó) | I **tried to fix** it, but I couldn't. — Mình đã cố sửa nhưng không được. |
| **stop + V-ing** | ngừng làm | **Stop clicking** the button. — Đừng nhấn nút nữa. |
| **remember + to V** | nhớ phải làm | **Remember to save** the file. — Nhớ lưu tệp. |
| **forget + to V** | quên (chưa làm) | I **forgot to add** a semicolon. — Mình quên thêm dấu chấm phẩy. |

### e. Nói về việc đang làm và vừa làm: hiện tại hoàn thành tiếp diễn

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **have / has been + V-ing** | I'**ve been debugging** this for two hours. | Mình đã gỡ lỗi cái này hai tiếng rồi. |
| **have / has been + V-ing** | We'**ve been getting** this error since morning. | Chúng ta gặp lỗi này từ sáng. |
| **have / has + V3** (kết quả) | I'**ve found** the problem. | Mình đã tìm ra vấn đề. |
| **How long have you been + V-ing?** | **How long have you been working** on it? | Bạn làm việc này bao lâu rồi? |
| **for / since** | **for** two hours / **since** 9 a.m. | trong hai giờ / từ 9 giờ sáng |

> **for** + khoảng thời gian (*for two hours*); **since** + mốc (*since Monday*).

### f. It looks like / It seems that / It sounds like

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **It looks like + mệnh đề** | **It looks like** the file is missing. | Có vẻ tệp bị thiếu. |
| **It seems that + mệnh đề** | **It seems that** the server is slow. | Có vẻ máy chủ đang chậm. |
| **It seems to + V** | It **seems to work** now. | Có vẻ giờ chạy được rồi. |
| **It sounds like + mệnh đề** | **It sounds like** a memory problem. | Nghe giống vấn đề bộ nhớ. |
| **apparently** | **Apparently**, the config was changed. | Hình như cấu hình đã bị đổi. |

### g. Câu mệnh lệnh lịch sự và hỏi nhờ

| Mức | Ví dụ | Nghĩa |
|---|---|---|
| Thân mật | **Scroll down.** / **Click here.** | Cuộn xuống. / Nhấn vào đây. |
| Lịch sự | **Could you scroll down, please?** | Bạn cuộn xuống giúp mình nhé? |
| Rất lịch sự | **Would you mind zooming in?** | Phiền bạn phóng to được không? |
| Nhẹ nhàng | **Can you just show me the log?** | Bạn cho mình xem log nhé? |
| Cấm / tránh | **Don't push** to the main branch. | Đừng push lên nhánh main. |

> **Would you mind + V-ing?** — trả lời *Not at all.* (= được chứ), *Sure, no problem.*

### h. Cụm động từ (phrasal verbs) khi gỡ lỗi

| Phrasal verb | Nghĩa | Ví dụ |
|---|---|---|
| **figure out** | tìm ra, hiểu ra | I can't **figure out** why it fails. |
| **look into** | điều tra, xem xét | I'll **look into** it now. |
| **narrow down** | thu hẹp phạm vi | Let's **narrow down** the cause. |
| **rule out** | loại trừ | We can **rule out** the network. |
| **track down** | truy tìm ra | I **tracked down** the bug. |
| **break down** | hỏng, ngừng chạy | The build **broke down**. |
| **run into** | gặp phải | I **ran into** a strange error. |
| **come up with** | nghĩ ra | Let's **come up with** a plan. |
| **go through** | xem lướt qua | Let's **go through** the logs. |
| **pick up** | nhận ra, phát hiện | The test **picked up** the error. |
| **hold on** | khoan đã | **Hold on**, let me check. |
| **sort out** | giải quyết xong | We'll **sort** it **out** today. |

## 4. Hội thoại mẫu

**Nhờ đồng nghiệp xem giúp lỗi:**

> **Lan:** Hi Nam, do you have a few minutes? I'm stuck on a bug.
>
> **Nam:** Sure. What's going on?
>
> **Lan:** The page crashes when I click the Save button. I've been looking at it for two hours.
>
> **Nam:** Okay. Can you share your screen?
>
> **Lan:** Yes, can you see it okay?
>
> **Nam:** I can see it. Could you zoom in a little?

**Tìm hiểu nguyên nhân:**

> **Nam:** What does the error message say?
>
> **Lan:** "Cannot read property name of null."
>
> **Nam:** It looks like the user object is empty. Let's add a breakpoint on line 42.
>
> **Lan:** Done. Now I'll click Save again.
>
> **Nam:** Step into this function, please. Okay, the value is null here.
>
> **Lan:** So the data isn't loading. It must be the API.

**Loại trừ giả thuyết:**

> **Lan:** Maybe it's a network problem?
>
> **Nam:** It can't be the network, because the other pages load fine. Let's check the logs first.
>
> **Lan:** Okay. Scrolling down… Here, the API returns a 500 error.
>
> **Nam:** That explains it. We can rule out the front end. Let's look into the back end.
>
> **Lan:** Good idea. It seems that the database query failed.

**Tìm ra lỗi:**

> **Nam:** Hold on. Look at this line. We're missing a comma in the query.
>
> **Lan:** Oh no. Found it! It was just a typo.
>
> **Nam:** It happens to everyone. Fix it and rerun the tests.
>
> **Lan:** All tests pass now. I couldn't have solved it alone, thanks!
>
> **Nam:** No problem. Let's add a test so this doesn't happen again.

**Lỗi chỉ xảy ra trên server:**

> **Hoa:** The code works on my laptop, but it fails on the staging server.
>
> **Tuấn:** Has anything changed since the last deployment?
>
> **Hoa:** Not that I know of.
>
> **Tuấn:** Someone must have changed an environment variable. Could you compare the config files?
>
> **Hoa:** You're right. The database URL is different. I'll sort it out today.

**Đổi vai trong lập trình cặp:**

> **Minh:** Shall I drive for the first half hour?
>
> **Lan:** Sure. I'll be the navigator and take notes.
>
> **Minh:** If you see anything wrong, just tell me.
>
> **Lan:** Will do. Let's switch roles in 30 minutes.
>
> **Minh:** Sounds good. Let's make sure we're on the same page before we start.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. breakpoint → **điểm dừng**
2. stack trace → **vết gọi hàm khi lỗi xảy ra**
3. typo → **lỗi gõ sai chính tả**
4. reproduce → **tái hiện (lỗi)**
5. revert → **quay về bản trước**
6. navigator → **người định hướng**

**Bài 2.** Chọn từ đúng: must / might / can't:
1. The error appears only sometimes. It ___ be a timing problem. (có thể) → **might**
2. Other pages work fine, so it ___ be the network. (không thể) → **can't**
3. The variable is empty, so someone ___ have deleted it. (chắc chắn) → **must**
4. I'm not sure, but it ___ be the cache. (có thể) → **might**

**Bài 3.** Chia động từ trong ngoặc:
1. How about (restart) ___ the server? → **restarting**
2. If the test fails, we (check) ___ the logs. → **will check**
3. I've (debug) ___ this for two hours. → **been debugging**
4. Remember (save) ___ your file. → **to save**
5. Try (run) ___ it with the debug flag. → **running**

**Bài 4.** Chọn for hoặc since:
1. We've been getting this error ___ Monday. → **since**
2. I've been working on it ___ three hours. → **for**
3. The server has been down ___ 9 a.m. → **since**
4. She has been debugging ___ a long time. → **for**

**Bài 5.** Sắp xếp thành câu hoàn chỉnh:
1. we / add / Why / a / don't / breakpoint → **Why don't we add a breakpoint?**
2. like / looks / the / It / file / missing / is → **It looks like the file is missing.**
3. you / scroll / Could / down / please → **Could you scroll down, please?**
4. we / narrow / the / Let's / cause / down → **Let's narrow down the cause.**

**Bài 6.** Viết tự do: Em nhờ đồng nghiệp xem giúp lỗi trang đăng nhập bị sập. Viết 5-6 câu: nhờ giúp đỡ, mô tả lỗi, nêu một giả thuyết, đề xuất một cách thử và cảm ơn.
→ **Mẫu:** Hi Nam, do you have a few minutes to look at a bug with me? The login page crashes when I click the Login button. I'm getting a null error on line 30. It might be a problem with the API. Why don't we check the logs first? Thanks for your help!
