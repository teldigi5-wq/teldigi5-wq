# <a name="studio-banner" href="#studio-banner"><img width="100%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/poojana-systems-3d-animated.svg?v=325bfcd171ad" alt="Poojana Kaveesh Sellahewa — Backend and platform engineering. A coding studio in Colombo at sunset." /></a>

I build backend systems in **Java and TypeScript**, with a focus on authentication, event-driven architecture and observability. I’m pursuing a **BSc (Hons) in Information Technology at SLIIT**, Sri Lanka.

**Open to remote backend and platform engineering roles**, including internships and contract work.

[Portfolio](https://poojana-portfolio.vercel.app/) · [CV (PDF)](https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/Poojana_Kaveesh_ATS_2026.pdf) · [LinkedIn](https://www.linkedin.com/in/poojana-kaveesh-sellahewa-3048b8387/) · [Email](mailto:teldigi5@gmail.com)

## Flagship projects

### Aetheris Platform

A **Java 21 and Spring Boot** microservices platform built around service authentication, event-driven auditing and observability.

- JWT authentication at the API gateway and downstream services, with Redis rate limiting.
- PostgreSQL persistence, with user-creation events carried by RabbitMQ into an append-only audit log.
- OpenTelemetry traces requests across service boundaries.

The companion **Aetheris AI Runtime** coordinates tasks and approvals through a versioned integration contract.

[Platform](https://github.com/teldigi5-wq/aetheris-platform) · [AI runtime](https://github.com/teldigi5-wq/aetheris-ai-runtime) · [Integration contract](https://github.com/teldigi5-wq/aetheris-platform/blob/main/contracts/ai-runtime-boundary.v1.json) · [2,000+ commits](https://github.com/teldigi5-wq/aetheris-platform/commits/main/)

### ReliefMesh

I founded ReliefMesh to help Sri Lankan communities coordinate disaster response. The **Next.js and TypeScript prototype** is being prepared for **Problem Hunt 2026**.

- Incident reporting, responder assignment and case closure share one workflow.
- A Playwright test verifies the complete flow across resident, operator and responder roles.
- The Guardian SOS simulator models queued alerts and retries over LTE, SMS and a LoRa relay.

[Project site](https://reliefmesh-theta.vercel.app/) · [Repository](https://github.com/teldigi5-wq/reliefmesh) · [Workflow test](https://github.com/teldigi5-wq/reliefmesh/blob/main/tests/e2e/core-workflow.spec.ts) · [SOS simulation](https://github.com/teldigi5-wq/reliefmesh/blob/main/src/lib/guardian-resilience-demo.ts)

## Selected open-source contributions

| Project | What changed | Merged pull request |
| --- | --- | --- |
| Apache Wicket | Corrected Southern Hemisphere daylight-saving detection, with regression coverage for Sydney, Colombo and Lord Howe Island. | [#1975](https://github.com/apache/wicket/pull/1975) |
| jvm-mcp | Validated malformed request IDs and blank tool names to return correct JSON-RPC errors. | [#314](https://github.com/oscarbol09/jvm-mcp/pull/314) |
| agent-fs | Corrected folder searches to treat underscores and percent signs as literal characters in directory names. | [#258](https://github.com/desplega-ai/agent-fs/pull/258) |

[Support my open-source work on GitHub Sponsors](https://github.com/sponsors/teldigi5-wq)

**Supporting projects** · [Averis AI · Python document analysis](https://github.com/teldigi5-wq/averis-ai) · [FloodGuard · IoT flood monitoring](https://github.com/teldigi5-wq/floodguard-whatsapp-bot) · [Wayfarer · frontend design](https://github.com/teldigi5-wq/wayfarer-world-travel)

## Technical toolkit

<!-- Technology icons from Devicon, pinned to a verified revision. -->
<p>
  <strong>Backend and data</strong><br />
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/java/java-original.svg" width="36" height="36" alt="Java" title="Java" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/spring/spring-original.svg" width="36" height="36" alt="Spring Boot" title="Spring Boot" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/typescript/typescript-original.svg" width="36" height="36" alt="TypeScript" title="TypeScript" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/nodejs/nodejs-original.svg" width="36" height="36" alt="Node.js" title="Node.js" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/postgresql/postgresql-original.svg" width="36" height="36" alt="PostgreSQL" title="PostgreSQL" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/redis/redis-original.svg" width="36" height="36" alt="Redis" title="Redis" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/rabbitmq/rabbitmq-original.svg" width="36" height="36" alt="RabbitMQ" title="RabbitMQ" /></a><br />
  <sub>Java · Spring Boot · TypeScript · Node.js · PostgreSQL · Redis · RabbitMQ</sub>
</p>

<p>
  <strong>Web applications</strong><br />
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/nextjs/nextjs-original.svg" width="36" height="36" alt="Next.js" title="Next.js" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/react/react-original.svg" width="36" height="36" alt="React" title="React" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/prisma-toolkit.svg" width="36" height="36" alt="Prisma" title="Prisma" /></a><br />
  <sub>Next.js · React · Prisma</sub>
</p>

<p>
  <strong>Testing and delivery</strong><br />
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/junit/junit-original.svg" width="36" height="36" alt="JUnit" title="JUnit" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/vitest/vitest-original.svg" width="36" height="36" alt="Vitest" title="Vitest" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/playwright/playwright-original.svg" width="36" height="36" alt="Playwright" title="Playwright" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/docker/docker-original.svg" width="36" height="36" alt="Docker" title="Docker" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/githubactions/githubactions-original.svg" width="36" height="36" alt="GitHub Actions" title="GitHub Actions" /></a><br />
  <sub>JUnit · Vitest · Playwright · Docker · GitHub Actions</sub>
</p>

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
