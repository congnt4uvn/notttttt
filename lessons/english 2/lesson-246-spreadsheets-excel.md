# Bài 246: Excel và bảng tính (Spreadsheets and Excel)

## 1. Từ vựng

### Thành phần của bảng tính

| Tiếng Anh | Nghĩa |
|---|---|
| **spreadsheet** | bảng tính |
| **workbook** | tệp Excel (gồm nhiều sheet) |
| **worksheet / sheet** | trang tính |
| **cell** | ô |
| **row** | hàng |
| **column** | cột |
| **range** | vùng dữ liệu (ví dụ A1:A10) |
| **header row** | hàng tiêu đề |
| **formula** | công thức |
| **function** | hàm (SUM, IF, VLOOKUP...) |
| **pivot table** | bảng tổng hợp (PivotTable) |
| **chart / graph** | biểu đồ |

### Thao tác với dữ liệu

| Tiếng Anh | Nghĩa |
|---|---|
| **to sort** | sắp xếp |
| **to filter** | lọc |
| **to merge cells** | gộp ô |
| **to freeze panes** | cố định hàng/cột |
| **conditional formatting** | định dạng có điều kiện |
| **data validation** | kiểm tra dữ liệu nhập (danh sách thả xuống...) |
| **duplicate** | giá trị trùng lặp |
| **to remove duplicates** | xóa dữ liệu trùng |
| **shortcut** | phím tắt |
| **macro** | macro (chuỗi thao tác tự động) |
| **to export / import** | xuất / nhập dữ liệu |
| **read-only** | chỉ đọc |

### Hàm và lỗi thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **SUM / AVERAGE** | tính tổng / trung bình |
| **COUNT / COUNTIF** | đếm / đếm theo điều kiện |
| **IF** | hàm điều kiện |
| **VLOOKUP / XLOOKUP** | hàm tra cứu |
| **absolute reference ($A$1)** | tham chiếu tuyệt đối |
| **relative reference (A1)** | tham chiếu tương đối |
| **#N/A** | lỗi không tìm thấy giá trị |
| **#REF!** | lỗi tham chiếu (ô bị xóa) |
| **#DIV/0!** | lỗi chia cho 0 |
| **#VALUE!** | lỗi sai kiểu dữ liệu |
| **circular reference** | tham chiếu vòng |
| **to autofill** | tự điền dữ liệu bằng cách kéo |

### Động từ và cụm động từ thường gặp

| Tiếng Anh | Nghĩa |
|---|---|
| **to enter / to type in** | nhập |
| **to fill in** | điền vào |
| **to drag down** | kéo xuống |
| **to scroll down** | cuộn xuống |
| **to filter out** | lọc bỏ |
| **to sum up** | cộng lại, tóm tắt |
| **to break down** | chia nhỏ, phân tích chi tiết |
| **to look up** | tra cứu |
| **to line up** | căn thẳng hàng |
| **to copy and paste** | sao chép và dán |
| **to double-check** | kiểm tra lại kỹ |
| **to roll back** | quay về phiên bản trước |

## 2. Mẫu câu

**Nhờ giúp hoặc hỏi cách làm**
- How do I freeze the top row? — Làm sao để cố định hàng trên cùng?
- Is there a way to remove duplicates automatically? — Có cách nào xóa dữ liệu trùng tự động không?
- What's the easiest way to combine these two sheets? — Cách dễ nhất để gộp hai sheet này là gì?
- Could you show me how to create a pivot table? — Bạn chỉ tôi cách tạo bảng tổng hợp được không?
- Do you know which function I should use here? — Bạn biết nên dùng hàm nào ở đây không?
- I can't figure out why this formula isn't working. — Tôi không hiểu sao công thức này không chạy.
- Can you take a quick look at my file? — Bạn xem nhanh tệp của tôi được không?
- Thanks, that saved me a lot of time! — Cảm ơn, giúp tôi tiết kiệm rất nhiều thời gian!

**Hướng dẫn từng bước**
- First, select the whole range. — Đầu tiên, hãy chọn toàn bộ vùng dữ liệu.
- Then go to the Data tab and click Sort. — Sau đó vào thẻ Data và bấm Sort.
- Next, choose the column you want to sort by. — Tiếp theo, chọn cột bạn muốn sắp xếp.
- Make sure the "My data has headers" box is ticked. — Hãy chắc chắn ô "My data has headers" đã được chọn.
- Drag the small square down to copy the formula. — Kéo ô vuông nhỏ xuống để sao chép công thức.
- Press Ctrl + Shift + L to turn on the filter. — Nhấn Ctrl + Shift + L để bật bộ lọc.
- Finally, save the file before closing it. — Cuối cùng, hãy lưu tệp trước khi đóng.
- If you get stuck, press F1 for help. — Nếu bị kẹt, nhấn F1 để xem trợ giúp.

