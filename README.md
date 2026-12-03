# <a name="studio-banner" href="#studio-banner"><img width="100%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/poojana-systems-3d-animated.svg?v=c2dbd4da110d" alt="Poojana Kaveesh Sellahewa — Backend and platform engineering. A coding studio in Colombo at sunset." /></a>

I’m pursuing a BSc (Hons) in Information Technology at SLIIT in Sri Lanka. I build distributed services in Java and TypeScript, with a focus on how they manage identity, exchange events and trace a request across service boundaries.

Open to remote backend and platform engineering roles, including internships and contract work.

[Portfolio](https://poojana-portfolio.vercel.app/) · [CV (PDF)](https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/Poojana_Kaveesh_ATS_2026.pdf) · [LinkedIn](https://www.linkedin.com/in/poojana-kaveesh-sellahewa-3048b8387/) · [Email](mailto:teldigi5@gmail.com)

## Flagship projects

### Aetheris Platform

Aetheris is my flagship backend project, built with Java 21 and Spring Boot. The API gateway and downstream services validate JWTs on protected routes. When the user service creates a record in PostgreSQL, RabbitMQ carries the event to an append-only audit log. Redis handles rate limiting, and OpenTelemetry traces requests across services.

The companion **Aetheris AI Runtime** coordinates tasks and approvals through a versioned contract with the platform. The platform repository has more than 2,000 commits on `main`.

[Platform repository](https://github.com/teldigi5-wq/aetheris-platform) · [AI runtime repository](https://github.com/teldigi5-wq/aetheris-ai-runtime) · [Integration contract](https://github.com/teldigi5-wq/aetheris-platform/blob/main/contracts/ai-runtime-boundary.v1.json) · [Commit history](https://github.com/teldigi5-wq/aetheris-platform/commits/main/)

### ReliefMesh

I founded ReliefMesh to help Sri Lankan communities coordinate disaster response. I’m preparing the prototype for my **Problem Hunt 2026** pitch. In the Next.js and TypeScript application, a resident reports an incident, an operator assigns a responder, and the responder records the outcome on the same case.

A Playwright test follows one report from submission to closure across all three roles. The Guardian SOS simulator models how an alert queues during an outage and retries over LTE, SMS or a LoRa relay.

[Project site](https://reliefmesh-theta.vercel.app/) · [Repository](https://github.com/teldigi5-wq/reliefmesh) · [Incident workflow test](https://github.com/teldigi5-wq/reliefmesh/blob/main/tests/e2e/core-workflow.spec.ts) · [SOS simulation](https://github.com/teldigi5-wq/reliefmesh/blob/main/src/lib/guardian-resilience-demo.ts)

## Selected open-source contributions

| Project | What changed | Merged pull request |
| --- | --- | --- |
| Apache Wicket | Fixed daylight-saving detection in Southern Hemisphere browsers. Regression cases cover Sydney, Colombo and the half-hour clock change on Lord Howe Island. | [#1975](https://github.com/apache/wicket/pull/1975) |
| jvm-mcp | Corrected JSON-RPC error responses for malformed request IDs and added validation for blank tool names. | [#314](https://github.com/oscarbol09/jvm-mcp/pull/314) |
| agent-fs | Fixed folder searches that treated underscores and percent signs as wildcards. A search within `q_1` now stays in that directory. | [#258](https://github.com/desplega-ai/agent-fs/pull/258) |

[Support my open-source work on GitHub Sponsors](https://github.com/sponsors/teldigi5-wq)

**Supporting projects** · [Averis AI · Python document analysis](https://github.com/teldigi5-wq/averis-ai) · [FloodGuard · IoT flood monitoring](https://github.com/teldigi5-wq/floodguard-whatsapp-bot) · [Wayfarer · frontend design](https://github.com/teldigi5-wq/wayfarer-world-travel)

## Technical toolkit

| Area | Tools |
| --- | --- |
| Backend and data | Java, Spring Boot, TypeScript, Node.js, PostgreSQL, Redis, RabbitMQ |
| Web applications | Next.js, React, Prisma |
| Testing and delivery | JUnit, Vitest, Playwright, Docker, GitHub Actions |

## GitHub activity

<!-- github-activity:start -->
**3.3k** commits · **1.3k** pull requests · **13** stars earned
<!-- github-activity:end -->

<p align="center">
  <a name="contribution-calendar" href="#contribution-calendar">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/github-contribution-grid-snake-dark.svg" />
      <img width="700" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/github-contribution-grid-snake.svg" alt="An animated snake moves across my GitHub contribution calendar" />
    </picture>
  </a>
</p>

<p align="center">
  <a name="contribution-history" href="#contribution-history"><img width="700" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/0-profile-details.svg?v=33148f531577" alt="My contribution history over the past year" /></a>
</p>

<p align="center">
  <a name="profile-statistics" href="#profile-statistics"><img width="348" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/3-stats.svg?v=53ae06d46fbd" alt="GitHub totals for stars, commits, pull requests, issues and repositories contributed to" /></a>
  <a name="repository-languages" href="#repository-languages"><img width="348" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/1-repos-per-language.svg?v=6a9ae3742029" alt="Languages by share of repositories, with percentages" /></a>
</p>
