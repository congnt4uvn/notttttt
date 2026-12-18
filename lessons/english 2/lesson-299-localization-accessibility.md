# Bài 299: Đa ngôn ngữ và khả năng tiếp cận cho phần mềm (Localization & Accessibility)

> Ở **Bài 298** bạn đã học nói về front-end và back-end. Bài này giúp bạn **bàn về việc đưa sản phẩm ra nhiều thị trường (đa ngôn ngữ)**, **làm cho phần mềm dễ dùng với mọi người (accessibility)**, **báo lỗi dịch thuật và hiển thị** và **trao đổi với đội dịch thuật, designer, QA** bằng tiếng Anh.

## 1. Từ vựng

### Đa ngôn ngữ (localization)

| Tiếng Anh | Nghĩa |
|---|---|
| **localization (l10n)** | địa phương hóa (chỉnh sản phẩm theo từng thị trường) |
| **internationalization (i18n)** | quốc tế hóa (thiết kế để hỗ trợ nhiều ngôn ngữ) |
| **translation** | bản dịch |
| **language pack** | gói ngôn ngữ |
| **locale** | thiết lập vùng/ngôn ngữ (ví dụ vi-VN) |
| **string** | chuỗi văn bản trong phần mềm |
| **hard-coded text** | chữ viết cứng trong mã nguồn |
| **text expansion** | chữ dài ra sau khi dịch |
| **date format** | định dạng ngày |
| **currency** | đơn vị tiền tệ |
| **time zone** | múi giờ |
| **right-to-left (RTL)** | chữ viết từ phải sang trái |

### Khả năng tiếp cận (accessibility)

| Tiếng Anh | Nghĩa |
|---|---|
| **accessibility** | khả năng tiếp cận (người khuyết tật cũng dùng được) |
| **screen reader** | phần mềm đọc màn hình |
| **alt text** | văn bản thay thế cho hình ảnh |
| **color contrast** | độ tương phản màu |
| **keyboard navigation** | điều hướng bằng bàn phím |
| **captions / subtitles** | phụ đề |
| **font size** | cỡ chữ |
| **focus** | trạng thái đang được chọn |
| **visually impaired** | người khiếm thị |
| **hearing impaired** | người khiếm thính |
| **user-friendly** | thân thiện với người dùng |
| **guideline** | hướng dẫn, tiêu chuẩn |

### Công việc và lỗi thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **proofread** | đọc soát lại |
| **mistranslation** | dịch sai |
| **missing translation** | thiếu bản dịch |
| **cut off** | bị cắt mất |
| **overflow** | tràn khỏi khung |
| **garbled text** | chữ bị lỗi font (ký tự lạ) |
| **encoding** | bảng mã ký tự |
| **glossary** | bảng thuật ngữ |
| **style guide** | hướng dẫn văn phong |
| **review** | rà soát, kiểm tra lại |
| **sign off** | duyệt, chốt |
| **roll out** | triển khai dần |

### Cách diễn đạt thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **reach a wider audience** | tiếp cận nhiều đối tượng hơn |
| **get lost in translation** | mất nghĩa khi dịch |
| **sound natural** | nghe tự nhiên |
| **word for word** | dịch từng chữ |
| **make it inclusive** | làm cho mọi người đều dùng được |
| **an afterthought** | việc nghĩ đến sau cùng |
| **from the start** | ngay từ đầu |
| **a deal breaker** | yếu tố quyết định, khiến người ta bỏ đi |

## 2. Mẫu câu

**Bàn về thị trường và ngôn ngữ**
- We want to launch the app in Vietnam and Japan. — Chúng tôi muốn ra mắt ứng dụng ở Việt Nam và Nhật Bản.
- Which languages should we support first? — Chúng ta nên hỗ trợ những ngôn ngữ nào trước?
- Most of our new users come from Thailand. — Phần lớn người dùng mới đến từ Thái Lan.
- Supporting more languages will help us reach a wider audience. — Hỗ trợ nhiều ngôn ngữ hơn sẽ giúp chúng ta tiếp cận nhiều đối tượng hơn.
- Do we have a budget for translation this quarter? — Quý này chúng ta có ngân sách dịch thuật không?
- Let's start with English and Vietnamese, then add more later. — Hãy bắt đầu với tiếng Anh và tiếng Việt, rồi thêm sau.
- The user can change the language in the settings. — Người dùng có thể đổi ngôn ngữ trong phần cài đặt.
- The app should detect the language of the browser automatically. — Ứng dụng nên tự nhận biết ngôn ngữ của trình duyệt.