**Nói về công thức và hàm**
- Use SUM to add up the numbers in column B. — Dùng SUM để cộng các số ở cột B.
- The formula in cell C2 multiplies the price by the quantity. — Công thức ở ô C2 nhân đơn giá với số lượng.
- Type an equals sign first, or Excel will treat it as text. — Gõ dấu bằng trước, nếu không Excel sẽ coi đó là văn bản.
- Use COUNTIF to count how many orders are still pending. — Dùng COUNTIF để đếm bao nhiêu đơn hàng còn chờ.
- VLOOKUP looks up a value in the first column of a table. — VLOOKUP tra một giá trị ở cột đầu tiên của bảng.
- Lock the cell with the dollar sign so it doesn't change. — Khóa ô bằng dấu đô la để nó không bị đổi.
- If the cell is empty, the formula returns zero. — Nếu ô trống, công thức trả về số 0.
- This formula refers to cells on another sheet. — Công thức này tham chiếu đến các ô ở sheet khác.

**Xử lý lỗi**
- I'm getting a #REF! error in column D. — Tôi gặp lỗi #REF! ở cột D.
- It says #DIV/0! because the divisor is zero. — Báo #DIV/0! vì số chia bằng 0.
- Some numbers are stored as text, so the sum is wrong. — Một số số liệu được lưu dạng văn bản nên tổng bị sai.
- The formula doesn't update when I change the data. — Công thức không cập nhật khi tôi đổi dữ liệu.
- Maybe the calculation is set to manual. — Có thể chế độ tính toán đang để thủ công.
- Someone deleted a column, which broke the formula. — Ai đó đã xóa một cột làm hỏng công thức.
- Excel froze and I lost my unsaved changes. — Excel bị treo và tôi mất các thay đổi chưa lưu.
- Check the AutoRecover folder; the file might be there. — Hãy kiểm tra thư mục AutoRecover, có thể tệp ở đó.

**Làm việc nhóm và chia sẻ tệp**
- I've shared the workbook with you; please check your email. — Tôi đã chia sẻ tệp với bạn, hãy xem email.
- Please don't edit the master sheet. — Vui lòng đừng sửa sheet gốc.
- The file is read-only because someone else has it open. — Tệp ở chế độ chỉ đọc vì có người khác đang mở.
- Let's use the cloud version so that we can edit it together. — Hãy dùng bản trên đám mây để cùng chỉnh sửa.
- Could you add your comments in the margin? — Bạn thêm nhận xét ở lề được không?
- Highlight any changes in yellow, please. — Vui lòng tô vàng các chỗ đã thay đổi.
- I'll save a copy before making big changes. — Tôi sẽ lưu một bản sao trước khi sửa lớn.
- Which version is the latest one? — Bản nào là bản mới nhất?

**Báo cáo và trình bày số liệu**
- The chart shows a steady rise in sales since January. — Biểu đồ cho thấy doanh số tăng đều từ tháng Một.
- I've broken the costs down by department. — Tôi đã chia nhỏ chi phí theo từng phòng ban.
- Sales in March were 15% higher than in February. — Doanh số tháng Ba cao hơn tháng Hai 15%.
- Let me sum up the key figures for you. — Để tôi tóm tắt các số liệu chính cho bạn.
- The pivot table summarizes revenue by region. — Bảng tổng hợp thể hiện doanh thu theo khu vực.
- Could you format the table so it fits on one page? — Bạn định dạng bảng sao cho vừa một trang được không?
- I'll export the report to PDF and send it to the manager. — Tôi sẽ xuất báo cáo ra PDF và gửi cho quản lý.
- The totals don't match; let me double-check them. — Tổng số không khớp, để tôi kiểm tra lại.

**Dành cho dân IT: tự động hóa và dữ liệu**
- I exported the log data to a CSV file and opened it in Excel. — Tôi xuất log ra tệp CSV rồi mở bằng Excel.
- Make sure the file is saved in UTF-8 so that accents display correctly. — Hãy lưu bằng UTF-8 để dấu tiếng Việt hiển thị đúng.
- We can import the spreadsheet into the database. — Ta có thể nhập bảng tính vào cơ sở dữ liệu.
- I wrote a macro to clean up the data automatically. — Tôi viết một macro để dọn dữ liệu tự động.
- This script reads the Excel file and updates the user accounts. — Script này đọc tệp Excel và cập nhật tài khoản người dùng.
- The asset list has every laptop, its owner and warranty date. — Danh sách tài sản có mọi laptop, người dùng và ngày bảo hành.
- Filter out the servers that are already decommissioned. — Hãy lọc bỏ các máy chủ đã ngừng sử dụng.
- Don't store passwords in a spreadsheet; it's not secure. — Đừng lưu mật khẩu trong bảng tính, như vậy không an toàn.

