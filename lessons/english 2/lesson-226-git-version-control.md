# Bài 226: Git và quản lý phiên bản mã nguồn (Git and Version Control)

## 1. Từ vựng

### Khái niệm cơ bản

| Tiếng Anh | Nghĩa |
|---|---|
| **repository (repo)** | kho mã nguồn |
| **version control** | quản lý phiên bản |
| **remote** | kho từ xa (trên server) |
| **local copy** | bản sao trên máy cá nhân |
| **main branch** | nhánh chính |
| **feature branch** | nhánh tính năng |
| **commit message** | nội dung mô tả lần commit |
| **pull request (PR)** | yêu cầu gộp code để được xem xét |
| **diff** | phần khác biệt giữa hai phiên bản |
| **staged changes** | thay đổi đã chuẩn bị để commit |
| **working directory** | thư mục làm việc hiện tại |
| **tag** | nhãn đánh dấu một phiên bản |
| **fork** | bản sao kho của người khác về tài khoản mình |
| **.gitignore** | tệp liệt kê những thứ Git bỏ qua |

### Xung đột và lịch sử

| Tiếng Anh | Nghĩa |
|---|---|
| **merge conflict** | xung đột khi gộp code |
| **to resolve a conflict** | giải quyết xung đột |
| **commit history** | lịch sử commit |
| **to revert** | hoàn tác bằng một commit mới |
| **to reset** | đưa trạng thái về một mốc cũ |
| **to stash** | cất tạm thay đổi chưa commit |
| **to cherry-pick** | chọn một commit cụ thể để áp dụng sang nhánh khác |
| **to rebase** | viết lại nhánh trên nền một nhánh khác |
| **squash** | gộp nhiều commit thành một |
| **to blame** | xem ai sửa dòng code nào |
| **upstream** | kho/nhánh gốc để đồng bộ |
| **protected branch** | nhánh được bảo vệ (không đẩy trực tiếp) |
| **reviewer** | người xem xét code |
| **to force push** | đẩy ép, ghi đè lịch sử trên remote |

### Cụm động từ thường dùng

| Tiếng Anh | Nghĩa |
|---|---|
| **to pull down** | kéo bản mới nhất về máy |
| **to push up** | đẩy code lên remote |
| **to check out** | chuyển sang (nhánh/commit) |
| **to branch off** | tách nhánh từ nhánh khác |
| **to roll back** | quay về trạng thái trước |
| **to clean up** | dọn dẹp |
| **to back up** | sao lưu |
| **to sync up with** | đồng bộ với |
| **to hold off on** | hoãn lại, chưa làm |
| **to get rid of** | loại bỏ |
| **to mess up** | làm hỏng, làm rối |
| **to figure out** | tìm ra, hiểu ra |

## 2. Mẫu câu

**Làm việc hằng ngày với repo**
- Could you clone the repo to your machine? — Anh/chị clone repo về máy được không?
- Pull the latest changes before you start working. — Hãy kéo thay đổi mới nhất trước khi bắt đầu làm việc.
- Create a new branch for each task. — Hãy tạo một nhánh mới cho mỗi công việc.
- Which branch are you working on? — Anh/chị đang làm trên nhánh nào?
- Let me check out your branch and take a look. — Để tôi chuyển sang nhánh của anh/chị và xem thử.
- I forgot to stage one of the files. — Tôi quên đưa một tệp vào vùng staged.
- Don't commit directly to the main branch. — Đừng commit trực tiếp lên nhánh main.
- Please add that folder to .gitignore. — Vui lòng thêm thư mục đó vào .gitignore.
- Commit early and commit often. — Hãy commit sớm và commit thường xuyên.
- What's the name of the remote repository? — Tên của kho từ xa là gì?

**Viết commit message**
- Write a clear commit message that explains why you made the change. — Hãy viết commit message rõ ràng, giải thích lý do thay đổi.
- Your commit message is too vague. — Commit message của anh/chị quá mơ hồ.
- Please keep the first line under 50 characters. — Vui lòng giữ dòng đầu dưới 50 ký tự.
- Each commit should do one thing only. — Mỗi commit chỉ nên làm một việc.
- Could you reference the ticket number in the message? — Anh/chị ghi số ticket vào nội dung được không?
- This commit fixes the login bug. — Commit này sửa lỗi đăng nhập.
- I'll squash these commits before merging. — Tôi sẽ gộp các commit này trước khi merge.
- There are too many small commits in this PR. — PR này có quá nhiều commit nhỏ.
- Let's follow the team's commit convention. — Hãy tuân theo quy ước commit của nhóm.
- Who changed this line? Let me run git blame. — Ai đã sửa dòng này? Để tôi chạy git blame.

