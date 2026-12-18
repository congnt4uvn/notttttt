# Bài 300: Quy chuẩn viết mã và cách đặt tên (Coding Standards & Naming Conventions)

> Ở **Bài 299** bạn đã học nói về đa ngôn ngữ và khả năng tiếp cận. Bài này giúp bạn **bàn về quy chuẩn viết mã (coding standards)**, **đặt tên biến/hàm cho rõ ràng**, **viết chú thích và tài liệu ngắn**, **góp ý về phong cách code** và **thuyết phục cả nhóm dùng chung một quy tắc** bằng tiếng Anh.

## 1. Từ vựng

### Quy chuẩn và phong cách code

| Tiếng Anh | Nghĩa |
|---|---|
| **coding standard** | quy chuẩn viết mã |
| **convention** | quy ước |
| **naming convention** | quy ước đặt tên |
| **style guide** | hướng dẫn phong cách viết code |
| **linter** | công cụ kiểm tra lỗi và phong cách code |
| **formatter** | công cụ tự động căn chỉnh định dạng code |
| **indentation** | thụt dòng |
| **consistent** | nhất quán |
| **readable** | dễ đọc |
| **maintainable** | dễ bảo trì |
| **clean code** | code sạch, gọn gàng |
| **best practice** | cách làm tốt nhất, thực hành tốt |

### Đặt tên

| Tiếng Anh | Nghĩa |
|---|---|
| **variable name** | tên biến |
| **function name** | tên hàm |
| **camelCase** | kiểu viết liền, chữ đầu mỗi từ sau viết hoa (userName) |
| **snake_case** | kiểu nối bằng dấu gạch dưới (user_name) |
| **PascalCase** | kiểu viết hoa chữ đầu mỗi từ (UserName) |
| **abbreviation** | từ viết tắt |
| **meaningful name** | tên có ý nghĩa |
| **misleading** | gây hiểu nhầm |
| **self-explanatory** | tự giải thích được, nhìn là hiểu |
| **rename** | đổi tên |
| **prefix / suffix** | tiền tố / hậu tố |
| **constant** | hằng số |

### Chú thích và cấu trúc code

| Tiếng Anh | Nghĩa |
|---|---|
| **comment** | chú thích trong code |
| **docstring** | chuỗi mô tả hàm/lớp |
| **TODO** | ghi chú việc cần làm sau |
| **dead code** | code không còn được dùng |
| **duplicate code** | code bị lặp lại |
| **magic number** | con số xuất hiện không rõ nghĩa trong code |
| **nested** | lồng nhau nhiều tầng |
| **split into** | tách thành |
| **function length** | độ dài của hàm |
| **single responsibility** | mỗi hàm/lớp chỉ làm một việc |
| **clean up** | dọn dẹp |
| **enforce** | bắt buộc áp dụng |

### Cách diễn đạt thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **on the same page** | cùng hiểu và thống nhất với nhau |
| **a matter of taste** | chuyện sở thích cá nhân |
| **rule of thumb** | quy tắc kinh nghiệm |
| **easier said than done** | nói thì dễ, làm mới khó |
| **a quick win** | thành quả nhanh, dễ đạt |
| **nitpick** | bắt bẻ tiểu tiết |
| **at a glance** | nhìn thoáng qua là hiểu |
| **save time in the long run** | về lâu dài sẽ tiết kiệm thời gian |

## 2. Mẫu câu

**Đề xuất áp dụng quy chuẩn**
- We need a coding standard for the whole team. — Chúng ta cần một quy chuẩn viết mã cho cả nhóm.
- Let's agree on one style guide and follow it. — Hãy thống nhất một hướng dẫn phong cách và làm theo.
- Everyone writes code in a different way, so it's hard to read. — Mỗi người viết code một kiểu nên rất khó đọc.
- I suggest using a linter to check our code automatically. — Tôi đề xuất dùng linter để tự động kiểm tra code.
- Can we set up a formatter so we don't argue about spaces? — Chúng ta cài công cụ định dạng để khỏi tranh cãi về dấu cách được không?
- Which style guide is the project using? — Dự án đang dùng hướng dẫn phong cách nào?
- Where can I find the team's coding rules? — Tôi tìm các quy tắc viết code của nhóm ở đâu?
- The standard should be short and easy to follow. — Quy chuẩn nên ngắn gọn và dễ làm theo.

