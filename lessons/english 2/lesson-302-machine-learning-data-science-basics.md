# Bài 302: Khoa học dữ liệu và học máy cơ bản (Data Science & Machine Learning Basics)

> Ở **Bài 301** bạn đã học cách xử lý sự cố bằng hotfix và rollback. Bài này giúp bạn **nói về dữ liệu và mô hình học máy (machine learning)**, **mô tả cách huấn luyện và đánh giá mô hình**, **báo cáo độ chính xác cho đồng nghiệp và quản lý**, **trao đổi với data scientist trong dự án** và **giải thích kết quả cho người không chuyên** bằng tiếng Anh.

## 1. Từ vựng

### Dữ liệu

| Tiếng Anh | Nghĩa |
|---|---|
| **dataset** | bộ dữ liệu |
| **raw data** | dữ liệu thô |
| **sample** | mẫu dữ liệu |
| **feature** | đặc trưng (cột dữ liệu đầu vào dùng để dự đoán) |
| **label** | nhãn (đáp án đúng của một mẫu) |
| **missing value** | giá trị bị thiếu |
| **outlier** | giá trị bất thường, nằm xa phần còn lại |
| **noise** | nhiễu (dữ liệu sai hoặc không liên quan) |
| **bias** | thiên lệch |
| **structured / unstructured data** | dữ liệu có cấu trúc / phi cấu trúc |
| **data cleaning** | làm sạch dữ liệu |
| **annotation / labeling** | gán nhãn dữ liệu |

### Mô hình và huấn luyện

| Tiếng Anh | Nghĩa |
|---|---|
| **machine learning (ML)** | học máy |
| **algorithm** | thuật toán |
| **model** | mô hình |
| **training set** | tập dữ liệu huấn luyện |
| **test set** | tập dữ liệu kiểm thử |
| **validation** | kiểm định trong lúc huấn luyện |
| **train** | huấn luyện |
| **predict / prediction** | dự đoán / kết quả dự đoán |
| **parameter** | tham số |
| **neural network** | mạng nơ-ron |
| **deep learning** | học sâu |
| **overfitting** | mô hình học thuộc, chạy tốt với dữ liệu cũ nhưng kém với dữ liệu mới |
| **underfitting** | mô hình quá đơn giản, chưa học đủ |

### Đánh giá kết quả

| Tiếng Anh | Nghĩa |
|---|---|
| **accuracy** | độ chính xác |
| **precision** | độ chính xác của các kết quả được báo là dương tính |
| **recall** | khả năng tìm đủ các trường hợp đúng |
| **metric** | chỉ số đánh giá |
| **baseline** | mốc so sánh ban đầu |
| **benchmark** | bài đo chuẩn để so sánh |
| **false positive** | báo nhầm (không có mà báo là có) |
| **false negative** | bỏ sót (có mà báo là không có) |
| **threshold** | ngưỡng |
| **improvement** | sự cải thiện |

### Ứng dụng và công việc

| Tiếng Anh | Nghĩa |
|---|---|
| **data scientist** | nhà khoa học dữ liệu |
| **data analyst** | chuyên viên phân tích dữ liệu |
| **ML engineer** | kỹ sư học máy |
| **recommendation system** | hệ thống gợi ý |
| **fraud detection** | phát hiện gian lận |
| **forecasting** | dự báo |
| **pipeline** | quy trình xử lý dữ liệu tự động từng bước |
| **notebook** | tài liệu chạy code và ghi chú (như Jupyter) |
| **retrain** | huấn luyện lại |
| **data drift** | dữ liệu thực tế thay đổi so với lúc huấn luyện |
| **in production** | đang chạy thật cho người dùng |
| **explainable** | có thể giải thích được |

### Cách diễn đạt thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **garbage in, garbage out** | dữ liệu rác thì kết quả rác |
| **a rule of thumb** | quy tắc kinh nghiệm |
| **a ballpark figure** | con số ước chừng |
| **a black box** | hộp đen, không biết bên trong chạy thế nào |
| **a sanity check** | bước kiểm tra nhanh xem kết quả có hợp lý không |
| **the tip of the iceberg** | mới chỉ là phần nổi của tảng băng |
| **back to the drawing board** | làm lại từ đầu |
| **move the needle** | tạo ra khác biệt đáng kể |

## 2. Mẫu câu

