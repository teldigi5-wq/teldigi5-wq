# <a name="studio-banner" href="#studio-banner"><img width="100%" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/poojana-systems-3d-animated.svg?v=325bfcd171ad" alt="Poojana Kaveesh Sellahewa — Backend and platform engineering. A coding studio in Colombo at sunset." /></a>

<div align="center">

<a href="https://poojana-portfolio.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-poojana--portfolio.vercel.app-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
<a href="https://www.linkedin.com/in/poojana-kaveesh-sellahewa-3048b8387/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="mailto:teldigi5@gmail.com"><img src="https://img.shields.io/badge/Email-teldigi5%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
<a href="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/assets/Poojana_Kaveesh_ATS_2026.pdf"><img src="https://img.shields.io/badge/CV-Download_PDF-F59E0B?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Download CV" /></a>
<a href="https://sencria-website.vercel.app/"><img src="https://img.shields.io/badge/Business-SENCRIA_%C2%B7_Let%27s_talk-7C3AED?style=for-the-badge&logo=googlechrome&logoColor=white" alt="My business: SENCRIA. Let's talk business" /></a>

<img src="https://img.shields.io/badge/Open_to-Remote_backend_%26_platform_roles-16A34A?style=flat-square" alt="Open to remote backend and platform roles" />
<img src="https://img.shields.io/badge/Based_in-Colombo%2C_Sri_Lanka_(UTC%2B5%3A30)-334155?style=flat-square" alt="Based in Colombo, Sri Lanka" />

<a href="https://hub.xerj.org/contributors/teldigi5-wq"><img src="https://hub.xerj.org/contributors/teldigi5-wq/badge.svg" alt="XERJ Corpus Hub contributor" /></a>

</div>

### Hi, I'm Poojana Kaveesh Sellahewa: backend and platform engineer

I build backend systems in **Java and TypeScript**. My focus is on the parts that have to be right: **authentication, event-driven architecture, observability and secure delivery**. I'm pursuing a **BSc (Hons) in Information Technology at SLIIT**, Sri Lanka.

**Open to remote backend and platform engineering roles**, including internships and contract work.

**Have a project in mind? Let's talk business.** I run [**SENCRIA**](https://sencria-website.vercel.app/), my software studio. We build AI automation, websites, mobile apps, custom software, SaaS platforms and MVPs for clients worldwide. Start a project on the [SENCRIA website](https://sencria-website.vercel.app/) or email me at [teldigi5@gmail.com](mailto:teldigi5@gmail.com).

<table>
<tr>
<td width="50%" valign="top">

**How I engineer**

- **Prove it first.** Every security fix starts as a failing test.
- **Fail closed.** Missing secrets, bad tokens or stale data stop the system instead of being guessed around.
- **Evidence over claims.** CI checks that the docs never claim more than was verified.
- **Defence in depth.** Each service verifies identity itself, so bypassing the gateway gets you nothing.

</td>
<td width="50%" valign="top">

**At a glance**

- 🏗️ 4 Spring Boot services behind a JWT gateway
- 🔍 Full OpenTelemetry → Prometheus, Loki, Tempo → Grafana
- 🛡️ 100+ CI workflows: CodeQL, SBOM + OSV, Trivy
- 🌏 3 fixes merged upstream, including **Apache Wicket**
- 🌐 4 live websites designed and shipped for brands and a restaurant

</td>
</tr>
</table>

## Flagship projects

### Aetheris Platform

A **Java 21 and Spring Boot** microservices platform built around service authentication, event-driven auditing and observability. It is my flagship backend project.

```mermaid
flowchart LR
    UI[React dashboard] --> GW[API gateway<br/>JWT · scopes · Redis rate limits]
    GW --> ID[Identity] & US[Users] & AU[Audit]
    US -- events --> MQ{{RabbitMQ}} --> AU
    ID & US & AU --> PG[(PostgreSQL)]
    GW --> RT[Aetheris AI Runtime]
```

- JWT authentication at the API gateway **and** in every downstream service, with Redis rate limiting.
- PostgreSQL persistence, with user-creation events carried by RabbitMQ into an append-only audit log.
- OpenTelemetry traces each request across service boundaries.
- Five real security bugs found and fixed, each reproduced in CI first: IDOR, an encoded-URL auth bypass, refresh-token reuse, a poison message and a start-order crash.