**Bàn về cách đặt tên**
- This variable name is not clear. What does "tmp2" mean? — Tên biến này không rõ ràng. "tmp2" nghĩa là gì?
- Could we rename this function to something more meaningful? — Chúng ta đổi tên hàm này thành tên có ý nghĩa hơn được không?
- The name is misleading because the function also deletes data. — Tên này gây hiểu nhầm vì hàm cũng xóa dữ liệu.
- We use camelCase for variables and PascalCase for classes. — Chúng tôi dùng camelCase cho biến và PascalCase cho lớp.
- Please avoid abbreviations that nobody understands. — Vui lòng tránh các từ viết tắt không ai hiểu.
- A good name should explain itself at a glance. — Một cái tên tốt phải tự giải thích được chỉ với một cái nhìn.
- Function names should start with a verb, like getUser or sendEmail. — Tên hàm nên bắt đầu bằng động từ, như getUser hay sendEmail.
- Boolean names are clearer with is or has, for example isActive. — Tên kiểu boolean rõ hơn khi có is hoặc has, ví dụ isActive.

**Góp ý khi review code về phong cách**
- This function is too long. Could you split it into smaller ones? — Hàm này quá dài. Bạn tách thành các hàm nhỏ hơn được không?
- There are too many nested if statements here. — Ở đây có quá nhiều câu lệnh if lồng nhau.
- This block of code is repeated in three places. — Đoạn code này bị lặp lại ở ba nơi.
- What is this number 86400? Please use a constant instead. — Con số 86400 này là gì? Vui lòng dùng hằng số thay thế.
- This is dead code. We can safely remove it. — Đây là code không còn dùng. Chúng ta có thể xóa an toàn.
- The indentation is inconsistent in this file. — Cách thụt dòng trong tệp này không nhất quán.
- Nitpick: there is an extra blank line here. — Bắt bẻ nhỏ: ở đây thừa một dòng trống.
- Nice and clean! This is very easy to read. — Gọn gàng quá! Cái này rất dễ đọc.

**Chú thích và tài liệu trong code**
- Comments should explain why, not what. — Chú thích nên giải thích lý do, không phải việc code làm gì.
- This part is complicated, so it needs a short comment. — Phần này phức tạp nên cần một chú thích ngắn.
- Please add a docstring to describe the inputs and outputs. — Vui lòng thêm docstring để mô tả đầu vào và đầu ra.
- The comment is outdated. The code has changed since then. — Chú thích đã cũ. Code đã thay đổi từ đó.
- I left a TODO here, and I'll fix it next week. — Tôi để lại một TODO ở đây, tuần sau tôi sẽ sửa.
- Don't comment out old code. Git keeps the history. — Đừng comment lại code cũ. Git đã lưu lịch sử rồi.
- Is there any documentation for this module? — Module này có tài liệu nào không?
- If the code is self-explanatory, you don't need a comment. — Nếu code tự giải thích được thì không cần chú thích.

**Bàn bạc, thuyết phục và nhượng bộ**
- It's more readable to use full names than short ones. — Dùng tên đầy đủ dễ đọc hơn dùng tên ngắn.
- This is the cleanest way to write it, in my opinion. — Theo tôi, đây là cách viết gọn nhất.
- I'm used to snake_case, but I can get used to camelCase. — Tôi quen với snake_case, nhưng tôi có thể làm quen với camelCase.
- I'd rather follow the standard than use my own style. — Tôi thà làm theo quy chuẩn còn hơn dùng phong cách riêng.
- If we had a formatter, we wouldn't waste time on this in reviews. — Nếu có công cụ định dạng, chúng ta sẽ không mất thời gian vào việc này khi review.
- It's a matter of taste, so let's follow the team's choice. — Đây là chuyện sở thích, nên hãy theo lựa chọn của nhóm.
- It might take a while to change, but it'll save time in the long run. — Việc đổi có thể mất thời gian, nhưng về lâu dài sẽ tiết kiệm.
- Let's make sure we're all on the same page. — Hãy chắc rằng tất cả chúng ta cùng thống nhất.

