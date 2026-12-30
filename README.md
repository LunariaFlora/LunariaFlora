# Hi, I'm LunariaFlora

![LunariaFlora · A seaside train beneath cherry blossoms, fireworks and shooting stars](https://raw.githubusercontent.com/LunariaFlora/LunariaFlora/main/assets/hanami/violet.svg)

I build AI agents, small Windows apps and camera systems for robots. I like working on the details you can see when you use them, from how a desktop pet moves when you drag it to how a robot finds its place on a printed map.

[Selected work](#selected-work) · [Recent work](#recent-work) · [AI activity](#ai-activity) · [More projects](#more-projects) · [Tools](#tools)

## Selected work

| | Inside the project |
| :--- | :--- |
| **[Personal Agent](https://github.com/LunariaFlora/personal-agent)** | One chat box for notes, discussions, bookmarks and file transfers. An MCP server gives other tools access to the workspace. |
| **[Nuonota](https://github.com/LunariaFlora/nuonota-pet)** | A desktop pet with a 2D sprite atlas and a 47-bone 3D rig. Drag it around and its appendages follow the speed and direction of your turn. |
| **[Grid map vision](https://github.com/LunariaFlora/smartcar-grid-map-vision)** | Camera firmware that turns a printed 12 × 16 grid into a map of walls, boxes and targets while tracking the car's position. |

## Recent work

<!-- recent:start -->

| Beijing date | Project | Latest commit |
|---|---|---|
| 2026-12-30 | [nuonota-pet](https://github.com/LunariaFlora/nuonota-pet) | [Give Nuonota nine automatic gestures, a stable hover and a new motion gallery i…](https://github.com/LunariaFlora/nuonota-pet/commit/e80f045437b7bf65bedfca8f716efd71263bdb61) |
| 2026-12-30 | [edge-time](https://github.com/LunariaFlora/edge-time) | [Use translucent live frost on clock and panels after WPF finishes window placement](https://github.com/LunariaFlora/edge-time/commit/fb80473e49b98ce6d44c9c7c23fa5ce8461e1f0e) |
| 2026-12-12 | [lunaria-site](https://github.com/LunariaFlora/lunaria-site) | [feat: Nuonota web desk pet page, first real work card, clearer index](https://github.com/LunariaFlora/lunaria-site/commit/07ee460763c2447cb29ef4f847cbf7c0de02e63d) |
| 2026-12-09 | [bupt-siae-planner](https://github.com/LunariaFlora/bupt-siae-planner) | [Improve mobile course selection modal with collapsible checks and per-module st…](https://github.com/LunariaFlora/bupt-siae-planner/commit/a78d4edf49357a827c967df2030a5792cd76b030) |

<!-- recent:end -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
  <img width="100%" alt="A snake chasing the contributions on my GitHub calendar" src="assets/snake.svg">
</picture>

## AI activity

I write a spec, split it into tasks and let an agent build a first pass. Then I try it myself. Whatever breaks becomes the next test case.

![All recorded tokens and AI usage over the last 30 complete days, with a seven-day subtotal and a breakdown by tool](assets/usage.svg)

<details>
<summary>How I count tokens</summary>

The top number totals all available records through yesterday in Beijing time. The chart and tool breakdown cover the last 30 complete days. [Tokscale](https://github.com/junhoyeo/tokscale) reads local usage records from four clients. The total adds input, cache reads, cache writes and output. I leave the separate reasoning field out of the sum to avoid double counting. Missing logs can leave gaps. These numbers describe recorded activity and do not measure spending or productivity.

</details>

## More projects

| Project | What it does |
|---|---|
| [medical-service-vision](https://github.com/LunariaFlora/medical-service-vision) | Vision subsystem for a medical-service robot: host-side QR decoding over TCP, board-side Code128 over USB. |
| [knowledge-points-miniapp](https://github.com/LunariaFlora/knowledge-points-miniapp) | Health-education loyalty mini program: points for verified watch time, in-store gift pickup with locked inventory, invitations, and an operations console with roles and audit logs. |
| [quantdesk](https://github.com/LunariaFlora/quantdesk) | Windows-native quantitative research workbench: market data, strategies, event-driven backtests and account reconciliation, checked against an independent Backtrader model. |
| [bill-analyzer](https://github.com/LunariaFlora/bill-analyzer) | Privacy-first spending analysis: imports WeChat, Alipay and bank statements, and reconciles cross-channel duplicates through reviewable links. |
| [chronic-paper-api](https://github.com/LunariaFlora/chronic-paper-api) | FastAPI adapter around a published hypertension classifier: strict validation, whole-table endpoints, Docker and systemd templates. |
| [bupt-siae-planner](https://github.com/LunariaFlora/bupt-siae-planner) | A browser-based course and GPA planner for BUPT SIAE students. |
| [lunaria-site](https://github.com/LunariaFlora/lunaria-site) | Three experiments for my personal website, including a pop-up notebook. |

## Tools

| Area | What I use |
|---|---|
| Languages | Python, C/C++, C#, JavaScript |
| Backend | FastAPI, uvicorn, SQLite, MySQL, Docker |
| Desktop | PySide6, tkinter, WPF (.NET 10), PyInstaller |
| Graphics and vision | OpenCV, OpenMV/MicroPython, Pillow, COLLADA rigs, sprite atlas slicing, CSS/Canvas motion |
| Engineering | Git, PowerShell, systemd, Nginx |

If you try one of my projects and something feels off, open an issue on its repository. I’d love to know what happened.