**Phối hợp với đồng nghiệp trong văn phòng**
- Could you send me the latest sales figures by noon? — Bạn gửi số liệu bán hàng mới nhất cho tôi trước trưa được không?
- The deadline for the monthly report is Friday. — Hạn nộp báo cáo tháng là thứ Sáu.
- I need your input for the budget sheet. — Tôi cần ý kiến của bạn cho bảng ngân sách.
- Please fill in your hours in the timesheet every day. — Vui lòng điền giờ làm vào bảng chấm công mỗi ngày.
- Would you mind checking my numbers before I send them? — Bạn kiểm tra giúp số liệu của tôi trước khi tôi gửi được không?
- I'll update the tracker as soon as I get the data. — Tôi sẽ cập nhật bảng theo dõi ngay khi có số liệu.
- Sorry, I entered the wrong date. I'll correct it right away. — Xin lỗi, tôi nhập sai ngày. Tôi sẽ sửa ngay.
- Thank you for catching that mistake. — Cảm ơn bạn đã phát hiện lỗi đó.

## 3. Ngữ pháp

### a. Câu hỏi "làm thế nào": How do I ...? / Is there a way to ...? / What's the best way to ...?

| Mẫu câu | Ví dụ | Nghĩa |
|---|---|---|
| **How do I + V?** | **How do I** merge cells? | Làm sao để gộp ô? |
| **How can I + V?** | **How can I** protect this sheet? | Làm sao để bảo vệ sheet này? |
| **Is there a way to + V?** | **Is there a way to** sort by color? | Có cách nào sắp xếp theo màu không? |
| **What's the best / easiest way to + V?** | **What's the easiest way to** compare two lists? | Cách dễ nhất để so sánh hai danh sách là gì? |
| **Do you know how to + V?** | **Do you know how to** use XLOOKUP? | Bạn biết dùng XLOOKUP không? |
| **I don't know how to + V.** | I **don't know how to** fix this error. | Tôi không biết sửa lỗi này. |

> Sau **how to / a way to** dùng **động từ nguyên mẫu** (không chia): *a way **to remove** duplicates*.

> Câu hỏi trực tiếp có đảo trợ động từ (*How **do I** ...?*), còn câu gián tiếp thì không đảo: *Do you know how **I can** ...?*

### b. Câu điều kiện cho công thức: If / When / Unless / Otherwise

| Từ | Ví dụ | Nghĩa |
|---|---|---|
| **If + hiện tại, hiện tại** (luôn đúng) | **If** a cell is empty, the formula **returns** zero. | Nếu ô trống, công thức trả về 0. |
| **When / Whenever** | **Whenever** you change a number, the total **updates**. | Mỗi khi bạn đổi số, tổng tự cập nhật. |
| **If + hiện tại, mệnh lệnh** | **If** you see an error, **check** the range. | Nếu thấy lỗi, hãy kiểm tra vùng dữ liệu. |
| **Unless** (= if ... not) | The file won't save **unless** you close the other window. | Tệp không lưu được trừ khi bạn đóng cửa sổ kia. |
| **Otherwise** (nếu không thì) | Enter a valid date. **Otherwise**, the formula will fail. | Nhập ngày hợp lệ. Nếu không, công thức sẽ lỗi. |
| **If not / If so** | Is the cell empty? **If so**, fill it in. | Ô trống à? Nếu vậy thì hãy điền vào. |

> Hàm **IF** trong Excel hoạt động đúng như câu điều kiện: *IF(condition, value if true, value if false)*.

> **Otherwise** đứng đầu câu hoặc sau dấu chấm phẩy, theo sau là dấu phẩy: *..., otherwise, ...*

### c. Bị động với động từ khuyết thiếu: must / should / can't + be + V3

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **must be + V3** | All fields **must be filled** in. | Mọi trường phải được điền. |
| **should be + V3** | The totals **should be checked** twice. | Tổng nên được kiểm tra hai lần. |
| **can be + V3** | The data **can be exported** to CSV. | Dữ liệu có thể được xuất ra CSV. |
| **can't / mustn't be + V3** | This cell **can't be edited**. | Ô này không thể chỉnh sửa. |
| **has / have to be + V3** | Duplicates **have to be removed**. | Các giá trị trùng phải được xóa. |
| **needs to be + V3** | This report **needs to be sent** today. | Báo cáo này cần được gửi hôm nay. |