**Triển khai và dọn dẹp code**
- I'll have the linter check every pull request. — Tôi sẽ cho linter kiểm tra mọi pull request.
- Let me clean up the old files before the release. — Để tôi dọn các tệp cũ trước khi phát hành.
- We'll get the new rules added to the CI pipeline. — Chúng tôi sẽ cho thêm các quy tắc mới vào pipeline CI.
- Renaming everything at once is risky. Let's do it step by step. — Đổi tên mọi thứ cùng lúc thì rủi ro. Hãy làm từng bước.
- This is a quick win. It only takes ten minutes. — Đây là thành quả nhanh. Chỉ mất mười phút.
- Please update the README with the new rules. — Vui lòng cập nhật README với các quy tắc mới.
- New team members should read the style guide on their first day. — Thành viên mới nên đọc hướng dẫn phong cách vào ngày đầu tiên.
- Thanks for cleaning up this module. It looks much better now. — Cảm ơn bạn đã dọn module này. Giờ trông tốt hơn nhiều.

## 3. Ngữ pháp

### a. So sánh hơn và so sánh nhất: dùng khi chọn cách viết tốt hơn

| Dạng | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Tính từ ngắn | **adj + er / the adj + est** | This name is **shorter**. / It's **the shortest** one. | Tên này ngắn hơn. / Nó ngắn nhất. |
| Tính từ dài | **more / the most + adj** | This version is **more readable**. | Phiên bản này dễ đọc hơn. |
| Bằng nhau | **as + adj + as** | It's **as fast as** the old one. | Nó nhanh bằng cái cũ. |
| Không bằng | **not as + adj + as** | It's **not as clear as** the first name. | Nó không rõ bằng tên đầu. |
| Càng... càng... | **the + so sánh, the + so sánh** | **The simpler** the code is, **the easier** it is to fix. | Code càng đơn giản thì càng dễ sửa. |

> Bất quy tắc: **good → better → the best**, **bad → worse → the worst**.
>
> Tính từ **1 âm tiết** thêm **-er / -est**; tính từ **2 âm tiết trở lên** dùng **more / most** (*more maintainable*, *the most important*).
>
> Không dùng **more** cùng lúc với **-er**: ✗ *more shorter* → ✓ *shorter*.
>
> Sau so sánh hơn dùng **than**: *This is cleaner **than** that.*

### b. Used to / be used to / get used to: thói quen cũ và sự quen dần

| Cấu trúc | Ý nghĩa | Ví dụ | Nghĩa |
|---|---|---|---|
| **used to + V** | thói quen trong quá khứ (nay không còn) | We **used to use** tabs. | Trước đây chúng tôi dùng tab. |
| **be used to + V-ing / danh từ** | đã quen với | I'**m used to** writing comments. | Tôi quen viết chú thích rồi. |
| **get used to + V-ing / danh từ** | dần quen với | You'll **get used to** the new rules. | Bạn sẽ dần quen với quy tắc mới. |

> **used to + V** (động từ nguyên mẫu), còn **be/get used to + V-ing**: ✗ *I'm used to write* → ✓ *I'm used to **writing***.
>
> Câu hỏi và phủ định của **used to**: *Did you **use to** work here?* / *We **didn't use to** have a linter.*
>
> **be used to** (đã quen) khác **get used to** (đang quen dần): *It was hard at first, but now I'**m used to** it.*

### c. Thể sai khiến: make / let / have / get

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **make + người + V** (ép buộc) | The linter **makes us fix** every warning. | Linter bắt chúng tôi sửa mọi cảnh báo. |
| **let + người + V** (cho phép) | Our lead **lets us choose** the tools. | Trưởng nhóm cho phép chúng tôi chọn công cụ. |
| **have + người + V** (nhờ/giao) | I'll **have Nam check** the names. | Tôi sẽ nhờ Nam kiểm tra các tên. |
| **get + người + to V** (nhờ/thuyết phục) | I'll **get him to review** it. | Tôi sẽ nhờ anh ấy review. |
| **have / get + vật + V3** | We **had the code formatted** automatically. | Chúng tôi cho code được định dạng tự động. |

> Sau **make / let / have** dùng **V không "to"**; sau **get** dùng **to + V**.
>
> Khi dùng **bị động** với **make**, mới thêm **to**: *We **are made to fix** every warning.*
>
> **have / get + vật + V3** nghĩa là **nhờ ai đó làm** việc cho vật đó: *I **got** the names **checked** by the team.*