**Làm việc với đội dịch thuật**
- Could you send me the list of strings to translate? — Bạn gửi tôi danh sách chuỗi cần dịch được không?
- Please follow the glossary and the style guide. — Vui lòng làm theo bảng thuật ngữ và hướng dẫn văn phong.
- Do not translate the product name or the brand name. — Đừng dịch tên sản phẩm hay tên thương hiệu.
- Who will proofread the Vietnamese version? — Ai sẽ đọc soát bản tiếng Việt?
- This sentence sounds too formal. Could you make it more natural? — Câu này nghe quá trang trọng. Bạn viết tự nhiên hơn được không?
- The translation is word for word, so it doesn't sound natural. — Bản dịch là dịch từng chữ nên nghe không tự nhiên.
- What does this button label mean in this context? — Nhãn nút này có nghĩa gì trong ngữ cảnh này?
- I'll send you a screenshot so you can see the context. — Tôi sẽ gửi ảnh chụp màn hình để bạn thấy ngữ cảnh.

**Báo lỗi dịch thuật và hiển thị**
- This text is still in English on the Vietnamese page. — Văn bản này vẫn là tiếng Anh trên trang tiếng Việt.
- The button label is cut off in German. — Nhãn nút bị cắt mất ở bản tiếng Đức.
- The text overflows the box after translation. — Văn bản tràn khỏi khung sau khi dịch.
- Some characters look garbled on the payment page. — Một số ký tự bị lỗi trên trang thanh toán.
- The date is shown as 12/03, but I don't know if it's March or December. — Ngày hiển thị là 12/03, nhưng tôi không biết là tháng Ba hay tháng Mười hai.
- The price is shown in dollars instead of dong. — Giá hiển thị bằng đô la thay vì đồng.
- There is a missing translation in the error message. — Có một bản dịch bị thiếu trong thông báo lỗi.
- This is a mistranslation. It changes the meaning completely. — Đây là bản dịch sai. Nó làm đổi hẳn ý nghĩa.

**Bàn về khả năng tiếp cận**
- Our website must be accessible to everyone. — Website của chúng ta phải dùng được với mọi người.
- Can a screen reader read this page? — Phần mềm đọc màn hình có đọc được trang này không?
- Every image needs alt text. — Mỗi hình ảnh cần có văn bản thay thế.
- The color contrast is too low to read. — Độ tương phản màu quá thấp nên khó đọc.
- Users should be able to use the form with the keyboard only. — Người dùng phải dùng được biểu mẫu chỉ bằng bàn phím.
- We need to add captions to the training videos. — Chúng ta cần thêm phụ đề vào video đào tạo.
- Please don't use color alone to show an error. — Vui lòng đừng chỉ dùng màu sắc để báo lỗi.
- Users should be able to increase the font size without breaking the layout. — Người dùng phải tăng được cỡ chữ mà không làm vỡ bố cục.

**Đề xuất và thuyết phục đồng nghiệp**
- We should think about accessibility from the start, not as an afterthought. — Chúng ta nên nghĩ về khả năng tiếp cận ngay từ đầu, không phải việc nghĩ sau cùng.
- Moving text out of the code will make translation much easier. — Tách chữ ra khỏi mã nguồn sẽ giúp dịch dễ hơn nhiều.
- It might take more time now, but it will save us money later. — Bây giờ có thể tốn thêm thời gian, nhưng sau này sẽ tiết kiệm tiền.
- Although it's extra work, it makes the product better for everyone. — Dù tốn thêm công sức, điều này làm sản phẩm tốt hơn cho mọi người.
- Both the design team and the QA team need to check this. — Cả nhóm thiết kế và nhóm QA đều cần kiểm tra việc này.
- Neither the French nor the German version has been reviewed yet. — Cả bản tiếng Pháp lẫn tiếng Đức đều chưa được rà soát.
- In my opinion, poor translation could be a deal breaker for some customers. — Theo tôi, bản dịch kém có thể khiến một số khách hàng bỏ đi.
- Let's roll out the new language to 10% of users first. — Hãy triển khai ngôn ngữ mới cho 10% người dùng trước.