The companion **Aetheris AI Runtime** coordinates tasks and approvals through a versioned integration contract. Models propose actions, and deterministic policy decides.

[Platform](https://github.com/teldigi5-wq/aetheris-platform) · [AI runtime](https://github.com/teldigi5-wq/aetheris-ai-runtime) · [Integration contract](https://github.com/teldigi5-wq/aetheris-platform/blob/main/contracts/ai-runtime-boundary.v1.json) · [Security case studies](https://github.com/teldigi5-wq/aetheris-platform/blob/main/docs/security/case-studies.md) · [2,000+ commits](https://github.com/teldigi5-wq/aetheris-platform/commits/main/)

### ReliefMesh

ReliefMesh is a concept I designed to help Sri Lankan communities coordinate disaster response, from a citizen's SOS to a closed incident. The **Next.js and TypeScript prototype** is being prepared for **Problem Hunt 2026**.

- Incident reporting, verification, responder assignment and case closure share one audited workflow.
- A Playwright test verifies the complete flow across resident, operator and responder roles.
- The Guardian SOS simulator models queued alerts and retries over LTE, SMS and a LoRa relay.
- SOS reports arrive from the web, a mobile app and WhatsApp through an HMAC-signed ingest endpoint.

[Project site](https://reliefmesh-theta.vercel.app/) · [Repository](https://github.com/teldigi5-wq/reliefmesh) · [Workflow test](https://github.com/teldigi5-wq/reliefmesh/blob/main/tests/e2e/core-workflow.spec.ts) · [SOS simulation](https://github.com/teldigi5-wq/reliefmesh/blob/main/src/lib/guardian-resilience-demo.ts)

## Selected open-source contributions

| Project | What changed | Merged pull request |
| --- | --- | --- |
| Apache Wicket | Corrected Southern Hemisphere daylight-saving detection, with regression coverage for Sydney, Colombo and Lord Howe Island. | [#1975](https://github.com/apache/wicket/pull/1975) |
| jvm-mcp | Validated malformed request IDs and blank tool names to return correct JSON-RPC errors. | [#314](https://github.com/oscarbol09/jvm-mcp/pull/314) |
| agent-fs | Corrected folder searches to treat underscores and percent signs as literal characters in directory names. | [#258](https://github.com/desplega-ai/agent-fs/pull/258) |

[Support my open-source work on GitHub Sponsors](https://github.com/sponsors/teldigi5-wq)

## More projects

**Supporting projects** · [Averis AI · Python document analysis](https://github.com/teldigi5-wq/averis-ai) · [FloodGuard · IoT flood monitoring](https://github.com/teldigi5-wq/floodguard-whatsapp-bot) · [Wayfarer · frontend design](https://github.com/teldigi5-wq/wayfarer-world-travel) · [Sentinel · security operations](https://github.com/teldigi5-wq/sentinel-security-platform)

| Project | What it shows | Stack |
| --- | --- | --- |
| [Averis AI](https://github.com/teldigi5-wq/averis-ai) | Evidence-first similarity analysis, Supabase RLS, idempotent billing webhooks | FastAPI · Next.js · pgvector |
| [Sentinel](https://github.com/teldigi5-wq/sentinel-security-platform) | HMAC-signed sensor ingestion, replay resistance, a tamper-evident audit chain | FastAPI · Next.js · SQLite |
| [FloodGuard](https://github.com/teldigi5-wq/floodguard-whatsapp-bot) | IoT telemetry to WhatsApp alerts that never announce a false "all clear" | Node.js · Firebase · Arduino |
| [Wayfarer](https://github.com/teldigi5-wq/wayfarer-world-travel) | A worldwide travel planner that never invents a price, with a deploy-exposure lockdown | Vanilla JS · Vercel |

## Websites I've designed and built

| Website | What it is | Built with |
| --- | --- | --- |
| [Sencrea Store](https://sencrea-store.vercel.app/) | An online shoe store with 80 products, URL-synced filters, a full checkout flow and zero axe-core accessibility violations | HTML · CSS · ES modules |
| [Sencria Real Estate](https://sencria.vercel.app/) | A cinematic Colombo real-estate homepage with a scroll-scrubbed hero film | Next.js · GSAP · Lenis |
| [SENCRIA](https://sencria-website.vercel.app/) | My own software studio's website, with a real-time WebGL hero that falls back gracefully on low-end devices | Next.js · Three.js · GSAP |
| [999 Lounge Wellawaya](https://999-lounge-wellawaya.vercel.app/) | A restaurant and private-events website with a searchable 36-dish menu and an event enquiry flow | HTML · CSS · JavaScript |

## Technical toolkit

<!-- Technology icons from Devicon, pinned to a verified revision. Ordered by how much I use them. -->
<p align="center">
  <strong>Languages and backend</strong><br />
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/java/java-original.svg" width="48" height="48" alt="Java" title="Java" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/spring/spring-original.svg" width="48" height="48" alt="Spring Boot" title="Spring Boot" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/typescript/typescript-original.svg" width="48" height="48" alt="TypeScript" title="TypeScript" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/nodejs/nodejs-original.svg" width="48" height="48" alt="Node.js" title="Node.js" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/python/python-original.svg" width="48" height="48" alt="Python" title="Python" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/fastapi/fastapi-original.svg" width="48" height="48" alt="FastAPI" title="FastAPI" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/kotlin/kotlin-original.svg" width="48" height="48" alt="Kotlin" title="Kotlin" /></a><br />
  <sub>Java · Spring Boot · TypeScript · Node.js · Python · FastAPI · Kotlin</sub>
</p>

<p align="center">
  <strong>Data, messaging and infrastructure</strong><br />
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/postgresql/postgresql-original.svg" width="48" height="48" alt="PostgreSQL" title="PostgreSQL" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/redis/redis-original.svg" width="48" height="48" alt="Redis" title="Redis" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/rabbitmq/rabbitmq-original.svg" width="48" height="48" alt="RabbitMQ" title="RabbitMQ" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/firebase/firebase-original.svg" width="48" height="48" alt="Firebase" title="Firebase" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/docker/docker-original.svg" width="48" height="48" alt="Docker" title="Docker" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/kubernetes/kubernetes-original.svg" width="48" height="48" alt="Kubernetes" title="Kubernetes" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/prometheus/prometheus-original.svg" width="48" height="48" alt="Prometheus" title="Prometheus" /></a><br />
  <sub>PostgreSQL · Redis · RabbitMQ · Firebase · Docker · Kubernetes · Prometheus</sub>
</p>

<p align="center">
  <strong>Web, mobile, quality and observability</strong><br />
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/nextjs/nextjs-original.svg" width="48" height="48" alt="Next.js" title="Next.js" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/react/react-original.svg" width="48" height="48" alt="React" title="React" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/tailwindcss/tailwindcss-original.svg" width="48" height="48" alt="Tailwind CSS" title="Tailwind CSS" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/flutter/flutter-original.svg" width="48" height="48" alt="Flutter" title="Flutter" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/playwright/playwright-original.svg" width="48" height="48" alt="Playwright" title="Playwright" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/githubactions/githubactions-original.svg" width="48" height="48" alt="GitHub Actions" title="GitHub Actions" /></a>
  <a href="#technical-toolkit"><img src="https://raw.githubusercontent.com/devicons/devicon/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6/icons/grafana/grafana-original.svg" width="48" height="48" alt="Grafana" title="Grafana" /></a><br />
  <sub>Next.js · React · Tailwind CSS · Flutter · Playwright · GitHub Actions · Grafana</sub>
</p>

## GitHub activity

<!-- github-activity:start -->
**3.7k** commits · **1.5k** pull requests · **13** stars earned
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
  <a name="contribution-history" href="#contribution-history"><img width="700" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/0-profile-details.svg?v=f0312c2857c2" alt="My contribution history over the past year" /></a>
</p>

<p align="center">
  <a name="profile-statistics" href="#profile-statistics"><img width="348" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/3-stats.svg?v=72e25e4fca3a" alt="GitHub totals for stars, commits, pull requests, issues and repositories contributed to" /></a>
  <a name="productive-hours" href="#productive-hours"><img width="348" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/4-productive-time.svg?v=3fb8118a0653" alt="Commits by hour of day in Colombo time" /></a>
</p>

<p align="center">
  <a name="commit-languages" href="#commit-languages"><img width="348" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/2-most-commit-language.svg?v=fee0cc999aae" alt="Languages by share of commits" /></a>
  <a name="repository-languages" href="#repository-languages"><img width="348" src="https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/profile-summary-card-output/github_dark/1-repos-per-language.svg?v=e26ef33b315b" alt="Languages by share of repositories, with percentages" /></a>
</p>