**Pull request và review**
- I've opened a pull request for the new feature. — Tôi đã mở pull request cho tính năng mới.
- Could you review my PR when you have time? — Anh/chị xem giúp PR của tôi khi rảnh được không?
- I left a few comments on your PR. — Tôi đã để lại vài bình luận trên PR của anh/chị.
- Please address the review comments. — Vui lòng xử lý các bình luận review.
- The PR is too big to review. Can you split it? — PR quá lớn để review. Anh/chị tách nhỏ được không?
- It looks good to me. I'll approve it. — Tôi thấy ổn. Tôi sẽ phê duyệt.
- You need at least two approvals to merge. — Cần ít nhất hai lượt phê duyệt mới được gộp.
- Please describe what this PR changes. — Vui lòng mô tả PR này thay đổi gì.
- Don't merge it until the checks pass. — Đừng gộp cho đến khi các bước kiểm tra qua.
- Thanks for the quick review! — Cảm ơn vì đã review nhanh!

**Xung đột khi gộp code**
- I got a merge conflict in the config file. — Tôi gặp xung đột merge ở tệp cấu hình.
- Both of us edited the same line. — Cả hai chúng ta đã sửa cùng một dòng.
- If there's a conflict, don't panic. — Nếu có xung đột, đừng hoảng.
- Could you help me resolve this conflict? — Anh/chị giúp tôi giải quyết xung đột này được không?
- Let me sync up with the main branch first. — Để tôi đồng bộ với nhánh main trước.
- Which version should I keep, mine or theirs? — Tôi nên giữ phiên bản nào, của tôi hay của họ?
- If you rebase, the history will look cleaner. — Nếu anh/chị rebase, lịch sử sẽ gọn hơn.
- I'd better pull again before I push. — Tốt hơn là tôi nên pull lại trước khi push.
- The push was rejected because my branch is behind. — Lệnh push bị từ chối vì nhánh của tôi cũ hơn remote.
- After resolving the conflicts, run the tests again. — Sau khi giải quyết xung đột, hãy chạy lại test.

**Khi mắc lỗi và cần hoàn tác**
- I pushed the wrong file by mistake. — Tôi đẩy nhầm tệp lên do sơ ý.
- Oops, I committed my password. — Ôi, tôi lỡ commit mật khẩu của mình.
- You should never commit passwords or API keys. — Không bao giờ nên commit mật khẩu hay khóa API.
- Can we revert that commit? — Chúng ta hoàn tác commit đó được không?
- If you're not sure, don't force push. — Nếu không chắc, đừng force push.
- I messed up my local branch. — Tôi làm rối nhánh trên máy rồi.
- Let me stash my changes and switch branches. — Để tôi cất tạm thay đổi rồi chuyển nhánh.
- Can you cherry-pick this fix into the release branch? — Anh/chị cherry-pick bản sửa này sang nhánh phát hành được không?
- I'll back up my work before I reset. — Tôi sẽ sao lưu công việc trước khi reset.
- If we roll back, we'll lose the last two commits. — Nếu quay lui, chúng ta sẽ mất hai commit cuối.

**Quy ước và phối hợp nhóm**
- What's our branching strategy? — Chiến lược phân nhánh của chúng ta là gì?
- Name your branch after the ticket, for example feature/login-page. — Hãy đặt tên nhánh theo ticket, ví dụ feature/login-page.
- The main branch is protected, so you must open a PR. — Nhánh main được bảo vệ, nên bạn phải mở PR.
- We tag every release with its version number. — Chúng tôi gắn tag mỗi bản phát hành bằng số phiên bản.
- Please delete your branch after it's merged. — Vui lòng xóa nhánh sau khi đã được gộp.
- Is the documentation in the repo up to date? — Tài liệu trong repo đã được cập nhật chưa?
- New joiners need access to the repository. — Người mới vào cần quyền truy cập repo.
- Let's hold off on merging until the release is out. — Hãy hoãn việc gộp cho đến khi bản phát hành xong.
- Could you add a README so newcomers can get started? — Anh/chị thêm tệp README để người mới bắt đầu được không?
- I'll write a short guide on our Git workflow. — Tôi sẽ viết hướng dẫn ngắn về quy trình Git của nhóm.