### d. Câu điều kiện loại 2: giả sử một điều không có thật ở hiện tại

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **If + quá khứ đơn, would + V** | **If** we **had** a style guide, we **would** save time. | Nếu có hướng dẫn phong cách, chúng ta sẽ tiết kiệm thời gian. |
| **If + quá khứ đơn, could + V** | **If** the names were clear, new members **could** learn faster. | Nếu tên rõ ràng, thành viên mới có thể học nhanh hơn. |
| **If I were you, I would + V** | **If I were you, I would** rename it. | Nếu tôi là bạn, tôi sẽ đổi tên nó. |
| **What if + quá khứ đơn?** | **What if** we **used** a formatter? | Nếu chúng ta dùng công cụ định dạng thì sao? |

> Dùng để **đề xuất nhẹ nhàng** và **nói về điều chưa xảy ra**.
>
> Với **be**, dùng **were** cho mọi ngôi: *If I **were** you...*, *If the code **were** shorter...*
>
> Không dùng **would** trong mệnh đề **if**: ✗ *If we would use* → ✓ *If we **used***.
>
> So với loại 1 (*If the test fails, we will fix it.* — việc có thể xảy ra thật), loại 2 là điều **giả định, khó xảy ra**.

### e. Nói về sở thích và lựa chọn: prefer / would rather / would prefer

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **prefer + V-ing + to + V-ing** | I **prefer** short names **to** long ones. | Tôi thích tên ngắn hơn tên dài. |
| **prefer to + V** | I **prefer to** write clear code. | Tôi thích viết code rõ ràng hơn. |
| **would prefer + to V** | I'**d prefer to** keep the old name. | Tôi muốn giữ tên cũ hơn. |
| **would rather + V (than + V)** | I'**d rather** add a comment **than** explain it later. | Tôi thà thêm chú thích còn hơn giải thích sau. |
| **Would you rather...?** | **Would you rather** use tabs or spaces? | Bạn thích dùng tab hay dấu cách hơn? |

> **would rather** đi với **động từ nguyên mẫu không "to"**: ✗ *I'd rather to wait* → ✓ *I'd rather **wait***.
>
> **prefer A to B**: dùng **to** (không dùng *than*): ✗ *prefer tabs than spaces* → ✓ *prefer tabs **to** spaces*.
>
> Phủ định của **would rather**: *I'**d rather not** change it now.* (Tôi thà không đổi bây giờ.)

## 4. Hội thoại mẫu

**Đề xuất quy chuẩn viết mã cho nhóm:**

> **Lead:** Our code looks different in every file. We need a coding standard.
>
> **Hà:** I agree. I suggest using a style guide and a linter.
>
> **Lead:** Which one would you choose?
>
> **Hà:** I'd rather use a popular one. It's easier to find documentation.
>
> **Lead:** Good idea. Please write a short document by Friday.

**Góp ý về tên biến khi review code:**

> **Nam:** Lan, what does "d2" mean in this function?
>
> **Lan:** It's the date of the second order. Sorry, it's not very clear.
>
> **Nam:** If I were you, I would rename it to secondOrderDate.
>
> **Lan:** That's more readable. I'll change it now.
>
> **Nam:** Thanks. A good name should explain itself at a glance.

**Hàm quá dài và code bị lặp:**

> **Tom:** This function is more than 200 lines long. Could you split it into smaller ones?
>
> **Minh:** Sure. Which part should I split first?
>
> **Tom:** The same block is repeated in three places. Let's start with that.
>
> **Minh:** OK. Also, there is a magic number here. I'll use a constant instead.
>
> **Tom:** Great. The simpler the code is, the easier it is to fix.

**Tranh luận về tab và dấu cách:**

> **Anna:** Would you rather use tabs or spaces?
>
> **Tom:** I prefer tabs to spaces, but it's a matter of taste.
>
> **Anna:** Let's follow the team's choice. If we had a formatter, we wouldn't argue about this.
>
> **Tom:** Right. I'll get the formatter added to the project today.
>
> **Anna:** Thanks. I used to use tabs too, but I'm used to spaces now.

**Hướng dẫn thành viên mới:**

