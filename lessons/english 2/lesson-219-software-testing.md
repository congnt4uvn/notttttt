# Bài 219: Kiểm thử phần mềm (Software Testing and QA)

## 1. Từ vựng

### Loại kiểm thử

| Tiếng Anh | Nghĩa |
|---|---|
| **software testing** | kiểm thử phần mềm |
| **QA (Quality Assurance)** | đảm bảo chất lượng |
| **tester / QA engineer** | kiểm thử viên / kỹ sư QA |
| **unit test** | kiểm thử đơn vị (từng hàm, module nhỏ) |
| **integration test** | kiểm thử tích hợp |
| **regression test** | kiểm thử hồi quy (kiểm tra lỗi cũ có quay lại không) |
| **end-to-end (E2E) test** | kiểm thử toàn bộ luồng người dùng |
| **performance / load test** | kiểm thử hiệu năng / chịu tải |
| **manual testing** | kiểm thử thủ công |
| **automated testing** | kiểm thử tự động |
| **UAT (User Acceptance Testing)** | kiểm thử chấp nhận của người dùng |

### Quy trình và tài liệu

| Tiếng Anh | Nghĩa |
|---|---|
| **test plan** | kế hoạch kiểm thử |
| **test case** | kịch bản / ca kiểm thử |
| **test scenario** | tình huống kiểm thử |
| **test environment** | môi trường kiểm thử |
| **test data** | dữ liệu kiểm thử |
| **expected result / actual result** | kết quả mong đợi / kết quả thực tế |
| **pass / fail** | đạt / không đạt |
| **test coverage** | độ bao phủ của kiểm thử |
| **sign-off** | sự chấp thuận cuối cùng để phát hành |
| **release candidate (RC)** | bản ứng viên phát hành |

### Lỗi và chất lượng

| Tiếng Anh | Nghĩa |
|---|---|
| **defect / bug** | lỗi |
| **severity** | mức độ nghiêm trọng |
| **priority** | mức độ ưu tiên |
| **blocker** | lỗi chặn (không thể tiếp tục) |
| **edge case** | trường hợp biên / hiếm gặp |
| **flaky test** | kiểm thử chập chờn (lúc đạt lúc không) |
| **to reproduce** | tái hiện (lỗi) |
| **to verify** | xác minh |
| **to retest** | kiểm thử lại |
| **to automate** | tự động hóa |
| **to mock** | giả lập (dịch vụ, dữ liệu) |
| **to deploy to staging** | triển khai lên môi trường thử nghiệm |

## 2. Mẫu câu

**Lập kế hoạch kiểm thử**
- We need to write a test plan before the sprint ends. — Chúng ta cần viết kế hoạch kiểm thử trước khi sprint kết thúc.
- What is the scope of this test? — Phạm vi của đợt kiểm thử này là gì?
- Which features should we test first? — Chúng ta nên kiểm thử tính năng nào trước?
- Let's focus on the high-risk areas. — Hãy tập trung vào những khu vực có rủi ro cao.
- How much time do we have for testing? — Chúng ta có bao nhiêu thời gian để kiểm thử?
- We don't have enough time to test everything manually. — Chúng ta không đủ thời gian để kiểm thử mọi thứ bằng tay.
- Both the login page and the payment page must be tested. — Cả trang đăng nhập lẫn trang thanh toán đều phải được kiểm thử.
- The test environment is not ready yet. — Môi trường kiểm thử vẫn chưa sẵn sàng.
- Could you set up some test data for me? — Bạn chuẩn bị giúp tôi một ít dữ liệu kiểm thử được không?
- The release is scheduled for next Friday, so the testing window is tight. — Bản phát hành dự kiến vào thứ Sáu tới nên thời gian kiểm thử rất hạn hẹp.

**Viết và chạy test case**
- Let me walk you through the test case. — Để tôi hướng dẫn bạn từng bước của ca kiểm thử này.
- The expected result is a success message. — Kết quả mong đợi là một thông báo thành công.
- The actual result is a blank page. — Kết quả thực tế là một trang trống.
- The test failed at step three. — Kiểm thử không đạt ở bước ba.
- All the test cases passed. — Tất cả các ca kiểm thử đều đạt.
- Have you run the regression tests yet? — Bạn đã chạy kiểm thử hồi quy chưa?
- I ran the test suite twice, and the results were the same. — Tôi chạy bộ kiểm thử hai lần và kết quả giống nhau.
- Please add a test case for empty input. — Vui lòng thêm một ca kiểm thử cho dữ liệu nhập rỗng.
- Neither the old nor the new version supports this format. — Cả bản cũ lẫn bản mới đều không hỗ trợ định dạng này.
- This test is flaky; it fails once in a while. — Kiểm thử này chập chờn; thỉnh thoảng nó không đạt.