> Dùng bị động khi nói về **quy tắc, quy trình**, không cần nhắc người làm: *Data **must be saved** every hour.*

### d. Giới từ với bảng tính và số liệu: in / on / from ... to / between / by / at

| Giới từ | Ví dụ | Nghĩa |
|---|---|---|
| **in** + cột / ô / bảng | The total is **in** cell B10 / **in** column C. | Tổng nằm ở ô B10 / ở cột C. |
| **on** + sheet / tab | Look **on** the second sheet. | Hãy xem ở sheet thứ hai. |
| **from ... to ...** | Select **from** A1 **to** A20. | Chọn từ A1 đến A20. |
| **between ... and ...** | The values are **between** 10 **and** 50. | Giá trị nằm giữa 10 và 50. |
| **by** + mức tăng/giảm | Sales rose **by** 10%. | Doanh số tăng 10%. |
| **at** + mức/giá trị | Prices stayed **at** $100. | Giá giữ ở mức 100 đô. |
| **to** + giá trị mới | Costs fell **to** 5,000. | Chi phí giảm xuống còn 5.000. |
| **by** + tiêu chí | Sort the data **by** date. | Sắp xếp dữ liệu theo ngày. |
| **per / each** | The cost is $20 **per** user. | Chi phí là 20 đô mỗi người dùng. |

> Phân biệt: *rose **by** 10%* (tăng thêm 10%) và *rose **to** 110* (tăng lên đến 110).

### e. Từ dễ nhầm trong công việc với số liệu

| Cặp từ | Ví dụ | Nghĩa |
|---|---|---|
| **affect** (động từ) / **effect** (danh từ) | A wrong date **affects** the result. / The **effect** is big. | Ngày sai ảnh hưởng đến kết quả. / Tác động lớn. |
| **rise** (không tân ngữ) / **raise** (có tân ngữ) | Sales **rose**. / We **raised** the budget. | Doanh số tăng. / Chúng tôi nâng ngân sách. |
| **sum** / **total** | The **sum** of 2 and 3 is 5. / The **total** is 500. | Tổng của 2 và 3 là 5. / Tổng cộng là 500. |
| **lose** / **loose** | Don't **lose** the file. / The cable is **loose**. | Đừng làm mất tệp. / Dây bị lỏng. |
| **than** / **then** | It's bigger **than** last year. / Sort, **then** filter. | Lớn hơn năm ngoái. / Sắp xếp rồi lọc. |
| **its** / **it's** | The table has **its** own format. / **It's** ready. | Bảng có định dạng riêng. / Nó đã sẵn sàng. |
| **fewer** / **less** | **fewer** errors (đếm được) / **less** data (không đếm được) | ít lỗi hơn / ít dữ liệu hơn |

> Mẹo: **a**ffect = **a**ction (hành động, động từ); **e**ffect = **e**nd result (kết quả, danh từ).

### f. Cụm động từ khi làm việc với bảng tính

| Cụm | Ví dụ | Nghĩa |
|---|---|---|
| **fill in** | Please **fill in** all the blanks. | Vui lòng điền vào mọi chỗ trống. |
| **filter out** | **Filter out** the empty rows. | Lọc bỏ các hàng trống. |
| **sum up** | I'll **sum up** the results. | Tôi sẽ tóm tắt kết quả. |
| **break down** | **Break** the costs **down** by month. | Chia chi phí theo từng tháng. |
| **look up** | **Look up** the price in the table. | Tra giá trong bảng. |
| **line up** | **Line** the columns **up** neatly. | Căn các cột cho thẳng hàng. |
| **scroll down** | **Scroll down** to see more rows. | Cuộn xuống để xem thêm hàng. |
| **roll back** | **Roll back** to the earlier version. | Quay lại phiên bản trước. |

> Khi tân ngữ là đại từ, đặt giữa cụm: *fill **it** in*, *break **them** down* (không nói *fill in it*).

## 4. Hội thoại mẫu

**Nhờ đồng nghiệp chỉ cách dùng hàm:**

> **Lan:** Minh, do you have a minute? I can't figure out why this formula isn't working.
>
> **Minh:** Sure. What error are you getting?
>
> **Lan:** It says #N/A. I'm using VLOOKUP to look up the price of each product.
>
> **Minh:** Let me see. Ah, the product code in your list has a space at the end. Otherwise, it would match.
>
> **Lan:** Oh! Is there a way to remove those spaces automatically?
>
> **Minh:** Yes. Use the TRIM function, then drag the formula down.
>
> **Lan:** It works now. Thanks, that saved me a lot of time!