> **Newcomer:** Where can I find the team's coding rules?
>
> **Hà:** They're in the README. Please read the style guide on your first day.
>
> **Newcomer:** Is it hard to follow?
>
> **Hà:** Not really. You'll get used to it quickly, and the linter will help you.
>
> **Newcomer:** Great. I'll have a look this afternoon.

**Thuyết phục nhóm dọn dẹp code cũ:**

> **Minh:** I'd like to clean up the old files before the release.
>
> **Lead:** Is it risky?
>
> **Minh:** Renaming everything at once is risky, so let's do it step by step.
>
> **Lead:** It might take a while.
>
> **Minh:** True, but it will save time in the long run. The first step is a quick win. It only takes ten minutes.
>
> **Lead:** OK. Let's make sure we're all on the same page, then start.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. naming convention → **quy ước đặt tên**
2. linter → **công cụ kiểm tra lỗi và phong cách code**
3. dead code → **code không còn được dùng**
4. magic number → **con số xuất hiện không rõ nghĩa trong code**
5. self-explanatory → **tự giải thích được, nhìn là hiểu**
6. a quick win → **thành quả nhanh, dễ đạt**

**Bài 2.** Điền dạng so sánh đúng của tính từ trong ngoặc:
1. This name is ___ (short) than that one. → **shorter**
2. This version is ___ (readable) than the old one. → **more readable**
3. It's ___ (good) way to write it. → **the best**
4. The ___ (simple) the code is, the ___ (easy) it is to fix. → **simpler / easier**
5. The new function is ___ (not / fast) ___ the old one. → **not as fast as**

**Bài 3.** Chọn dạng đúng (used to / be used to / get used to):
1. We (used to / are used to) use tabs, but now we use spaces. → **used to**
2. I (am used to / used to) writing comments every day. → **am used to**
3. You will (get used to / used to) the new rules soon. → **get used to**
4. We (didn't used to / didn't use to) have a linter. → **didn't use to**
5. She is not used to (work / working) with this tool. → **working**

**Bài 4.** Chọn từ đúng (make / let / have / get):
1. The linter (makes / lets) us fix every warning. → **makes**
2. Our lead (lets / makes) us choose the tools. → **lets**
3. I'll have Nam (check / to check) the names. → **check**
4. I'll get Lan (to review / review) my code. → **to review**
5. We had the code (format / formatted) automatically. → **formatted**

**Bài 5.** Chia động từ trong ngoặc (câu điều kiện loại 2 hoặc would rather / prefer):
1. If we ___ (have) a style guide, we would save time. → **had**
2. If I ___ (be) you, I would rename this function. → **were**
3. I'd rather ___ (add) a comment than explain it later. → **add**
4. I prefer short names ___ long ones. (to / than) → **to**
5. What if we ___ (use) a formatter? → **used**

**Bài 6.** Sửa lỗi sai trong mỗi câu:
1. This name is more shorter than that one. → **This name is shorter than that one.**
2. I'm used to write comments. → **I'm used to writing comments.**
3. If we would have a formatter, we would save time. → **If we had a formatter, we would save time.**
4. I'd rather to keep the old name. → **I'd rather keep the old name.**
5. The linter makes us to fix every warning. → **The linter makes us fix every warning.**

**Bài 7.** Chọn câu phù hợp nhất cho từng tình huống:
1. Bạn muốn nhờ đồng nghiệp tách hàm quá dài → **This function is too long. Could you split it into smaller ones?**
2. Bạn muốn đề xuất dùng công cụ kiểm tra code tự động → **I suggest using a linter to check our code automatically.**
3. Bạn muốn nói tên biến này gây hiểu nhầm → **The name is misleading because the function also deletes data.**
4. Bạn muốn nói chú thích nên giải thích lý do → **Comments should explain why, not what.**

**Bài 8.** Viết tự do: Em viết 4-5 câu đề xuất với nhóm về một quy tắc đặt tên hoặc viết code mới: lý do, lợi ích và cách áp dụng. Dùng ít nhất một câu so sánh hơn (**more / -er**) và một câu với **If + quá khứ đơn, would** hoặc **would rather**.
→ **Mẫu:** I suggest using full names for all variables. Full names are more readable than short ones, and new members can learn faster. If we had a clear naming rule, we would spend less time in code reviews. I'd rather set up a linter than check every name by hand. It might take a while, but it will save time in the long run.
