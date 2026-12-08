<p align="center">
  <img src="assets/header.svg" width="100%" alt="osman@mini-cloud:~$ whoami — Osman Yahya Akıncı, Junior Cloud Architect @ Turkcell CCoE"/>
</p>

<p align="center">
  <a href="#now-building"><img src="https://img.shields.io/badge/%E2%96%B8_now_building-0b0f14?style=for-the-badge" alt="now building"/></a>
  <a href="#describe-osman"><img src="https://img.shields.io/badge/%E2%96%B8_kubectl_describe_osman-0b0f14?style=for-the-badge" alt="describe"/></a>
  <a href="#feast-in-production"><img src="https://img.shields.io/badge/%E2%96%B8_feast_architecture-0b0f14?style=for-the-badge" alt="feast"/></a>
  <a href="#guestbook"><img src="https://img.shields.io/badge/%E2%96%B8_say_hi-3fb950?style=for-the-badge" alt="say hi"/></a>
</p>

<p align="center">
  <a href="https://osmanyahya.com.tr"><img src="https://img.shields.io/badge/osmanyahya.com.tr-111822?style=flat-square&logo=googlechrome&logoColor=58a6ff" alt="website"/></a>
  <a href="https://www.linkedin.com/in/akincio"><img src="https://img.shields.io/badge/LinkedIn-111822?style=flat-square&logo=linkedin&logoColor=58a6ff" alt="LinkedIn"/></a>
  <a href="https://feast.tr"><img src="https://img.shields.io/badge/feast.tr-111822?style=flat-square&logo=cloudflare&logoColor=f38020" alt="feast"/></a>
  <img src="https://komarev.com/ghpvc/?username=osman-yahya&style=flat-square&color=3fb950&label=visitors" alt="profile views"/>
</p>