**Rà soát và chốt phát hành**
- Has the Vietnamese version been reviewed by a native speaker? — Bản tiếng Việt đã được người bản ngữ rà soát chưa?
- We should have asked the translators earlier. — Lẽ ra chúng ta nên hỏi đội dịch sớm hơn.
- We shouldn't have used hard-coded text in the first place. — Lẽ ra chúng ta không nên viết chữ cứng trong mã ngay từ đầu.
- The layout must be tested with long words in other languages. — Bố cục phải được kiểm thử với các từ dài của ngôn ngữ khác.
- I'll update the strings as soon as the new translation arrives. — Tôi sẽ cập nhật các chuỗi ngay khi bản dịch mới về.
- Please sign off on the final text by Thursday. — Vui lòng chốt văn bản cuối cùng trước thứ Năm.
- The issue must be fixed before we release the Japanese version. — Lỗi này phải được sửa trước khi chúng ta phát hành bản tiếng Nhật.
- Thanks to everyone for making the product easier to use. — Cảm ơn mọi người đã làm cho sản phẩm dễ dùng hơn.

## 3. Ngữ pháp

### a. Suy đoán: must / might / could / can't + be

| Mức chắc chắn | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Rất chắc (đúng) | **must + V** | This **must be** a missing translation. | Chắc chắn đây là bản dịch bị thiếu. |
| Có thể | **might / may / could + V** | The font **might be** the problem. | Có thể phông chữ là vấn đề. |
| Rất chắc (không đúng) | **can't + V** | That **can't be** the right language file. | Không thể là tệp ngôn ngữ đúng được. |
| Suy đoán về quá khứ | **must / might / can't + have + V3** | Someone **must have changed** the locale. | Chắc là ai đó đã đổi locale. |

> Dùng để **đoán nguyên nhân lỗi** khi chưa có bằng chứng chắc chắn.
>
> **must** ở đây chỉ **suy đoán**, khác với **must** nghĩa là *phải* (nghĩa vụ): *We **must** add alt text* (phải thêm).
>
> Phủ định của **must** (suy đoán) là **can't**, không phải *mustn't*: ✗ *It mustn't be correct* → ✓ *It **can't be** correct*.

### b. Lẽ ra nên / không nên: should have + V3

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **should have + V3** | We **should have tested** it in German. | Lẽ ra chúng ta nên kiểm thử bằng tiếng Đức. |
| **shouldn't have + V3** | We **shouldn't have hard-coded** the text. | Lẽ ra chúng ta không nên viết chữ cứng. |
| **could have + V3** | We **could have saved** a lot of time. | Lẽ ra chúng ta đã có thể tiết kiệm nhiều thời gian. |
| **needn't have + V3** | You **needn't have translated** the code comments. | Bạn không cần phải dịch phần chú thích trong mã đâu (mà đã dịch). |

> Dùng để **nhìn lại một sai sót đã xảy ra** và rút kinh nghiệm, rất hợp với buổi họp rút kinh nghiệm.
>
> Công thức luôn là **have + V3** (không đổi): ✗ *should had tested* → ✓ *should **have tested***.
>
> Nói **lịch sự** hơn khi nhận trách nhiệm: *I should have checked it first.* (tôi lẽ ra nên kiểm tra trước).

### c. Both / either / neither

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **both A and B** | **Both** the app **and** the website support Vietnamese. | Cả ứng dụng lẫn website đều hỗ trợ tiếng Việt. |
| **either A or B** | You can use **either** English **or** Vietnamese. | Bạn dùng tiếng Anh hoặc tiếng Việt đều được. |
| **neither A nor B** | **Neither** the menu **nor** the footer is translated. | Cả menu lẫn chân trang đều chưa được dịch. |
| **both of / either of / neither of + the/these** | **Neither of** the files is correct. | Không tệp nào đúng cả. |

> **both** đi với **động từ số nhiều**: *Both languages **are** ready.*
>
> **neither** đã mang nghĩa phủ định, **không** thêm *not*: ✗ *Neither file isn't correct* → ✓ *Neither file is correct*.
>
> Sau **either... or / neither... nor**, động từ thường hợp với danh từ **gần nó nhất**.

### d. Liên từ chỉ sự đối lập và nguyên nhân: although / despite / however / because of