## 3. Ngữ pháp

### a. Câu mệnh lệnh (Imperative): hướng dẫn và nhờ vả

| Dạng | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Khẳng định | **V (nguyên mẫu)** | **Pull** the latest changes. | Hãy kéo thay đổi mới nhất. |
| Phủ định | **Don't + V** | **Don't commit** to main. | Đừng commit lên main. |
| Lịch sự | **Please + V** / **Could you + V?** | **Please add** a description. | Vui lòng thêm mô tả. |
| Rủ cùng làm | **Let's + V** | **Let's squash** the commits. | Hãy gộp các commit nhé. |
| Thứ tự các bước | **First, ... Then, ... After that, ... Finally, ...** | **First**, stage the files. **Then**, commit. | Trước tiên, đưa tệp vào staged. Sau đó, commit. |

> Câu mệnh lệnh không có chủ ngữ. Trong công việc, thêm **please** hoặc dùng **Could you ...?** để lịch sự hơn, nhất là với đồng nghiệp cấp trên.

### b. Lời khuyên và quy định: should / shouldn't / must / had better / need to

| Từ | Mức độ | Ví dụ | Nghĩa |
|---|---|---|---|
| **should / shouldn't** | khuyên nên | You **should** write clear messages. | Bạn nên viết message rõ ràng. |
| **had better (not)** | khuyên mạnh, có hậu quả | You'**d better** pull first, or the push will fail. | Bạn nên pull trước, nếu không push sẽ lỗi. |
| **must / mustn't** | bắt buộc, nghiêm cấm | You **mustn't** commit passwords. | Tuyệt đối không được commit mật khẩu. |
| **have to / need to** | cần phải (quy định, nhu cầu) | You **have to** open a PR. | Bạn phải mở PR. |
| **don't have to** | không cần thiết | You **don't have to** squash. | Bạn không cần gộp commit. |
| **ought to** | nên (tương tự should) | We **ought to** add tests. | Chúng ta nên thêm test. |

> Sau modal là **động từ nguyên mẫu không "to"**: should **write**, must **not push**. Riêng **have to / need to / ought to** có **to**.
> **mustn't** = cấm; **don't have to** = không bắt buộc (hai nghĩa khác nhau).

### c. Câu điều kiện loại 0 và loại 1 (If ...)

| Loại | Cấu trúc | Ví dụ | Nghĩa |
|---|---|---|---|
| Loại 0 (sự thật luôn đúng) | **If + hiện tại đơn, hiện tại đơn** | **If** two people edit the same line, a conflict **happens**. | Nếu hai người sửa cùng một dòng, sẽ có xung đột. |
| Loại 1 (có thể xảy ra) | **If + hiện tại đơn, will + V** | **If** you force push, we **will lose** the history. | Nếu bạn force push, chúng ta sẽ mất lịch sử. |
| Loại 1 với lệnh | **If + hiện tại đơn, V** | **If** the tests fail, **fix** them first. | Nếu test lỗi, hãy sửa trước. |
| Loại 1 với modal | **If + hiện tại đơn, should/can + V** | **If** you're unsure, you **should ask** me. | Nếu không chắc, bạn nên hỏi tôi. |
| Phủ định | **Unless + khẳng định** (= if ... not) | **Unless** it's approved, don't merge. | Trừ khi được duyệt, đừng gộp. |

> Mệnh đề **If** dùng hiện tại đơn, **không** dùng will: ✗ If you will push → ✓ If you **push**.
> Khi mệnh đề **If** đứng đầu câu, có **dấu phẩy** sau nó; đứng cuối thì không cần: *We'll lose the history **if** you force push.*

### d. Cụm động từ (phrasal verbs) trong Git

| Cụm động từ | Có tân ngữ | Ví dụ | Nghĩa |
|---|---|---|---|
| **check out** | tách được: check **it** out | **Check out** the new branch. | Chuyển sang nhánh mới. |
| **back up** | tách được: back **it** up | **Back up** your work first. | Sao lưu công việc trước. |
| **clean up** | tách được: clean **it** up | Please **clean up** the commit history. | Hãy dọn lịch sử commit. |
| **mess up** | tách được: mess **it** up | I **messed up** my branch. | Tôi làm rối nhánh rồi. |
| **figure out** | tách được: figure **it** out | I can't **figure out** this error. | Tôi không hiểu ra lỗi này. |
| **sync up with** | không tách | **Sync up with** the main branch. | Đồng bộ với nhánh main. |
| **get rid of** | không tách | **Get rid of** unused files. | Loại bỏ các tệp không dùng. |