**Kiểm tra báo cáo trước khi gửi quản lý:**

> **Ms. Carter:** Lan, could you send me the monthly sales report by noon?
>
> **Lan:** Of course. I've broken the revenue down by region. Would you mind checking my numbers first?
>
> **Ms. Carter:** Sure. Hmm, the totals don't match the summary sheet.
>
> **Lan:** Let me double-check. Oh, I see. Someone deleted a column, which broke the formula.
>
> **Ms. Carter:** That happens. Please lock the master sheet so that it can't be edited by mistake.
>
> **Lan:** Good idea. I'll fix it and export the report to PDF.

**Phối hợp IT và bộ phận nhân sự:**

> **HR:** Minh, I have an Excel list of new employees. Could you create their accounts?
>
> **Minh:** Sure. Please save it as a CSV file in UTF-8 so that the names display correctly.
>
> **HR:** Okay. Do you know how I can export it from Excel?
>
> **Minh:** Click File, then Save As, and choose CSV UTF-8. I'll import it into the system with a script.
>
> **HR:** Great. Should I put the temporary passwords in the spreadsheet too?
>
> **Minh:** No, please don't. It's not secure. I'll send them separately.

*Email nhờ đồng nghiệp cập nhật bảng theo dõi:*

> Hi team, I've shared the project tracker with you. Please fill in your hours in the timesheet every day, and highlight any changes in yellow. All fields must be filled in by Friday. If you see any errors, let me know. Otherwise, I'll send the final report to the manager on Monday. Thank you for your help! Best regards, Lan

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. pivot table → **bảng tổng hợp**
2. conditional formatting → **định dạng có điều kiện**
3. to freeze panes → **cố định hàng/cột**
4. absolute reference → **tham chiếu tuyệt đối**
5. to remove duplicates → **xóa dữ liệu trùng**
6. circular reference → **tham chiếu vòng**

**Bài 2.** Hoàn thành câu hỏi "làm thế nào":
1. ___ do I freeze the top row? → **How**
2. Is there a ___ to sort by color? → **way**
3. What's the easiest way ___ compare two lists? → **to**
4. Do you know how ___ use XLOOKUP? → **to**
5. I don't know how ___ fix this error. → **to**

**Bài 3.** Chọn từ đúng (affect / effect / rise / raise / then / than):
1. A wrong date can (affect / effect) ___ the result. → **affect**
2. The (affect / effect) ___ of the change was big. → **effect**
3. Sales (rose / raised) ___ by 10% last month. → **rose**
4. We (rose / raised) ___ the budget for IT. → **raised**
5. Sort the data, (then / than) ___ filter it. → **then**
6. March sales were higher (then / than) ___ February. → **than**

**Bài 4.** Viết lại câu ở thể bị động với động từ khuyết thiếu:
1. You must fill in all fields. → **All fields must be filled in.**
2. We should check the totals twice. → **The totals should be checked twice.**
3. You can export the data to CSV. → **The data can be exported to CSV.**
4. Someone needs to remove the duplicates. → **The duplicates need to be removed.**

**Bài 5.** Điền giới từ (in / on / from / to / by / at / between):
1. The total is ___ cell B10. → **in**
2. Look ___ the second sheet. → **on**
3. Select ___ A1 ___ A20. → **from / to**
4. Sales rose ___ 10% last month. → **by**
5. Prices stayed ___ $100. → **at**
6. The values are ___ 10 and 50. → **between**

**Bài 6.** Sửa lỗi sai trong mỗi câu:
1. Please fill in it. → **Please fill it in.**
2. Whenever you will change a number, the total updates. → **Whenever you change a number, the total updates.**
3. Is there a way remove duplicates? → **Is there a way to remove duplicates?**
4. Don't lose the cable; it's lose. (nghĩa: lỏng) → **Don't lose the cable; it's loose.**
5. Sales fell by 5,000. (nghĩa: giảm xuống còn 5.000) → **Sales fell to 5,000.**

**Bài 7.** Viết tự do: Viết 4–5 câu nhờ đồng nghiệp kiểm tra một bảng báo cáo có tổng bị sai, và hỏi cách sửa lỗi #REF!.
→ **Mẫu:** Hi Minh, could you take a quick look at my report? The totals don't match the summary sheet. I'm also getting a #REF! error in column D. I think someone deleted a column, which broke the formula. Do you know how to fix it? Thanks, that would save me a lot of time!
