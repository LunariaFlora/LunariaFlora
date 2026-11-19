# Hi, I'm LunariaFlora

I'm an independent developer interested in AI agents and developer tools, especially how agents connect to tools through MCP, manage context, and automate multi-step workflows. I also follow developments in LLM infrastructure and robotics software, particularly robot perception and camera-based localization.

## What I build

- **Desktop tools** — small Windows apps that open with a double-click, no server and no account required.
- **Embedded vision** — QR and Code128 decoding, grid and colour recognition on OpenMV/MicroPython boards, with results handed to the controller over serial or TCP.
- **Service backends** — FastAPI with SQLite or MySQL, keeping the operations that must be atomic inside transactions, so a half-finished run never leaves the ledger wrong.
- **AI agents and automation** — agents that search, write and watch on their own, with a person judging the result.
- **Visuals and motion** — sprite atlases, skeletal rigs, interface texture: making things not only work, but hold up to look at.

## Stack

| Area | What I use |
|---|---|
| Languages | Python, C/C++, C#, JavaScript |
| Backend | FastAPI, uvicorn, SQLite, MySQL, Docker |
| Desktop | PySide6, tkinter, WPF (.NET 10), PyInstaller |
| Graphics and vision | OpenCV, OpenMV/MicroPython, Pillow, COLLADA rigs, sprite atlas slicing, CSS/Canvas motion |
| Engineering | Git, PowerShell, systemd, Nginx |

## Some work

| Project | What it does |
|---|---|
| [nuonota-pet](https://github.com/LunariaFlora/nuonota-pet) | A standalone desktop pet with two render paths — a 2D atlas and a 47-bone 3D rig — where the appendages lag behind a drag by speed and turn rate. No account, no network. |
| [medical-service-vision](https://github.com/LunariaFlora/medical-service-vision) | Vision subsystem for a medical-service robot: host-side QR decoding over TCP, board-side Code128 over USB. |
| [knowledge-points-miniapp](https://github.com/LunariaFlora/knowledge-points-miniapp) | Health-education loyalty mini program: points for verified watch time, in-store gift pickup with locked inventory, invitations, and an operations console with roles and audit logs. |
| [quantdesk](https://github.com/LunariaFlora/quantdesk) | Windows-native quantitative research workbench: market data, strategies, event-driven backtests and account reconciliation, checked against an independent Backtrader model. |
| [personal-agent](https://github.com/LunariaFlora/personal-agent) | A local personal workspace that starts from a chat box: four entry points for quick notes, discussion, bookmarks and file transfer, with notes, memory, a daily digest and an MCP server. |
| [bill-analyzer](https://github.com/LunariaFlora/bill-analyzer) | Privacy-first spending analysis: imports WeChat, Alipay and bank statements, and reconciles cross-channel duplicates through reviewable links. |
| [smartcar-grid-map-vision](https://github.com/LunariaFlora/smartcar-grid-map-vision) | Camera-board firmware for a grid-map puzzle car: reads a printed 12x16 mat, classifies walls, boxes and targets, and keeps track of its own position. |
| [chronic-paper-api](https://github.com/LunariaFlora/chronic-paper-api) | FastAPI adapter around a published hypertension classifier: strict validation, whole-table endpoints, Docker and systemd templates. |

## How I use AI

The rhythm is the same every day: write the spec, break it into tasks, let it build, look at the result, send it back when it is wrong.

![Codex usage: 10.3B lifetime tokens, 410.2M peak day, 14h 40m longest task, 54-day streak](assets/codex-usage.jpg)

---

If any of these projects interests you, or you spot something I got wrong, open an issue on the repository — that is the quickest way to reach me.
