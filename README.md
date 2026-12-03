<div align="center">

<img width="100%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/poojana-systems-3d-animated.svg?v=fb92df8caae9" alt="Poojana Kaveesh, backend and platform engineering" />

# Poojana Kaveesh Sellahewa

I’m an Information Technology undergraduate at **SLIIT in Sri Lanka**. I build backend services in Java, TypeScript and Python. I’m especially interested in how a system keeps track of who can act on a record and what happens to it next.

**Open to remote backend and platform engineering roles, including internships and contract work.**

[Portfolio](https://poojana-portfolio.vercel.app/) · [CV (PDF)](https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/Poojana_Kaveesh_ATS_2026.pdf) · [LinkedIn](https://www.linkedin.com/in/poojana-kaveesh-sellahewa-3048b8387/) · [Email](mailto:teldigi5@gmail.com)

<p>
<a href="#-currently-building">Projects</a> ·
<a href="#-engineering-evidence">Merged contributions</a> ·
<a href="#-technical-toolkit">Technical toolkit</a> ·
<a href="#-github-activity">GitHub activity</a>
</p>

</div>

## 🔭 Currently Building

### Featured engineering projects

**[ReliefMesh](https://github.com/teldigi5-wq/reliefmesh) · Emergency coordination prototype**

A resident reports a flooded road. An operator verifies the report and assigns a responder. The responder records the outcome, and the operator closes the case. I’m building that workflow with Next.js, TypeScript and PostgreSQL. The browser test signs in as all three roles and follows one case from start to finish. The Guardian device feed uses simulated events.

[Follow the case in Playwright](https://github.com/teldigi5-wq/reliefmesh/blob/main/tests/e2e/core-workflow.spec.ts) · [WhatsApp SOS integration](https://github.com/teldigi5-wq/reliefmesh/blob/main/src/app/api/integrations/whatsapp/sos/route.ts)

| Project | What you can inspect |
| --- | --- |
| **[Aetheris Platform](https://github.com/teldigi5-wq/aetheris-platform)** | Java 21 and Spring Boot services for identity, users and audit history. Each service verifies its own tokens, and RabbitMQ carries user events to the audit log. [Architecture decisions](https://github.com/teldigi5-wq/aetheris-platform/blob/main/docs/architecture-decisions.md) |
| **[FloodGuard](https://github.com/teldigi5-wq/floodguard-whatsapp-bot)** | I maintain the Node.js service that turns Firebase water-level readings into WhatsApp alerts. The hosted bot was last reported offline. A local demo replays five scenarios, including stale readings and loss of connectivity. [Offline demo](https://github.com/teldigi5-wq/floodguard-whatsapp-bot/blob/main/docs/OFFLINE_COMMAND_CENTER.md) |
| **[Averis AI](https://github.com/teldigi5-wq/averis-ai)** · Beta | Compares documents and highlights matching passages for human review. Its tests show how the similarity score changes when a reviewer excludes quotations or a bibliography. [Similarity tests](https://github.com/teldigi5-wq/averis-ai/blob/main/services/api/tests/test_similarity.py) |

### Other projects worth inspecting

| Project | What I worked on |
| --- | --- |
| **[Sentinel Security Platform](https://github.com/teldigi5-wq/sentinel-security-platform)** | Pre-production security lab that links each alert back to the signed sensor events that triggered it. |
| **[FinalForge](https://github.com/teldigi5-wq/finalforge)** | A study app for SLIIT students. Mock exams save answers and timing so students can resume an interrupted session. |
| **[Wayfarer](https://github.com/teldigi5-wq/wayfarer-world-travel)** | A travel planner with saved itineraries and optional searches for indicative flight and hotel prices. |
| **[Aetheris AI Runtime](https://github.com/teldigi5-wq/aetheris-ai-runtime)** | Python task orchestration behind a versioned contract with Aetheris Platform. Physical-machine validation remains pending. |

### A closer look at BoundaryLab

I founded BoundaryLab to help SaaS teams test who can read or change a record. In the public policy demo, a teammate can read a shared record under one policy, but editing it requires the owner. The tests cover all 32 combinations of identity, resource, action and policy in that example.

[BoundaryLab](https://boundarylab.vercel.app/) · [Try the policy demo](https://poojana-portfolio.vercel.app/#demoAuth) · [Read the policy tests](https://github.com/teldigi5-wq/poojana-portfolio/blob/main/tests/boundary-policy.test.mjs)

## ✅ Engineering Evidence

**Selected open-source contributions merged upstream**

| Project | What I changed | Pull request |
| --- | --- | --- |
| Apache Wicket | Fixed browser daylight-saving detection for the Southern Hemisphere. Added regression cases for Sydney, Colombo and Lord Howe Island’s half-hour clock change. | [#1975](https://github.com/apache/wicket/pull/1975) |
| jvm-mcp | Fixed JSON-RPC error responses for malformed request IDs and added validation for blank tool names. | [#314](https://github.com/oscarbol09/jvm-mcp/pull/314) |
| agent-fs | Fixed directory searches that treated underscores and percent signs as wildcards. A search inside `q_1` now stays in that folder even when `qX1` exists alongside it. | [#258](https://github.com/desplega-ai/agent-fs/pull/258) |

[Support my open-source work on GitHub Sponsors](https://github.com/sponsors/teldigi5-wq)

## 🧰 Technical Toolkit

<img width="100%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/engineering-pulse.svg?v=efb9ac2eb8a1" alt="Original animated engineering practice strip showing Backend, Distributed Systems, Cloud, Observability, IoT and AI" />

| Area | Tools I use |
| --- | --- |
| Backend and data | Java, Spring Boot, Python, FastAPI, Node.js, PostgreSQL, Redis, RabbitMQ |
| Web and connected devices | TypeScript, Next.js, React, Firebase, Arduino, ESP8266 |
| Testing and delivery | Playwright, Vitest, JUnit, Docker, GitHub Actions |

<details>
<summary>More tools by project</summary>

**Backend and platform**

<img src="https://skillicons.dev/icons?i=java,spring,python,fastapi,postgres,redis,rabbitmq,docker,kubernetes,linux&theme=dark" alt="Java, Spring, Python, FastAPI, PostgreSQL, Redis, RabbitMQ, Docker, Kubernetes and Linux" />

**Product development**

<img src="https://skillicons.dev/icons?i=nextjs,react,ts,js,nodejs,electron,flutter,dart,html,css&theme=dark" alt="Next.js, React, TypeScript, JavaScript, Node.js, Electron, Flutter, Dart, HTML and CSS" />

**Cloud and embedded systems**

<img src="https://skillicons.dev/icons?i=aws,firebase,supabase,git,github,arduino,vite&theme=dark" alt="AWS, Firebase, Supabase, Git, GitHub, Arduino and Vite" />

| Project | Additional tools |
| --- | --- |
| [Sentinel](https://github.com/teldigi5-wq/sentinel-security-platform) | HMAC-SHA256 for signed events and SQLite for local storage |
| [AnyDL Pro Ultra](https://github.com/teldigi5-wq/anydl-pro-ultra) | Electron, React, TypeScript and FFmpeg for desktop media workflows |
| [Portfolio](https://github.com/teldigi5-wq/poojana-portfolio) | GSAP / ScrollTrigger for motion and GitHub Actions for automated checks |
| [Wayfarer](https://github.com/teldigi5-wq/wayfarer-world-travel) | n8n for optional travel research workflows |

<sub>Technologies shown are tools used, studied or integrated in identifiable projects. Some integrations are experimental or disabled in production.</sub>

</details>

## 📈 GitHub Activity

<div align="center">

<img width="49%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/3-stats.svg?v=53ae06d46fbd" alt="Automatically generated GitHub activity statistics" />
<img width="49%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/1-repos-per-language.svg?v=6a9ae3742029" alt="Top repository languages in the generated GitHub statistics card" />

<img width="99%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/0-profile-details.svg?v=33148f531577" alt="Generated GitHub contribution history and account details" />

[Activity card workflow](https://github.com/teldigi5-wq/teldigi5-wq/actions/workflows/profile-activity.yml)

</div>

## 🐍 Contributions in Motion

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/github-contribution-grid-snake.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/github-contribution-grid-snake-dark.svg" alt="Animated snake moving through the actual public GitHub contribution graph for teldigi5-wq" />
</picture>

[Contribution graph workflow](https://github.com/teldigi5-wq/teldigi5-wq/actions/workflows/contribution-snake.yml)

## 🎓 Education & Next Step

<img align="right" width="84" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/profpic.png" alt="Portrait of Poojana Kaveesh Sellahewa" />

I’m studying for a **BSc (Hons) in Information Technology** at the Sri Lanka Institute of Information Technology. My current studies focus on algorithms, system design and applied AI.

[Get in touch](mailto:teldigi5@gmail.com) · [View my CV](https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/Poojana_Kaveesh_ATS_2026.pdf)