**Nói về dữ liệu**
- Where does this dataset come from? — Bộ dữ liệu này đến từ đâu?
- We have about two million rows of customer data. — Chúng tôi có khoảng hai triệu dòng dữ liệu khách hàng.
- Around 5% of the values are missing. — Khoảng 5% giá trị bị thiếu.
- There are a few outliers in the order amount column. — Có vài giá trị bất thường ở cột số tiền đơn hàng.
- Who is responsible for labeling the data? — Ai chịu trách nhiệm gán nhãn dữ liệu?
- The raw data needs to be cleaned before we use it. — Dữ liệu thô cần được làm sạch trước khi dùng.
- Is the data balanced, or do we have far more of one class? — Dữ liệu có cân bằng không, hay một nhóm nhiều hơn hẳn?
- Garbage in, garbage out, so let's check the quality first. — Dữ liệu rác thì kết quả rác, nên hãy kiểm tra chất lượng trước.

**Huấn luyện mô hình**
- We trained the model on 80% of the data. — Chúng tôi huấn luyện mô hình trên 80% dữ liệu.
- The remaining 20% is used as the test set. — 20% còn lại được dùng làm tập kiểm thử.
- Training takes about three hours on one GPU. — Việc huấn luyện mất khoảng ba giờ trên một GPU.
- I'm tuning the parameters to improve the results. — Tôi đang tinh chỉnh tham số để cải thiện kết quả.
- Which algorithm are you using for this problem? — Bạn đang dùng thuật toán nào cho bài toán này?
- Let's start with a simple baseline model. — Hãy bắt đầu với một mô hình đơn giản làm mốc.
- The model keeps failing on new data. — Mô hình cứ thất bại với dữ liệu mới.
- I think we are overfitting the training set. — Tôi nghĩ chúng ta đang bị overfitting trên tập huấn luyện.

**Đánh giá kết quả**
- The model reaches 92% accuracy on the test set. — Mô hình đạt độ chính xác 92% trên tập kiểm thử.
- That is a 7% improvement over the baseline. — Đó là mức cải thiện 7% so với mốc ban đầu.
- Accuracy alone can be misleading. — Chỉ nhìn độ chính xác thì có thể gây hiểu nhầm.
- We care more about recall than precision here. — Ở đây chúng tôi quan tâm đến recall hơn precision.
- Too many false positives will annoy the customers. — Quá nhiều báo nhầm sẽ làm khách hàng khó chịu.
- A false negative means we miss a real fraud case. — Bỏ sót nghĩa là chúng ta không phát hiện một vụ gian lận thật.
- Could you run a sanity check on these numbers? — Bạn kiểm tra nhanh xem những con số này có hợp lý không được chứ?
- The result looks too good to be true. — Kết quả này có vẻ tốt đến mức khó tin.

**Báo cáo với quản lý**
- Using the new model, we reduced the errors by 30%. — Nhờ dùng mô hình mới, chúng tôi giảm 30% lỗi.
- Having tested three versions, we chose the fastest one. — Sau khi thử ba phiên bản, chúng tôi chọn bản nhanh nhất.
- The model is ready for a pilot, but it is not ready for production. — Mô hình đã sẵn sàng chạy thử nghiệm nhưng chưa sẵn sàng cho production.
- Our ballpark figure is two weeks to finish the first version. — Ước chừng của chúng tôi là hai tuần để xong bản đầu tiên.
- The forecast will help us plan the stock more carefully. — Dự báo sẽ giúp chúng ta lên kế hoạch tồn kho cẩn thận hơn.
- This will save the team about ten hours a week. — Việc này sẽ giúp cả nhóm tiết kiệm khoảng mười giờ mỗi tuần.
- Never have we seen such a big jump in accuracy. — Chúng tôi chưa bao giờ thấy độ chính xác tăng nhiều như vậy.
- I'll send you a short summary by the end of the day. — Tôi sẽ gửi bạn bản tóm tắt ngắn trước cuối ngày.

