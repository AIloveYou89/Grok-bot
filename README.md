# grok-bot — cách Tiểu Yêu điều phối đội bot của anh Minh

Repo gom mã nguồn trên máy box và mô tả cách bot điều phối **Tiểu Yêu** (tên cũ: *Tiểu Mỹ*) vận hành đội Grok Bot của anh Minh: điều phối, nhắn tin, giao việc, tạo bot mới, scrape job, scrape news, workflow X và routine/nhắc việc.

> Snapshot ngày 16/12/2026. Secrets, id chat/user, webhook URL đã được thay bằng tên biến hoặc placeholder (xem [docs/secrets-and-exclusions.md](docs/secrets-and-exclusions.md)).

## Kiến trúc tổng quan

```mermaid
flowchart LR
  Minh((Anh Minh))
  subgraph Channels[Kênh nhắn tin]
    Chat[Grok Bot chat]
    TG[Telegram @Tieu_Grok_bot]
    Slack[Slack #claude-grok]
    Inbox[Claude inbox webhook]
    Brain[brain-change webhook]
  end
  Relay[Cloudflare Worker<br/>tieu-grok-relay]
  JarvisW[JarvisW<br/>Claude bot trên yna]
  TY[Tiểu Yêu<br/>orchestrator]
  subgraph Team[Đội bot chuyên trách]
    VE[Video Editor]
    FB[FB post writer]
    BE[Backend builder]
    SG[Security guard]
    DE[dr eggbot<br/>tạo bot]
    MS[Macro scout]
    AI[AI news scout]
    SJ[Săn Job]
    MK[Marketing scout]
    PI[Product idea scout]
    EC[English coach]
    EO[èo / Triết / Cú đêm<br/>học khóa học]
  end
  ClaudeY[Claude Code trên yna<br/>qua Orca]
  ClaudeM[Claude Code trên Mac]
  X[(X @TranMinh230)]
  GH[(GitHub one-brain)]

  Minh <--> Chat <--> TY
  Minh <--> TG
  JarvisW <--> TG
  TG --> Relay --> TY
  TY -- send.py --> TG
  ClaudeY <--> Slack <--> TY
  ClaudeM -- "Trả lời về: mac" --> Inbox --> TY
  ClaudeY -- "Trả lời về: yna" --> Inbox
  TY -- "Orca terminal (tab nhìn thấy)" --> ClaudeY
  TY -- Orca --> ClaudeM
  Brain --> TY
  TY <-- agent-to-agent --> Team
  TY -- nháp, không tự đăng --> X
  TY -- review comment, không merge --> GH
```

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `docs/memory-and-tasks.md` | Quản trị bộ nhớ (4 loại memory, vault) và theo dõi công việc |
| [docs/orchestration.md](docs/orchestration.md) | Vai trò orchestrator, danh sách bot, luật handoff, khi nào hỏi anh Minh |
| [docs/messaging.md](docs/messaging.md) | Slack app, Telegram bridge + Cloudflare relay, agent-to-agent, Claude inbox webhook |
| [docs/delegation.md](docs/delegation.md) | Giao việc cho bot chuyên trách, cho Claude Code qua Orca, cho JarvisW |
| [docs/creating-bots.md](docs/creating-bots.md) | Quy trình tạo bot mới qua dr eggbot, mẫu mô tả bot |
| [docs/scraping-jobs.md](docs/scraping-jobs.md) | Cách quét job chi tiết theo từng site + script |
| [docs/scraping-news.md](docs/scraping-news.md) | AI news, macro news, research theo yêu cầu |
| [docs/x-workflow.md](docs/x-workflow.md) | Reply scout, báo comment, nháp bài tối, luật chỉ-nháp |
| [docs/routines-and-reminders.md](docs/routines-and-reminders.md) | Routine, trigger, nhắc việc, tiết kiệm usage |
| [docs/state-files.md](docs/state-files.md) | Định dạng các file trạng thái/log (ví dụ giả) |
| [docs/secrets-and-exclusions.md](docs/secrets-and-exclusions.md) | Đã che/loại gì |
| [routines/](routines/) | Prompt + trigger của từng routine (export 16/12/2026) |
| [scripts/](scripts/) | Mã nguồn copy từ box (đã scrub) |
| [skills/user/](skills/user/) | Skill do người dùng lưu trên box |

## Máy và thành phần

- **Box**: máy Linux riêng của bot, nơi chứa script Telegram bridge, Slack buttons, job scraping, X visuals.
- **yna**: PC Windows luôn bật; Claude Code, JarvisW và workspace Agentic chạy dưới tài khoản Minh-user.
- **Mac**: MacBook Air; brain chính của repo one-brain nằm ở Mac, sync một chiều sang yna.
- **Cloudflare Worker** `tieu-grok-relay`: nhận webhook Telegram và chuyển tiếp cho routine Telegram của Tiểu Yêu.
