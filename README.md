<div align="center">

<a href="https://github.com/Hellblazer704">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=26&duration=3000&pause=800&color=7AA2F7&center=true&vCenter=true&width=700&lines=Hi%2C+I'm+Srisailesh+%F0%9F%91%8B;Engineer+%26+researcher;Machine+learning+%C2%B7+markets+%C2%B7+systems;I+build+things+%E2%80%94+then+try+to+break+them." alt="typing banner" />
</a>

<br/>

`machine learning`&nbsp;·&nbsp;`quantitative finance`&nbsp;·&nbsp;`low-level systems`

![Profile views](https://komarev.com/ghpvc/?username=Hellblazer704&color=7aa2f7&style=flat-square&label=profile+views)
[![Follow](https://img.shields.io/github/followers/Hellblazer704?label=Follow&style=flat-square&color=7aa2f7)](https://github.com/Hellblazer704)

</div>

---

```python
class Srisailesh:
    def __init__(self):
        self.role      = "Engineer & researcher"
        self.works_on  = ["machine learning", "quantitative finance", "systems"]
        self.languages = ["Python", "C++", "JavaScript"]
        self.principle = "build it, then try to break it before reality does"

    def what_i_care_about(self):
        return "code that's fast, results that are honest, and ideas that survive testing"
```

### 🧠 What I work on

- 🤖 **Machine learning & AI** — reinforcement learning, neuro-symbolic reasoning, applied ML on messy real-world data
- 🏗️ **AI infrastructure** — inference systems: paged KV-caches, continuous batching, and serving stacks built from scratch
- 📈 **Quantitative finance** — market microstructure, execution, and systematic strategies
- 🗳️ **Distributed systems** — Raft consensus from scratch, linearizability checking, and Jepsen-style fault injection
- ⚙️ **Systems & software** — low-latency C++, simulation engines, and full-stack apps

### 🚀 Featured projects

<div align="center">

<a href="https://github.com/Hellblazer704/raftkv">
  <img src="https://github-readme-stats.vercel.app/api/pin/?username=Hellblazer704&repo=raftkv&hide_border=true&theme=tokyonight" alt="raftkv" />
</a>
<a href="https://github.com/Hellblazer704/tinyserve">
  <img src="https://github-readme-stats.vercel.app/api/pin/?username=Hellblazer704&repo=tinyserve&hide_border=true&theme=tokyonight" alt="tinyserve" />
</a>
<a href="https://github.com/Hellblazer704/execlab">
  <img src="https://github-readme-stats.vercel.app/api/pin/?username=Hellblazer704&repo=execlab&hide_border=true&theme=tokyonight" alt="execlab" />
</a>
<a href="https://github.com/Hellblazer704/nanolob">
  <img src="https://github-readme-stats.vercel.app/api/pin/?username=Hellblazer704&repo=nanolob&hide_border=true&theme=tokyonight" alt="nanolob" />
</a>
<a href="https://github.com/Hellblazer704/pitwall">
  <img src="https://github-readme-stats.vercel.app/api/pin/?username=Hellblazer704&repo=pitwall&hide_border=true&theme=tokyonight" alt="pitwall" />
</a>

</div>

| Project | Domain | What it is |
|---|---|---|
| 🗳️ [**raftkv**](https://github.com/Hellblazer704/raftkv) | Distributed systems / Go | A **distributed, linearizable KV store on a from-scratch Raft** (no consensus libraries): fsync WAL, lease reads, exactly-once client sessions, and **dynamic sharding with live migration** — verified by a **from-scratch linearizability checker** that CI runs against **1000 randomized fault schedules per push**. Found-and-fixed bugs written up with root causes in `BUGS.md`. |
| 🤖 [**tinyserve**](https://github.com/Hellblazer704/tinyserve) | AI infra / Systems | A **from-scratch LLM inference server** (vLLM-lite): manual Qwen2 forward pass over a **paged KV-cache**, **continuous batching** with preemption, an OpenAI-compatible streaming API, and **speculative decoding** with exact verification. Measured **6.7× lower p99 TTFT** than static batching under Poisson load. |
| 🎯 [**execlab**](https://github.com/Hellblazer704/execlab) | Quant / RL | Optimal-execution research lab — L2 replay simulator, TWAP / VWAP / Almgren–Chriss, and a **PPO agent from scratch**, with honest, ablation-tested findings |
| ⚡ [**nanolob**](https://github.com/Hellblazer704/nanolob) | Systems / C++ | Low-latency **C++20** limit order book & matching engine with Binance L2 replay and a market-making simulator |
| 🏎️ [**pitwall**](https://github.com/Hellblazer704/pitwall) | Bayesian ML / Simulation | **F1 race-strategy Monte Carlo optimizer.** A hierarchical Bayesian tyre-degradation model that **separates fuel burn from tyre wear** — perfectly collinear within a stint — using a hand-rolled Gibbs sampler, feeding an **ensemble-vectorized** lap-by-lap race simulator and a reactive safety-car policy. Backtested on a **held-out season**: 2.47 places MAE, Brier 0.120 vs 0.250 climatology. The ablation **contradicted my own hypothesis** and is written up that way. |
| 🧩 [**Neuro-Symbolic RCA**](https://github.com/Hellblazer704/-Hybrid-Neuro-Symbolic-Approach-to-Root-Cause-Identification-in-Customer-Service-Interactions) | ML / NLP | Hybrid neuro-symbolic approach to root-cause identification in customer-service conversations |
| 🧭 [**ADAPT**](https://github.com/Hellblazer704/ADAPT_index_framework) | Quant | Regime-aware portfolio framework for Indian equities — market classification, multi-sleeve allocation, factor optimization vs NIFTY 50 TRI |
| 💳 [**Riskon**](https://github.com/Hellblazer704/Riskon) | Fintech / ML | Dynamic credit-scoring algorithm |

> 🗳️ **New — [raftkv](https://github.com/Hellblazer704/raftkv):** a distributed, linearizable key–value store built on a from-scratch Raft implementation — fsync WAL, lease reads, exactly-once sessions, and dynamic sharding with live migration — all verified by a from-scratch linearizability checker running **1000 randomized fault schedules on every CI push**. The bugs it caught (including two only CI found) are written up with root causes in `BUGS.md`.
>
> ⚡ **Also — [tinyserve](https://github.com/Hellblazer704/tinyserve):** the inference-serving machinery behind systems like vLLM, implemented by hand — forward pass, paged memory manager, continuous-batching scheduler, and speculative decoding — with the static-vs-continuous batching benchmark documented end-to-end.
>
> 💡 **Also start here →** [**execlab**](https://github.com/Hellblazer704/execlab)'s README walks through how a promising ML result turned out to be an *artifact* — and how a fair baseline exposed it. That mindset (breaking my own results before trusting them) is what I bring to everything.

### 🛠️ Tech I reach for

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B20-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

### 📊 A little about the code I ship

<div align="center">

![Stats](https://github-readme-stats.vercel.app/api?username=Hellblazer704&show_icons=true&hide_border=true&count_private=true&include_all_commits=true&theme=tokyonight)
![Top languages](https://github-readme-stats.vercel.app/api/top-langs/?username=Hellblazer704&layout=compact&hide_border=true&langs_count=8&theme=tokyonight)

</div>

---

<div align="center">

⚡ *"Build it, measure it, and try to break it — the market (and reality) will if you don't."*

<!-- Optional — drop your links in when ready:
📫  <a href="https://www.linkedin.com/in/your-handle">LinkedIn</a> · <a href="mailto:you@example.com">Email</a>
-->

</div>