**Giải thích cho người không chuyên**
- In simple terms, the model learns patterns from past data. — Nói đơn giản, mô hình học các quy luật từ dữ liệu quá khứ.
- It works a bit like a new employee who learns from examples. — Nó hoạt động hơi giống một nhân viên mới học từ các ví dụ.
- The model doesn't understand anything; it only finds patterns. — Mô hình không hiểu gì cả; nó chỉ tìm ra quy luật.
- It makes a prediction, not a guarantee. — Nó đưa ra dự đoán chứ không phải bảo đảm.
- Even though the model is accurate, it can still make mistakes. — Dù mô hình chính xác, nó vẫn có thể mắc lỗi.
- Whatever the model suggests, a person makes the final decision. — Dù mô hình gợi ý gì, con người vẫn là người quyết định cuối cùng.
- Think of it as a very fast assistant, not a replacement. — Hãy xem nó như một trợ lý rất nhanh chứ không phải người thay thế.
- Do you want me to explain it with an example? — Bạn có muốn tôi giải thích bằng một ví dụ không?

**Triển khai và theo dõi mô hình**
- The model has been deployed to production. — Mô hình đã được triển khai lên production.
- We monitor the accuracy every week. — Chúng tôi theo dõi độ chính xác mỗi tuần.
- Hardly had we launched it when the accuracy started to drop. — Chúng tôi vừa ra mắt thì độ chính xác bắt đầu giảm.
- The customer behavior has changed, so we have data drift. — Hành vi khách hàng đã thay đổi nên chúng ta có data drift.
- It's time we retrained the model with fresh data. — Đã đến lúc chúng ta huấn luyện lại mô hình với dữ liệu mới.
- Whenever the accuracy falls below 85%, we get an alert. — Mỗi khi độ chính xác xuống dưới 85%, chúng tôi nhận được cảnh báo.
- Can the model be rolled back if something goes wrong? — Nếu có gì sai, có thể quay lui mô hình không?
- Only when we added new features did the results improve. — Chỉ khi thêm đặc trưng mới thì kết quả mới được cải thiện.

**Bàn về đạo đức và quyền riêng tư**
- Does the dataset contain any personal information? — Bộ dữ liệu có chứa thông tin cá nhân nào không?
- We must remove names and phone numbers before training. — Chúng ta phải xóa tên và số điện thoại trước khi huấn luyện.
- Under no circumstances should we use customer data without permission. — Trong mọi trường hợp, không được dùng dữ liệu khách hàng khi chưa có phép.
- The model may be unfair if the training data is biased. — Mô hình có thể không công bằng nếu dữ liệu huấn luyện bị thiên lệch.
- We need to be able to explain why the model made this decision. — Chúng ta cần giải thích được vì sao mô hình đưa ra quyết định này.
- I wish the model were easier to explain. — Giá mà mô hình dễ giải thích hơn.
- Please keep the dataset in a secure folder with limited access. — Vui lòng lưu bộ dữ liệu trong thư mục an toàn có giới hạn quyền truy cập.
- Let's check with the legal team before we share the results. — Hãy hỏi bên pháp chế trước khi chia sẻ kết quả.

## 3. Ngữ pháp

### a. Mệnh đề rút gọn với phân từ: Using ... / Trained on ... / Having + V3

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **V-ing (chủ động, cùng lúc)** | **Using** this dataset, we trained the model. | Dùng bộ dữ liệu này, chúng tôi huấn luyện mô hình. |
| **V3 (bị động)** | **Trained** on 10,000 images, the model reached 95%. | Được huấn luyện trên 10.000 ảnh, mô hình đạt 95%. |
| **Having + V3 (xảy ra trước)** | **Having cleaned** the data, we split it into two sets. | Sau khi làm sạch dữ liệu, chúng tôi chia thành hai tập. |
| **Not + V-ing** | **Not knowing** the cause, we checked the logs. | Vì chưa biết nguyên nhân, chúng tôi kiểm tra log. |
| **Liên từ + V-ing** | **When working** with big data, always back it up. | Khi làm việc với dữ liệu lớn, luôn sao lưu. |

> Chủ ngữ của mệnh đề rút gọn **phải trùng** với chủ ngữ của mệnh đề chính: ✗ *Using this tool, the accuracy improved.* → ✓ *Using this tool, **we** improved the accuracy.*
>
> Dùng **V-ing** khi mệnh đề có nghĩa chủ động, **V3** khi có nghĩa bị động (*Trained on ... = Because it was trained on ...*).
>
> Cấu trúc này hay gặp trong **báo cáo và email**, giúp câu gọn hơn.