| Từ nối | Theo sau | Ví dụ | Nghĩa |
|---|---|---|---|
| **although / even though** | mệnh đề | **Although** the text is short, it's hard to translate. | Dù văn bản ngắn, nó vẫn khó dịch. |
| **despite / in spite of** | danh từ / V-ing | **Despite** the delay, we released it on time. | Mặc dù bị trễ, chúng tôi vẫn phát hành đúng hạn. |
| **however** (đầu câu) | mệnh đề | The design is great. **However**, the contrast is low. | Thiết kế rất đẹp. Tuy nhiên, độ tương phản thấp. |
| **because** | mệnh đề | The text is cut off **because** the button is small. | Chữ bị cắt vì nút nhỏ. |
| **because of** | danh từ / V-ing | The text is cut off **because of** the long German words. | Chữ bị cắt vì các từ tiếng Đức dài. |

> **Không** dùng *although* cùng lúc với *but* trong một câu: ✗ *Although it's hard, but we try* → ✓ *Although it's hard, we try.*
>
> **because + mệnh đề** (có chủ ngữ + động từ); **because of + danh từ** (không có động từ chia).
>
> **however** đứng đầu câu, sau nó có dấu phẩy; có thể thay bằng **but** ở giữa câu.

### e. Động từ + V-ing hay to + V

| Nhóm | Động từ | Ví dụ | Nghĩa |
|---|---|---|---|
| **+ V-ing** | avoid, suggest, consider, finish, keep | We **avoid using** hard-coded text. | Chúng tôi tránh dùng chữ cứng. |
| **+ to + V** | need, want, plan, decide, hope | We **plan to add** two new languages. | Chúng tôi dự định thêm hai ngôn ngữ mới. |
| **cả hai (nghĩa gần như nhau)** | start, begin, like, prefer | We **started to translate / translating** the app. | Chúng tôi bắt đầu dịch ứng dụng. |
| **nghĩa khác nhau** | remember, forget, stop | **Remember to add** alt text. / I **remember adding** it. | Nhớ phải thêm alt text. / Tôi nhớ là đã thêm rồi. |

> **remember / forget + to + V**: việc **chưa làm** (nhớ phải làm). **remember / forget + V-ing**: việc **đã làm** (nhớ lại đã làm).
>
> Sau **giới từ** luôn dùng V-ing: *good at **translating***, *interested in **learning***.
>
> **suggest** đi với V-ing hoặc mệnh đề: *I suggest **adding** captions.* / *I suggest that we **add** captions.*

## 4. Hội thoại mẫu

**Bàn kế hoạch thêm ngôn ngữ mới:**

> **Manager:** We want to launch the app in Vietnam. Which languages should we support first?
>
> **Hà:** I suggest starting with English and Vietnamese. Most of our new users come from there.
>
> **Manager:** Good. Do we have a budget for translation?
>
> **Hà:** Yes, but we need to decide who will proofread the text.
>
> **Manager:** Let's ask a native speaker to review it before we roll it out.

**Báo lỗi dịch thuật:**

> **Tester:** Nam, the button label is cut off in the German version.
>
> **Nam:** It must be because of the long words. German text is usually longer than English.
>
> **Tester:** Also, the error message is still in English.
>
> **Nam:** That might be a missing translation. Could you send me a screenshot?
>
> **Tester:** Sure. I'll send it right now.
>
> **Nam:** Thanks. I'll fix both issues today.

**Làm việc với người dịch:**

> **Translator:** What does "Draft" mean here? Is it a noun or a verb?
>
> **Lan:** It's a noun. It means a document that is not finished yet.
>
> **Translator:** Got it. Should I translate the product name too?
>
> **Lan:** No, please don't translate the brand name. And please follow the glossary.
>
> **Translator:** OK. I'll send the first version tomorrow.
>
> **Lan:** Thank you. Please make it sound natural, not word for word.

**Họp về khả năng tiếp cận:**

> **Anna:** Can a screen reader read our website?
>
> **Tom:** Not completely. Some images don't have alt text, and the color contrast is too low.
>
> **Anna:** We should have thought about this from the start.
>
> **Tom:** I agree. Although it's extra work, it makes the site better for everyone.
>
> **Anna:** Let's fix the alt text first, and then check the keyboard navigation.
>
> **Tom:** Sounds good. I'll make a list of the issues by Friday.

**Rút kinh nghiệm sau khi phát hành:**