**Báo lỗi và theo dõi lỗi**
- I found a bug while testing the checkout process. — Tôi tìm thấy một lỗi khi kiểm thử quy trình thanh toán.
- I can reproduce it every time. — Lần nào tôi cũng tái hiện được lỗi.
- I can't reproduce the issue on my machine. — Tôi không tái hiện được lỗi trên máy của mình.
- Which browser and version are you using? — Bạn đang dùng trình duyệt nào, phiên bản nào?
- It only happens when the file is larger than 10 MB. — Lỗi chỉ xảy ra khi tệp lớn hơn 10 MB.
- This is a blocker; we can't go on until it's fixed. — Đây là lỗi chặn; chúng ta không thể tiếp tục cho đến khi nó được sửa.
- The severity is high, but the priority is low. — Mức độ nghiêm trọng cao nhưng mức ưu tiên thấp.
- I've attached the screenshot and the log file to the ticket. — Tôi đã đính kèm ảnh chụp màn hình và tệp nhật ký vào phiếu.
- The developer has fixed the bug, so it needs to be retested. — Lập trình viên đã sửa lỗi nên cần kiểm thử lại.
- I've verified the fix, and I'm closing the ticket. — Tôi đã xác minh bản sửa và đang đóng phiếu.

**Tự động hóa kiểm thử**
- We should automate the regression tests. — Chúng ta nên tự động hóa các kiểm thử hồi quy.
- The unit tests run automatically on every commit. — Các kiểm thử đơn vị chạy tự động ở mỗi lần commit.
- The build failed because one test didn't pass. — Bản build thất bại vì một kiểm thử không đạt.
- What is our current test coverage? — Độ bao phủ kiểm thử hiện tại của chúng ta là bao nhiêu?
- We aim for at least 80% coverage. — Chúng ta đặt mục tiêu độ bao phủ ít nhất 80%.
- The more tests we automate, the faster we can release. — Càng tự động hóa nhiều kiểm thử, chúng ta càng phát hành nhanh hơn.
- We mock the payment service so that we don't charge real cards. — Chúng tôi giả lập dịch vụ thanh toán để không bị trừ tiền thẻ thật.
- The tests need fixing before we merge the code. — Các kiểm thử cần được sửa trước khi chúng ta gộp mã.
- Automated tests can't replace manual testing completely. — Kiểm thử tự động không thể thay thế hoàn toàn kiểm thử thủ công.
- It takes about 20 minutes to run the whole suite. — Chạy toàn bộ bộ kiểm thử mất khoảng 20 phút.

**Phát hành và báo cáo**
- Is the build ready for release? — Bản build đã sẵn sàng phát hành chưa?
- We've fixed all the critical bugs, but two minor ones remain. — Chúng tôi đã sửa mọi lỗi nghiêm trọng nhưng còn hai lỗi nhỏ.
- QA has signed off on the release candidate. — QA đã chấp thuận bản ứng viên phát hành.
- Let's deploy to staging first and test it there. — Hãy triển khai lên môi trường thử nghiệm trước và kiểm thử ở đó.
- I'll send the test report by the end of the day. — Tôi sẽ gửi báo cáo kiểm thử trước cuối ngày.
- Out of 120 test cases, 115 passed and 5 failed. — Trong 120 ca kiểm thử, 115 đạt và 5 không đạt.
- We'd better postpone the release if the blocker isn't fixed. — Tốt hơn hết chúng ta nên hoãn phát hành nếu lỗi chặn chưa được sửa.
- Neither of the remaining bugs affects the main features. — Cả hai lỗi còn lại đều không ảnh hưởng đến các tính năng chính.
- Thanks to the new test suite, we found the problem before the customers did. — Nhờ bộ kiểm thử mới, chúng tôi phát hiện vấn đề trước khách hàng.
- Let's review what went wrong and how we can prevent it next time. — Hãy xem lại điều gì đã sai và làm thế nào để tránh lần sau.