### b. Đảo ngữ sau trạng từ phủ định: Never have we ... / Hardly had we ... when ...

| Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|
| **Never + have/has + S + V3** | **Never have we seen** such a big jump. | Chúng tôi chưa bao giờ thấy mức tăng lớn như vậy. |
| **Rarely / Seldom + trợ động từ + S + V** | **Rarely does** the model make this error. | Hiếm khi mô hình mắc lỗi này. |
| **Hardly + had + S + V3 + when** | **Hardly had** we launched it **when** it crashed. | Chúng tôi vừa ra mắt thì nó sập. |
| **No sooner + had + S + V3 + than** | **No sooner had** we retrained it **than** the accuracy rose. | Vừa huấn luyện lại xong thì độ chính xác tăng. |
| **Only when + mệnh đề + trợ động từ + S + V** | **Only when** we cleaned the data **did** it work. | Chỉ khi làm sạch dữ liệu thì nó mới chạy. |
| **Under no circumstances + should + S + V** | **Under no circumstances should** we share the data. | Trong mọi trường hợp không được chia sẻ dữ liệu. |

> Sau trạng từ phủ định, **trợ động từ đứng trước chủ ngữ** như câu hỏi: ✗ *Never we have seen* → ✓ *Never **have we** seen*.
>
> **Hardly ... when** và **No sooner ... than** đều dùng **past perfect** ở vế đầu và **quá khứ đơn** ở vế sau: ✗ *No sooner had we finished when* → ✓ *No sooner had we finished **than***.
>
> Đảo ngữ mang tính **trang trọng, nhấn mạnh**; thường gặp trong báo cáo, bài thuyết trình.

### c. Từ có đuôi -ever và no matter: whatever, whenever, however ...

| Từ | Nghĩa | Ví dụ | Nghĩa |
|---|---|---|---|
| **whatever / no matter what** | bất kể cái gì | **Whatever** data you have, clean it first. | Bất kể bạn có dữ liệu gì, hãy làm sạch trước. |
| **whenever / no matter when** | bất cứ khi nào | **Whenever** the model fails, we log it. | Bất cứ khi nào mô hình thất bại, chúng tôi ghi lại. |
| **wherever / no matter where** | ở bất cứ đâu | **Wherever** the data comes from, check its quality. | Dữ liệu từ đâu đến, cũng phải kiểm tra chất lượng. |
| **whoever** | bất cứ ai | **Whoever** builds the model must document it. | Ai xây mô hình cũng phải viết tài liệu. |
| **however + tính từ / trạng từ** | dù ... đến đâu | **However large** the dataset is, quality matters more. | Bộ dữ liệu lớn đến đâu, chất lượng vẫn quan trọng hơn. |
| **no matter how + tính từ** | dù ... thế nào | **No matter how** much we train, it won't be perfect. | Dù huấn luyện nhiều đến đâu cũng không hoàn hảo. |

> **however** ở đây đi với **tính từ/trạng từ** và đứng ngay trước nó: ✗ *However the dataset is large* → ✓ *However **large** the dataset is*.
>
> Sau các từ này, mệnh đề nói về **tương lai** vẫn dùng **hiện tại đơn**: ✗ *Whenever the model will fail* → ✓ *Whenever the model **fails***.

### d. Ước muốn và đã đến lúc: I wish ... would / If only / It's time + quá khứ đơn

| Cấu trúc | Khi dùng | Ví dụ | Nghĩa |
|---|---|---|---|
| **I wish + S + would + V** | phàn nàn thói quen, mong người khác thay đổi | I wish you **would label** the data carefully. | Tôi ước bạn gán nhãn dữ liệu cẩn thận hơn. |
| **I wish + S + quá khứ đơn** | tiếc về hiện tại | I wish we **had** more data. | Giá mà chúng ta có nhiều dữ liệu hơn. |
| **If only + S + quá khứ đơn** | ước mạnh hơn wish | **If only** the model **were** easier to explain. | Giá như mô hình dễ giải thích hơn. |
| **If only + had + V3** | tiếc về quá khứ | **If only** we **had checked** the data earlier. | Giá như chúng ta kiểm tra dữ liệu sớm hơn. |
| **It's time + S + quá khứ đơn** | đã đến lúc phải làm gì | **It's time** we **retrained** the model. | Đã đến lúc chúng ta huấn luyện lại mô hình. |
| **It's high time + S + quá khứ đơn** | đã quá lúc rồi | **It's high time** we **fixed** the pipeline. | Đã quá lúc phải sửa pipeline rồi. |