I build the ground other teams stand on. By day I'm a **Junior Cloud Architect** in Turkcell's Cloud Center of Excellence, where we're building an enterprise-grade Google Cloud foundation and helping application teams move to it. On the side I'm squeezing **LLMs onto edge devices**, turning **six bare-metal servers into a private mini-cloud**, and running **[feast](https://feast.tr)**, the restaurant platform I founded. I'm also a Computer Engineering student at ITU.

<h2 id="now-building">now building</h2>

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/edge-llm.svg" width="100%" alt="Small language model streaming tokens on a CPU-only device"/>
<br/><b>🧠 LLMs on the edge</b><br/>
<sub>Making language models small and fast enough to run on phone-class hardware: CPU-only, offline, measured honestly.
Benchmark harness: <a href="https://github.com/osman-yahya/feast-ai-bmTUI"><code>feast-ai-bmTUI</code></a></sub>
</td>
<td width="50%" valign="top">
<img src="assets/mini-cloud.svg" width="100%" alt="Six bare-metal nodes joining a private cluster"/>
<br/><b>🖧 6-node mini-cloud</b><br/>
<sub>Clustering six physical servers into one self-hosted cloud: shared compute, networking and storage under one control plane. Work in progress 🚧</sub>
</td>
</tr>
<tr>
<td colspan="2">
<b>☁️ Day job · Turkcell CCoE.</b> <sub>Landing zones, project hierarchy and IAM guardrails on GCP, all delivered as Terraform. I help app teams migrate their workloads, and I build agentic platforms that track and report on teams, projects and FinOps data.</sub>
</td>
</tr>
</table>

<h2 id="describe-osman">kubectl describe osman</h2>

<sub>👇 click a line to expand it</sub>

<details>
<summary><code>$ kubectl get roles --all-namespaces</code></summary>

```text
NAME                          ORG                     STATUS      SINCE
junior-cloud-architect        Turkcell · CCoE         Running     Aug 2026
founder-tech-lead             feast.                  Running     Aug 2024
it-project-member             Mercedes-Benz Türk      Completed   Jul 2026 → Aug 2026
ai-analytics-intern           Turkcell · Growth       Completed   Jan 2026 → Feb 2026
computer-engineer             UYSM (NSCC)             Completed   Jan 2025 → Jul 2026
full-stack-dev-intern         SnA Consulting          Completed   Jul 2025 → Aug 2025
```

</details>

<details>
<summary><code>$ cat stack.yaml</code></summary>

```yaml
cloud:     [gcp, terraform, landing-zones, iam, vpc, pub-sub, cloud-run]
platform:  [kubernetes, k3s, rancher, docker, nginx, github-actions]
edge:      [cloudflare-tunnels, r2, dns, ubuntu-server, linux-admin]
ai:        [edge-llm-inference, on-device-benchmarking, agentic-ai, mcp]
ml:        [python, scikit-learn, feature-engineering, ollama]
backend:   [go, django-drf, postgresql, redis, nats-jetstream, celery]
frontend:  [react, typescript, tailwind]
```

<p>
  <img src="https://skillicons.dev/icons?i=gcp,terraform,kubernetes,docker,cloudflare,nginx,linux,githubactions,go,py,django,postgres,redis,react,ts,aws&perline=16" alt="tech stack icons"/>
</p>

</details>

<details>
<summary><code>$ ls ~/projects --public</code></summary>

| repo | what it does |
|---|---|
| [`feast-ai-bmTUI`](https://github.com/osman-yahya/feast-ai-bmTUI) | TUI for chatting with and benchmarking edge-optimised LLMs under a phone-class CPU budget |
| [`localsage`](https://github.com/osman-yahya/localsage) | An AI assistant that runs on your machine with its own Wikipedia-sourced library |
| [`focus-engine`](https://github.com/osman-yahya/focus-engine) | A search engine where you're in full control |
| [`hiver`](https://github.com/osman-yahya/hiver) | Lightweight status panel for a fleet of standalone servers |
| [`k8spcks`](https://github.com/osman-yahya/k8spcks) | Bash scripts to install kubeadm, kubectl and kubelet |
| [`git2`](https://github.com/osman-yahya/git2) | Yes, Git 2 is live. Now it's time for Chess 2 |
| [`OOPinCpp`](https://github.com/osman-yahya/OOPinCpp) | Learn OOP syntax and basics in C++, interactively |

</details>

<details>
<summary><code>$ cat /etc/education</code></summary>

```text
B.Sc. Computer Engineering · Istanbul Technical University · 2023 → 2027
```

</details>

<h2 id="feast-in-production">feast, in production</h2>

<details>
<summary><b>How feast runs</b> (a diagram of the architecture I built and run)</summary>
<br/>

```mermaid
flowchart LR
    U([guests · restaurants]) --> CF[Cloudflare<br/>DNS · Tunnels]
    CF --> WEB
    CF --> MOB
    subgraph K[k3s cluster · dedicated hardware]
        WEB[React web] --> API[Django DRF API]
        MOB[Go mobile backend]
        API --> PG[(PostgreSQL)]
        MOB --> PG
        API --> RQ[[Redis workers]]
        MOB --> NATS[[NATS JetStream<br/>real-time messaging]]
    end
    API --> R2[(Cloudflare R2<br/>object storage)]
    API --> MAIL[Resend<br/>mail]
```

<sub>Moved off AWS to a cost-optimised stack: R2 for objects, dedicated servers running k3s, and no backend exposed to the public internet (everything goes through Cloudflare Tunnels).</sub>
</details>

<h2 id="guestbook">guestbook</h2>

Say hi and your name shows up here. A GitHub Action picks it up within a minute.

<p>
  <a href="https://github.com/osman-yahya/osman-yahya/issues/new?title=ping%3A+hello&body=Just+submit+this+issue+%E2%80%94+a+bot+will+add+you+to+the+guestbook+and+close+it."><img src="https://img.shields.io/badge/%24_ping_osman-3fb950?style=for-the-badge&logo=gnubash&logoColor=0b0f14" alt="ping osman"/></a>
</p>

<!-- GUESTBOOK:START -->
<p><a href="https://github.com/osman-yahya"><img src="https://github.com/osman-yahya.png?size=64" width="40" height="40" alt="osman-yahya" title="osman-yahya"/></a></p>
<sub>latest ping: <a href="https://github.com/osman-yahya">@osman-yahya</a> · 2026-12-08</sub>
<!-- GUESTBOOK:END -->

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/osman-yahya/osman-yahya/output/github-snake-dark.svg"/>
  <img src="https://raw.githubusercontent.com/osman-yahya/osman-yahya/output/github-snake.svg" width="100%" alt="snake eating my contribution graph"/>
</picture>
