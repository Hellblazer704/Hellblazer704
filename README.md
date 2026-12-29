# Srisailesh

I build systems software and machine learning infrastructure from scratch, test it hard, and write up what broke. I'm most interested in consensus and storage, LLM inference serving, low-latency C++, and simulators that hold up on data they haven't seen.

[Website](https://srisailesh.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/srisaileshn/)

## Systems

**[raftkv](https://github.com/Hellblazer704/raftkv)** · Go<br>
A sharded, linearizable key-value store on my own Raft implementation, with no consensus libraries. Every push to main runs 1,000 randomized fault schedules through a linearizability checker I also wrote. The bugs found along the way are documented with root causes in [BUGS.md](https://github.com/Hellblazer704/raftkv/blob/main/BUGS.md).

**[nanolob](https://github.com/Hellblazer704/nanolob)** · C++20<br>
A limit order book and matching engine that allocates nothing on the heap while matching. Median add latency is 33 ns on a laptop, and the [benchmark notes](https://github.com/Hellblazer704/nanolob/blob/main/BENCHMARKS.md) cover each step from the textbook design to that number. It also replays real Binance market data and checks the result against exchange snapshots.

## Machine learning

**[tinyserve](https://github.com/Hellblazer704/tinyserve)** · Python, PyTorch<br>
An LLM inference server with a paged KV cache, continuous batching, speculative decoding and an OpenAI-compatible API. Continuous batching cut p99 time to first token from 3.10 s to 0.46 s against static batching at 8 requests per second, measured on a CPU with a small synthetic model. [Benchmark report](https://github.com/Hellblazer704/tinyserve/blob/main/benchmarks/REPORT.md).

**[execlab](https://github.com/Hellblazer704/execlab)** · Python, PyTorch<br>
Does reinforcement learning beat classical trade execution? I wrote the order-book simulator, the baselines and the PPO agent to find out. The agent looked 2.4 bps better until I added a one-line passive baseline, which beat it by 0.6 bps. The README explains where the apparent win came from.

**[pitwall](https://github.com/Hellblazer704/pitwall)** · Python<br>
A Formula 1 race-strategy optimizer that separates tyre wear from fuel burn with a hierarchical Bayesian model. Fitted on 2022–2024 and tested on the unseen 2025 season, it predicts finishing position with a mean absolute error of 2.47 places.

## Tools

Go, C++20, Python and JavaScript. PyTorch, NumPy, FastAPI, React, Docker, Prometheus and GitHub Actions.