> **would** dùng cho **hành động của người/vật khác**, không dùng cho chính mình: ✗ *I wish I would have more time.* → ✓ *I wish I **had** more time.*
>
> Sau **It's time**, động từ chia **quá khứ đơn** nhưng nghĩa là **hiện tại**: *It's time we **left**.* Nếu cùng chủ ngữ, có thể dùng **It's time to + V**: *It's time **to retrain** the model.*
>
> Sau **wish / if only**, với **to be** thường dùng **were** cho mọi ngôi: *I wish it **were** faster.*

### e. Nhượng bộ và đối lập: even though / even if / whereas / while

| Từ | Cách dùng | Ví dụ | Nghĩa |
|---|---|---|---|
| **even though** | dù điều đó **có thật** | **Even though** the model is accurate, it makes mistakes. | Dù mô hình chính xác, nó vẫn mắc lỗi. |
| **even if** | dù điều đó **chỉ là giả định** | **Even if** we double the data, the result may not improve. | Dù có tăng gấp đôi dữ liệu, kết quả có thể không cải thiện. |
| **whereas** | đối lập hai vế | Model A is fast, **whereas** model B is accurate. | Mô hình A nhanh, còn mô hình B chính xác. |
| **while** | đối lập hoặc nhượng bộ | **While** it is cheap, it is not very reliable. | Tuy rẻ, nó không đáng tin lắm. |
| **in spite of + danh từ / V-ing** | bất chấp | **In spite of** the noise, the results are stable. | Bất chấp nhiễu, kết quả vẫn ổn định. |
| **but / however** | đối lập đơn giản | The data is large. **However**, it is very dirty. | Dữ liệu lớn. Tuy nhiên, nó rất bẩn. |

> Không dùng **but** cùng **even though** trong một câu: ✗ *Even though it is accurate, but it is slow.* → ✓ *Even though it is accurate, it is slow.*
>
> **even though** đi với sự thật đã biết; **even if** đi với tình huống **giả sử**.
>
> **whereas** thường dùng khi **so sánh hai đối tượng** trong báo cáo kỹ thuật.

## 4. Hội thoại mẫu

**Hỏi về dữ liệu:**

> **Lan:** Where does this dataset come from?
>
> **Tom:** It comes from our customer database. About 5% of the values are missing.
>
> **Lan:** Then the raw data needs to be cleaned before we train anything.
>
> **Tom:** Agreed. Garbage in, garbage out.

**Bàn về độ chính xác của mô hình:**

> **Manager:** How is the new model doing?
>
> **Minh:** It reaches 92% accuracy on the test set. That is a 7% improvement over the baseline.
>
> **Manager:** That sounds great. Is it ready for production?
>
> **Minh:** Not yet. Having tested it on old data only, we want to run a pilot first.
>
> **Manager:** Good idea. Please send me a short summary by the end of the day.

**Nghi ngờ overfitting:**

> **Hà:** The result looks too good to be true. Could you run a sanity check?
>
> **Nam:** Sure. Hmm, the accuracy drops to 70% on new data.
>
> **Hà:** I think we are overfitting the training set.
>
> **Nam:** If only we had more data. Let's try a simpler model first.

**Giải thích cho người không chuyên:**

> **Sales:** Can you explain how the model works in simple terms?
>
> **Minh:** Sure. It learns patterns from past data, a bit like a new employee who learns from examples.
>
> **Sales:** So it is always right?
>
> **Minh:** No. Even though it is accurate, it can still make mistakes. Whatever it suggests, a person makes the final decision.

**Mô hình xuống cấp sau khi ra mắt:**

> **Nam:** Hardly had we launched the model when the accuracy started to drop.
>
> **Hà:** Customer behavior has changed, so we have data drift.
>
> **Nam:** It's time we retrained it with fresh data.
>
> **Hà:** Yes. Whenever the accuracy falls below 85%, we should get an alert.

**Bàn về quyền riêng tư:**

