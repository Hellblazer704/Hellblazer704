<img src="assets/hero.svg" alt="Srisailesh. I build systems and ML infrastructure from scratch, then try to break them." width="100%">

[Website](https://srisailesh.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/srisaileshn/)

<h2><img src="assets/heading-cluster.svg" alt="Make this cluster lose a write" width="100%"></h2>

Five nodes run [a small Raft built for this page](src/raft.py). Crash the leader, take down the majority, or send a write, then see what survives. Each button opens a prefilled GitHub issue. Submit it, and the picture updates in about a minute.

<!-- cluster:start -->
<img src="assets/cluster-0.svg" alt="Raft cluster: n3 leads term 1" width="100%">

<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C1&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><img src="assets/crash-1.svg" alt="Crash n1" width="108"></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C2&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><img src="assets/crash-2.svg" alt="Crash n2" width="108"></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C3&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><img src="assets/crash-3.svg" alt="Crash n3" width="108"></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C4&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><img src="assets/crash-4.svg" alt="Crash n4" width="108"></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C5&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><img src="assets/crash-5.svg" alt="Crash n5" width="108"></a>
<br>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Cwrite&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><img src="assets/write.svg" alt="Send a write" width="108"></a>

<sub>Nobody has played yet. So far: 0 crashes, 1 election.</sub>
<!-- cluster:end -->

<details>
<summary><b>Why it's hard to beat</b></summary>
<br>

A write counts as committed only after three of the five nodes have it on disk. A new leader needs three votes, and nodes refuse to vote for anyone whose log is behind their own. Any two groups of three share a node, so every new leader already holds every committed write.

You can still lose a write that was never committed. Leave the leader running alone, send it a write, crash it, then bring back the other four.

The full-size version is [raftkv](https://github.com/Hellblazer704/raftkv), which also handles partitions, snapshots, disk failures and sharding.

</details>

<!-- projects:start -->
<h2><img src="assets/heading-systems.svg" alt="Backend and performance" width="100%"></h2>

<a href="https://github.com/Hellblazer704/lock-whatif"><img src="assets/lock-whatif.svg" alt="lock-whatif: predicts how much faster a Linux program gets if one lock is fixed" width="276"></a>
<a href="https://github.com/Hellblazer704/fasterif"><img src="assets/fasterif.svg" alt="fasterif: predicts latency if one service were faster, from OpenTelemetry or Jaeger traces" width="276"></a>
<a href="https://github.com/Hellblazer704/stale-reads"><img src="assets/stale-reads.svg" alt="stale-reads: predicts how many PostgreSQL reads could move to a replica and how many would be stale" width="276"></a>
<a href="https://github.com/Hellblazer704/pool-rightsize"><img src="assets/pool-rightsize.svg" alt="pool-rightsize: predicts how many database connections a Java app needs" width="276"></a>
<a href="https://github.com/Hellblazer704/redis-rightsize"><img src="assets/redis-rightsize.svg" alt="redis-rightsize: predicts a Redis cache&#x27;s hit rate at every memory size" width="276"></a>
<a href="https://github.com/Hellblazer704/gogc-whatif"><img src="assets/gogc-whatif.svg" alt="gogc-whatif: predicts a Go program&#x27;s memory and GC CPU at other GOGC and GOMEMLIMIT settings" width="276"></a>
<a href="https://github.com/Hellblazer704/ratelimit-backtest"><img src="assets/ratelimit-backtest.svg" alt="ratelimit-backtest: replays access logs to show which real users a rate limit would block" width="276"></a>
<a href="https://github.com/Hellblazer704/crash-dedupe"><img src="assets/crash-dedupe.svg" alt="crash-dedupe: groups stack traces into distinct bugs" width="276"></a>

<h2><img src="assets/heading-ml.svg" alt="Machine learning and data" width="100%"></h2>

<a href="https://github.com/Hellblazer704/batchleak"><img src="assets/batchleak.svg" alt="batchleak: finds the PyTorch line that makes a model&#x27;s answer depend on its padding or batch" width="276"></a>
<a href="https://github.com/Hellblazer704/need-vector-index"><img src="assets/need-vector-index.svg" alt="need-vector-index: tells you whether your embeddings need a vector index at all" width="276"></a>
<a href="https://github.com/Hellblazer704/label-more"><img src="assets/label-more.svg" alt="label-more: tells you whether more labelled data would help your model, with odds" width="276"></a>
<a href="https://github.com/Hellblazer704/late-labels"><img src="assets/late-labels.svg" alt="late-labels: estimates recent rates, precision and recall before all the labels have arrived" width="276"></a>
<a href="https://github.com/Hellblazer704/sweep-regret"><img src="assets/sweep-regret.svg" alt="sweep-regret: replays a finished hyperparameter sweep to show whether early stopping would have lost the best run" width="276"></a>

<h2><img src="assets/heading-scratch.svg" alt="Built from scratch" width="100%"></h2>

<a href="https://github.com/Hellblazer704/raftkv"><img src="assets/raftkv.svg" alt="raftkv: a linearizable key-value store in Go" width="276"></a>
<a href="https://github.com/Hellblazer704/nanolob"><img src="assets/nanolob.svg" alt="nanolob: a C++20 matching engine" width="276"></a>
<a href="https://github.com/Hellblazer704/tinyserve"><img src="assets/tinyserve.svg" alt="tinyserve: an LLM inference server" width="276"></a>
<a href="https://github.com/Hellblazer704/execlab"><img src="assets/execlab.svg" alt="execlab: a trade execution research lab" width="276"></a>
<a href="https://github.com/Hellblazer704/pitwall"><img src="assets/pitwall.svg" alt="pitwall: a Formula 1 strategy optimizer" width="276"></a>

<!-- projects:end -->

<h2><img src="assets/heading-bugs.svg" alt="Bugs worth reading about" width="100%"></h2>

<details>
<summary><b>raftkv:</b> "wrong leader" was a lie, and writes ran twice</summary>
<br>

When a different entry committed at the index a client was waiting on, the server answered "wrong leader", which clients take to mean "safe to retry". But the old leader may already have replicated the entry, and the new one can commit it at another index. The client retried and the write applied twice. That reply is now "maybe", and client sessions remove the duplicates. All seven bugs are in [BUGS.md](https://github.com/Hellblazer704/raftkv/blob/main/BUGS.md).

</details>

<details>
<summary><b>execlab:</b> the reinforcement learning win that wasn't</summary>
<br>

The agent beat every classical strategy by 2.42 bps out of sample. Every one of those baselines paid to cross the spread, and the agent had only learned not to. A one-line strategy that also waits passively beat the agent by 0.60 bps. [Read the full result](https://github.com/Hellblazer704/execlab#readme).

</details>

<details>
<summary><b>nanolob:</b> two clocks, 1.44 seconds apart</summary>
<br>

Fills carried the exchange's timestamp and book updates carried the capture machine's, which ran 1.44 s behind. The clue was a one-second loss of 526 ticks on quotes sitting only a few ticks from the mid price. [See the bug table](https://github.com/Hellblazer704/nanolob#bugs-found-and-how).

</details>