> **Lead:** Customers in Germany complained about broken text. What happened?
>
> **Minh:** We shouldn't have used hard-coded text in the first place. Also, we should have tested the layout in German.
>
> **Lead:** I think we all could have been more careful.
>
> **Minh:** True. From now on, both the developers and QA will check long translations.
>
> **Lead:** Good. Please remember to add this to the checklist.

**Thuyết phục đội ngũ đầu tư vào đa ngôn ngữ:**

> **Hà:** I think poor translation could be a deal breaker for some customers.
>
> **Tom:** Maybe, but it will take a lot of time.
>
> **Hà:** It might take more time now, but it will save us money later. Moving the text out of the code will make updates much easier.
>
> **Tom:** That makes sense. Despite the extra work, it's worth doing.
>
> **Hà:** Great. Let's start with 10% of users and roll it out step by step.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. localization → **địa phương hóa (chỉnh sản phẩm theo từng thị trường)**
2. alt text → **văn bản thay thế cho hình ảnh**
3. screen reader → **phần mềm đọc màn hình**
4. glossary → **bảng thuật ngữ**
5. missing translation → **thiếu bản dịch**
6. sign off → **duyệt, chốt**

**Bài 2.** Điền must / might / can't (dùng đúng mức chắc chắn):
1. The text is still in English, so it ___ be a missing translation. (rất chắc) → **must**
2. The font ___ be the problem, but I'm not sure. (có thể) → **might**
3. This ___ be the right file. It has no Vietnamese text at all. (rất chắc là không) → **can't**
4. Someone ___ have changed the locale. The language is different now. (rất chắc) → **must**
5. The server ___ be slow today, but I'm not certain. (có thể) → **might**

**Bài 3.** Điền should have / shouldn't have / could have + V3:
1. We ___ (test) the layout in German. We didn't, and it broke. → **should have tested**
2. We ___ (use) hard-coded text. It caused many problems. → **shouldn't have used**
3. We ___ (save) a lot of time if we had started earlier. → **could have saved**
4. I ___ (ask) the translators first. → **should have asked**
5. They ___ (forget) to add alt text. → **shouldn't have forgotten**

**Bài 4.** Chọn từ đúng:
1. (Both / Neither) the menu and the footer are translated. → **Both**
2. (Neither / Either) file is correct, so we must check again. → **Neither**
3. You can use (either / both) English or Vietnamese. → **either**
4. (Although / Despite) the text is short, it is hard to translate. → **Although**
5. The text is cut off (because / because of) the long words. → **because of**
6. (Despite / However) the delay, we released it on time. → **Despite**

**Bài 5.** Chia động từ trong ngoặc (V-ing hoặc to + V):
1. We avoid ___ (use) hard-coded text. → **using**
2. We plan ___ (add) two new languages. → **to add**
3. Please remember ___ (add) alt text to every image. → **to add**
4. I suggest ___ (check) the keyboard navigation. → **checking**
5. We decided ___ (start) with English and Vietnamese. → **to start**

**Bài 6.** Sửa lỗi sai trong mỗi câu:
1. It mustn't be the right file. → **It can't be the right file.**
2. We should had tested the app in German. → **We should have tested the app in German.**
3. Neither file isn't correct. → **Neither file is correct.**
4. Although it is hard, but we will finish. → **Although it is hard, we will finish.**
5. The text is cut off because the long words. → **The text is cut off because of the long words.**

**Bài 7.** Chọn câu phù hợp nhất cho từng tình huống:
1. Bạn báo chữ trên nút bị cắt → **The button label is cut off in German.**
2. Bạn nhắc người dịch không dịch tên thương hiệu → **Please don't translate the brand name.**
3. Bạn muốn biết phần mềm đọc màn hình có đọc được trang không → **Can a screen reader read this page?**
4. Bạn nhận trách nhiệm vì chưa kiểm tra → **I should have checked it first.**

**Bài 8.** Viết tự do: Em viết 4-5 câu đề xuất với quản lý về việc thêm một ngôn ngữ mới hoặc cải thiện khả năng tiếp cận cho sản phẩm của công ty: lý do, việc cần làm và lợi ích. Dùng ít nhất một câu với **although / despite** và một câu với **should have** hoặc **must / might**.
→ **Mẫu:** I suggest adding Vietnamese to our app. Most of our new users come from Vietnam, so it must be an important market. Although it takes extra work, it will help us reach a wider audience. We should have started earlier, but we can still plan to finish by next quarter. Please let me know if we have a budget for translation.