> **Legal:** Does the dataset contain any personal information?
>
> **Lan:** Yes, names and phone numbers. We must remove them before training.
>
> **Legal:** Under no circumstances should you share the raw data outside the team.
>
> **Lan:** Understood. I'll keep it in a secure folder with limited access.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. outlier → **giá trị bất thường, nằm xa phần còn lại**
2. overfitting → **mô hình học thuộc, kém với dữ liệu mới**
3. false negative → **bỏ sót (có mà báo là không có)**
4. baseline → **mốc so sánh ban đầu**
5. data drift → **dữ liệu thực tế thay đổi so với lúc huấn luyện**
6. a sanity check → **bước kiểm tra nhanh xem kết quả có hợp lý không**

**Bài 2.** Viết lại câu với mệnh đề phân từ (V-ing / V3 / Having + V3):
1. We used this dataset, and we trained the model. → **Using this dataset, we trained the model.**
2. The model was trained on 10,000 images, and it reached 95%. → **Trained on 10,000 images, the model reached 95%.**
3. After we had cleaned the data, we split it into two sets. → **Having cleaned the data, we split it into two sets.**
4. Because we didn't know the cause, we checked the logs. → **Not knowing the cause, we checked the logs.**
5. When we work with big data, we always back it up. → **When working with big data, we always back it up.**

**Bài 3.** Viết lại câu bằng đảo ngữ:
1. We have never seen such a big jump. → **Never have we seen such a big jump.**
2. We had just launched it when it crashed. (Hardly) → **Hardly had we launched it when it crashed.**
3. We had just retrained it and the accuracy rose. (No sooner) → **No sooner had we retrained it than the accuracy rose.**
4. The model only worked after we cleaned the data. → **Only when we cleaned the data did the model work.**
5. We should not share the data in any circumstances. → **Under no circumstances should we share the data.**

**Bài 4.** Chọn từ đúng (whatever / whenever / however / even though / even if / whereas):
1. (Whatever / However) data you have, clean it first. → **Whatever**
2. (Whenever / Wherever) the model fails, we log the error. → **Whenever**
3. (However / Whatever) large the dataset is, quality matters more. → **However**
4. (Even though / Even if) the model is accurate, it still makes mistakes. → **Even though**
5. (Even if / Even though) we double the data, the result may not improve. → **Even if**
6. Model A is fast, (whereas / although) model B is accurate. → **whereas**

**Bài 5.** Chia dạng đúng của động từ trong ngoặc:
1. I wish you ___ (label) the data more carefully. → **would label**
2. I wish we ___ (have) more data. → **had**
3. If only we ___ (check) the data earlier. → **had checked**
4. It's time we ___ (retrain) the model. → **retrained**
5. If only the model ___ (be) easier to explain. → **were**

**Bài 6.** Sửa lỗi sai trong mỗi câu:
1. Using this tool, the accuracy improved. → **Using this tool, we improved the accuracy.**
2. Never we have seen such a result. → **Never have we seen such a result.**
3. However the dataset is large, quality matters more. → **However large the dataset is, quality matters more.**
4. Even though it is accurate, but it is slow. → **Even though it is accurate, it is slow.**
5. I wish I would have more time to test. → **I wish I had more time to test.**

**Bài 7.** Chọn câu phù hợp nhất cho từng tình huống:
1. Bạn muốn hỏi nguồn gốc của bộ dữ liệu → **Where does this dataset come from?**
2. Bạn muốn nói mô hình đạt độ chính xác cao hơn mốc ban đầu → **The model reaches 92% accuracy on the test set. That is a 7% improvement over the baseline.**
3. Bạn muốn đề nghị huấn luyện lại mô hình → **It's time we retrained the model with fresh data.**
4. Bạn muốn giải thích mô hình cho người không chuyên → **In simple terms, the model learns patterns from past data.**

**Bài 8.** Viết tự do: Em viết 4-5 câu báo cáo ngắn cho quản lý về một mô hình dự báo: dữ liệu đã dùng, kết quả đạt được, hạn chế và việc cần làm tiếp. Dùng ít nhất một câu **mệnh đề phân từ**, một câu **đảo ngữ** và một câu với **even though / whereas** hoặc **It's time ...**.
→ **Mẫu:** Using last year's sales data, we trained a model to forecast monthly orders. It reaches 90% accuracy on the test set, which is 8% better than the baseline. Even though the result is good, the model still makes mistakes during holidays. Never have we had such a reliable forecast, but it's time we added more features. We will send you the next update next Friday.