## 3. Ngữ pháp

### a. both / either / neither (hai đối tượng)

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **both A and B** (cả hai, động từ số nhiều) | **Both** the unit test **and** the integration test passed. | Cả kiểm thử đơn vị lẫn tích hợp đều đạt. |
| **either A or B** (một trong hai) | You can use **either** Chrome **or** Firefox. | Bạn có thể dùng Chrome hoặc Firefox. |
| **neither A nor B** (không cái nào, nghĩa phủ định) | **Neither** the old build **nor** the new one works. | Cả bản cũ lẫn bản mới đều không chạy. |
| **both of / either of / neither of + the + N số nhiều** | **Neither of** the bugs is critical. | Không lỗi nào trong hai lỗi là nghiêm trọng. |

> Chú ý: **neither** đã mang nghĩa phủ định, không dùng thêm **not**. ✗ Neither of them doesn't work. → ✓ Neither of them works.

### b. need + V-ing và need to be + V3 (việc cần được làm)

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **need to V** (chủ ngữ là người, người đó phải làm) | I **need to retest** the login page. | Tôi cần kiểm thử lại trang đăng nhập. |
| **need + V-ing** (chủ ngữ là vật, nghĩa bị động) | The login page **needs retesting**. | Trang đăng nhập cần được kiểm thử lại. |
| **need to be + V3/ed** (nghĩa tương đương, trang trọng hơn) | The login page **needs to be retested**. | Trang đăng nhập cần được kiểm thử lại. |
| **want / deserve / require + V-ing** | This code **requires testing**. | Đoạn mã này cần được kiểm thử. |
| **don't need to V** (không cần làm) | You **don't need to test** this module. | Bạn không cần kiểm thử mô-đun này. |

> **need + V-ing** chỉ dùng khi chủ ngữ là vật. ✗ I need testing the app. → ✓ I need **to test** the app. / The app needs **testing**.

### c. Giới từ + V-ing (before / after / by / without / instead of / responsible for)

Sau giới từ, động từ luôn ở dạng **V-ing**.

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **before / after + V-ing** | **After running** the tests, I sent the report. | Sau khi chạy kiểm thử, tôi gửi báo cáo. |
| **by + V-ing** (bằng cách) | We reduce bugs **by writing** more unit tests. | Chúng tôi giảm lỗi bằng cách viết thêm kiểm thử đơn vị. |
| **without + V-ing** | Don't release **without testing** first. | Đừng phát hành mà không kiểm thử trước. |
| **instead of + V-ing** | **Instead of testing** manually, let's automate it. | Thay vì kiểm thử thủ công, hãy tự động hóa. |
| **be responsible for + V-ing** | She **is responsible for writing** test cases. | Cô ấy chịu trách nhiệm viết ca kiểm thử. |
| **be good at / be used to / look forward to + V-ing** | I'm **good at finding** edge cases. | Tôi giỏi tìm trường hợp biên. |
| **thank you for / apologize for + V-ing** | Thanks **for fixing** the bug so quickly. | Cảm ơn vì đã sửa lỗi nhanh như vậy. |

### d. So sánh kép và It takes / It is + adj + to V

| Mẫu | Ví dụ | Nghĩa |
|---|---|---|
| **The + so sánh hơn, the + so sánh hơn** | **The earlier** we find a bug, **the cheaper** it is to fix. | Càng tìm lỗi sớm, càng rẻ để sửa. |
| **The more + S + V, the more + S + V** | **The more** we test, **the more** confident we feel. | Càng kiểm thử nhiều, chúng tôi càng tự tin. |
| **It takes + (người) + thời gian + to V** | **It takes** me two hours **to run** all the tests. | Tôi mất hai giờ để chạy tất cả kiểm thử. |
| **It is + adj + to V** | **It is important to write** clear test cases. | Việc viết ca kiểm thử rõ ràng rất quan trọng. |
| **It is + adj + for + người + to V** | **It is hard for us to test** every device. | Chúng tôi rất khó kiểm thử mọi thiết bị. |

> Mẫu so sánh kép: dùng **the** ở cả hai vế. ✗ More we test, better the product is. → ✓ **The more** we test, **the better** the product is.

## 4. Hội thoại mẫu

