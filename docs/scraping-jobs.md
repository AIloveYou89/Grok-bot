# Scraping jobs — quét tin tuyển dụng

## Ai làm gì
- **Săn Job** (Grok Bot): digest 08:00, job mới 24h ở Hà Nội (Sales, E-commerce, AI/automation), lương từ 20 triệu, bỏ entry-level / yêu cầu tiếng Trung / giới hạn tuổi dưới 37; soát công ty (mã số thuế, review); chống trùng bằng `/home/box/san-job/da-gui.md`. Không đăng nhập tài khoản của anh, không ứng tuyển.
- **JarvisW trên yna** (từ 11/12/2026): digest 07:00 quét TopCV, VietnamWorks, CareerViet, Vieclam24h, Glints, 123job, Joboko.
- **Tiểu Yêu trên box**: bù các site JarvisW không với tới — **LinkedIn, JobsGO, CareerLink, ITviec, TopDev** — bằng các script nhỏ trong `/home/box/san-job/`.

## Script trên box — [scripts/jobs/](../scripts/jobs/)
Tất cả là script Python ngắn, gọi `curl` bằng `subprocess`, không dùng cookie hay đăng nhập. Các thư mục theo ngày (`d1205`, `d1206`, …) là bản sao gần giống nhau; repo giữ bản mới nhất (`daily-sweep/`, 12/12) và bản chạy 13/12.

### Luồng một lượt quét
```mermaid
flowchart TD
  A[Danh sách keyword] --> B1[LinkedIn guest API<br/>li.py]
  A --> B2[VietnamWorks search API<br/>vnw.py]
  A --> B3[CareerViet + 123job<br/>cv.py]
  B1 --> C1[li.json: id, title, company, location, date]
  B2 --> C2[vnw.json: jobId, salary, approvedOn, expiredOn]
  B3 --> C3[lists.json]
  C1 --> D[Lọc trùng với da-gui.md<br/>parse.py / cvp.py]
  C2 --> D
  C3 --> D
  D --> E[Mở chi tiết<br/>lid.py, vnwd.py, ld.py, bd.py, txt.py, jp.py, kw.py]
  E --> F[Đọc lương, kinh nghiệm, tuổi, ngoại ngữ, địa điểm, hạn nộp]
  F --> G[So với hồ sơ anh Minh → digest]
  G --> H[Ghi link đã gửi vào da-gui.md]
```

### Chi tiết theo site

**LinkedIn (guest, logged out)**
- Danh sách: `GET https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=<kw>&location=Hanoi&f_TPR=<r86400|r345600>&start=<0|25|50>`
  - `f_TPR=r86400` = 24 giờ, `r345600` = 4 ngày, `r604800` = 7 ngày, `r2592000` = 30 ngày.
  - `li_remote.py` dùng `location=Vietnam&f_WT=2` để lấy job remote.
  - Mỗi trang 25 kết quả; dừng khi trang trả < 10 card.
- Parse card: tách theo `<li>`, lấy id từ `jobPosting:(\d+)` hoặc `jobs/view/...-(\d{8,})`, title `base-search-card__title`, công ty `base-search-card__subtitle`, địa điểm `job-search-card__location`, ngày `datetime="..."`.
- Chi tiết: `GET https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<id>` → `topcard__title`, `topcard__org-name-link`, `posted-time-ago__text`, `criteria__text` (seniority), mô tả `show-more-less-html__markup`; "No longer accepting" = đã đóng.
- Retry: tối đa 3 lần nếu body < 500 ký tự, nghỉ 3 giây; giữa các request nghỉ 0.7–3 giây.
- Lọc bằng regex từ khóa: số năm kinh nghiệm, tuổi, lương (triệu/VND/USD), tiếng Trung/Hàn/Nhật/Anh, tòa nhà/tầng, hạn nộp.
- `bld.py`, `cp_det.py`: tìm job có địa điểm làm việc ở các tòa nhà cụ thể (lọc theo tên tòa nhà trong mô tả).

**VietnamWorks (API JSON công khai)**
- `POST https://ms.vietnamworks.com/job-search/v1.0/search`, `Content-Type: application/json`.
- Body danh sách: `query=<kw>`, `filter=[{"field":"workingLocations.cityId","value":"24"}]` (Hà Nội), `order=[{"field":"approvedOn","value":"desc"}]`, `hitsPerPage=50`, `page=0..2`, `retrieveFields` = jobId, jobTitle, companyName, approvedOn, expiredOn, salaryMin/Max, prettySalary, jobUrl, address, jobLevelVI…
- Dừng khi gặp job cũ hơn mốc ngày hoặc trang < 50.
- Chi tiết: cùng endpoint với `filter=[{"field":"jobId","value":"<id>"}]`, lấy thêm `jobDescription`, `jobRequirement`, `yearsOfExperience`.
- `vnw.py` (bản cũ) đọc JSON-LD `JobPosting` từ trang HTML.

**CareerViet**
- Trang danh sách theo ngành + Hà Nội, trang 1–3: `https://careerviet.vn/viec-lam/<nganh>-tai-ha-noi-c..-l4-trang-<n>-vi.html`.
- Parse khối `class="job-item` → `job_link` (data-id, title, href), `company-name`, `Lương:`, `<time>`, nhãn "Mới".

**123job**
- `https://123job.vn/tuyen-dung?q=<kw>&l=Hà+Nội&sort=new`, parse link `https://123job.vn/viec-lam/...` + tên công ty + phần lương/địa điểm.

**Trang chi tiết bất kỳ (TopCV, Joboko, CareerLink…)**
- `ld.py`: đọc JSON-LD `JobPosting` (hỗ trợ `@graph`), in title, công ty, datePosted → validThrough, lương, địa chỉ, rồi các đoạn khớp regex.
- `bd.py`: lấy HTTP code, các trường JSON-LD, `<title>`, và đoạn có "Hạn nộp", "Ngày đăng", "Mức lương"…
- `txt.py`: bỏ script/style, lấy text từ "Mô tả" trở đi.

**TopCV**: `curl` bị 403, chỉ đọc được qua WebFetch. **ITviec**: ít job sales phù hợp.

### Keyword chính
sales manager, sales executive, trưởng phòng kinh doanh, trưởng nhóm kinh doanh, nhân viên kinh doanh, business development, key account, account manager, e-commerce, thương mại điện tử, shopee, tiktok shop, AI automation, AI agent, marketplace, B2B sales, giám đốc kinh doanh.

### Chống trùng
`da-gui.md` — danh sách link đã gửi cho anh (không copy vào repo, xem [state-files.md](state-files.md)). Trước khi gửi, so id job với file này.

## Không có trên box
- Mã digest của JarvisW (chạy trên yna) không nằm trên box.
- Không thấy script riêng cho JobsGO, CareerLink, TopDev; các site này được đọc bằng WebFetch/WebSearch khi cần.
- Dữ liệu thô (HTML, JSON kết quả, file `d_*.txt`) không đưa vào repo.