> Với cụm động từ tách được, nếu tân ngữ là **đại từ** (it, them), đại từ phải đứng **giữa**: ✓ Back **it** up. ✗ Back up it.

## 4. Hội thoại mẫu

> **Nam (Junior Dev):** Hi Hana, do you have a minute? I got a merge conflict and I can't figure it out.
>
> **Hana (Senior Dev):** Sure. Which branch are you working on?
>
> **Nam:** feature/login-page. I tried to pull the latest changes from main, and now the config file shows a conflict.
>
> **Hana:** Don't panic. If two people edit the same line, Git can't decide which version to keep. Open the file and look for the conflict markers.
>
> **Nam:** I see them. Which version should I keep, mine or theirs?
>
> **Hana:** You should keep the changes from both sides if they don't clash. Then stage the file and commit. Before that, you'd better back up your work.
>
> **Nam:** OK, done. Should I push it now?
>
> **Hana:** Run the tests first. If they pass, push your branch and open a pull request.
>
> **Nam:** Do I have to squash my commits?
>
> **Hana:** You don't have to, but please clean up the history. And write a clear commit message that mentions the ticket number.
>
> **Nam:** Got it. Could you review my PR this afternoon?
>
> **Hana:** Of course. Remember, you mustn't merge until you have two approvals.

## 5. Bài tập (kèm đáp án)

**Bài 1.** Nối từ tiếng Anh với nghĩa tiếng Việt:
1. merge conflict → **xung đột khi gộp code**
2. to stash → **cất tạm thay đổi chưa commit**
3. pull request → **yêu cầu gộp code để được xem xét**
4. to revert → **hoàn tác bằng một commit mới**
5. commit history → **lịch sử commit**

**Bài 2.** Chọn đáp án đúng:
1. You (must / mustn't) commit passwords to the repo. → **mustn't**
2. You (don't have to / mustn't) squash your commits, but it's nice. → **don't have to**
3. You (had better / had better not) pull first, or your push will be rejected. → **had better**
4. We (ought / ought to) add some tests. → **ought to**

**Bài 3.** Chia động từ trong ngoặc (câu điều kiện):
1. If the tests (fail), fix them first. → **fail**
2. If you (force push), we (lose) the history. → **force push / will lose**
3. If two people (edit) the same line, a conflict (happen). → **edit / happens**
4. We (not merge) unless the PR (be) approved. → **will not merge / is**

**Bài 4.** Đặt đại từ vào đúng vị trí:
1. Please back up the files. (them) → **Please back them up.**
2. I messed up my branch. (it) → **I messed it up.**
3. Can you clean up the history? (it) → **Can you clean it up?**
4. Check out the new branch. (it) → **Check it out.**

**Bài 5.** Sắp xếp các bước thành câu mệnh lệnh hoàn chỉnh (dùng First, Then, After that, Finally):
1. stage the files / commit with a clear message / push the branch / open a pull request
→ **First, stage the files. Then, commit with a clear message. After that, push the branch. Finally, open a pull request.**

**Bài 6.** Sửa lỗi sai trong câu:
1. If you will push now, the build will fail. → **If you push now, the build will fail.**
2. Back up it before you reset. → **Back it up before you reset.**
3. You should to write clear commit messages. → **You should write clear commit messages.**
4. Don't to commit directly to main. → **Don't commit directly to main.**

**Bài 7.** Viết 4–5 câu hướng dẫn một bạn mới trong nhóm cách làm việc với Git khi sửa lỗi: tạo nhánh, commit, mở PR, và xử lý xung đột (dùng ít nhất một câu mệnh lệnh, một câu điều kiện *If* và một câu có *should / must / had better*).

→ **Mẫu:** First, create a new branch for each bug. Commit often, and write a clear message. If you get a merge conflict, don't panic; ask me for help. You should run the tests before you push. Finally, open a pull request, and you must wait for two approvals before merging.

---

Bạn muốn học chủ đề nào cho bài tiếp theo? (ví dụ: giám sát hệ thống và cảnh báo, gọi điện thoại công việc bằng tiếng Anh, viết biên bản họp, thiết kế API và tích hợp hệ thống, hỗ trợ khách hàng qua chat/ticket, quản lý ngân sách dự án, thuyết trình demo sản phẩm, quản lý thay đổi và phê duyệt...)