> **Linh (QA Engineer):** Hi Tom, do you have a minute? I found a bug in the checkout process.
>
> **Tom (Developer):** Sure, Linh. What happens exactly?
>
> **Linh:** When the user applies a discount code and then changes the quantity, the total price becomes zero.
>
> **Tom:** Hmm, that's serious. Can you reproduce it every time?
>
> **Linh:** Yes, I can. I've tried it on both Chrome and Firefox, and the result is the same. I've attached the screenshot and the log file to the ticket.
>
> **Tom:** Thanks for reporting it so clearly. I think the discount function needs fixing. What's the severity?
>
> **Linh:** I'd say it's a blocker. We can't release the build until it's fixed.
>
> **Tom:** Understood. The earlier I start, the sooner we can retest. I'll fix it this afternoon.
>
> **Linh:** Great. After you push the fix, I'll rerun the regression tests. It takes about 20 minutes to run the whole suite.
>
> **Tom:** Please add a test case for this scenario as well, so that the bug doesn't come back.
>
> **Linh:** Of course. I'll also automate it instead of testing it manually. If everything passes, I'll sign off on the release candidate tomorrow morning.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. regression test → **kiểm thử hồi quy**
2. edge case → **trường hợp biên / hiếm gặp**
3. expected result → **kết quả mong đợi**
4. flaky test → **kiểm thử chập chờn**
5. sign-off → **sự chấp thuận cuối cùng để phát hành**

**Bài 2.** Chọn từ đúng (both / either / neither):
1. ___ the login page and the search page passed the test. → **Both**
2. You can report the bug by email or in the ticket system. You can use ___ method. → **either**
3. ___ of the two builds works on mobile. → **Neither**
4. ___ the developer nor the tester knew the cause. → **Neither**
5. The test can run on ___ Windows or Linux. → **either**

**Bài 3.** Hoàn thành câu bằng dạng đúng (V-ing hoặc to V hoặc to be V3):
1. This module needs ___ (test) before release. → **testing** (hoặc **to be tested**)
2. I need ___ (write) a new test case. → **to write**
3. The old tests need ___ (update). → **updating** (hoặc **to be updated**)
4. You don't need ___ (retest) the whole app. → **to retest**
5. The build requires ___ (check) again. → **checking**

**Bài 4.** Điền giới từ và dạng đúng của động từ trong ngoặc:
1. ___ (run) the tests, she wrote the report. (after) → **After running**
2. We find more bugs ___ (use) automated tests. (by) → **by using**
3. Don't deploy ___ (ask) QA for approval. (without) → **without asking**
4. ___ (fix) it by hand, let's write a script. (instead of) → **Instead of fixing**
5. He is responsible ___ (maintain) the test environment. (for) → **for maintaining**

**Bài 5.** Viết lại câu bằng so sánh kép (The ... the ...):
1. We find a bug early. It is cheap to fix. → **The earlier we find a bug, the cheaper it is to fix.**
2. We test a lot. We feel confident. → **The more we test, the more confident we feel.**
3. The test suite is large. It runs slowly. → **The larger the test suite is, the more slowly it runs.**
4. The report is clear. The team understands quickly. → **The clearer the report is, the more quickly the team understands.**

**Bài 6.** Viết lại bằng It takes / It is + adj + to V:
1. I spend 30 minutes running the smoke test. → **It takes me 30 minutes to run the smoke test.**
2. Writing clear bug reports is important. → **It is important to write clear bug reports.**
3. Testing on every device is difficult for us. → **It is difficult for us to test on every device.**
4. The build takes ten minutes to finish. (dùng It takes) → **It takes ten minutes for the build to finish.**

**Bài 7.** Viết 4–5 câu báo cáo một lỗi cho lập trình viên (nêu lỗi xảy ra khi nào, kết quả mong đợi và thực tế, mức độ nghiêm trọng; dùng ít nhất một cấu trúc both/neither hoặc need + V-ing).

→ **Mẫu:** Hi Nam, I found a bug on the profile page. When I upload a photo larger than 5 MB, the page shows a blank screen. The expected result is an error message, but the actual result is a blank page. I can reproduce it on both Chrome and Edge, and the upload function needs fixing. The severity is medium, so please fix it before the next release.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: onboarding nhân viên mới, báo cáo doanh thu, đánh giá hiệu suất nhân viên, lập kế hoạch dự án, đàm phán hợp đồng, thuyết trình demo sản phẩm, quản lý cơ sở dữ liệu, hỗ trợ khách hàng qua chat...)
