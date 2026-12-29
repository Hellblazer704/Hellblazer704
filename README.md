<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Srisailesh. I build systems and ML infrastructure from scratch, then try to break them." width="100%"></picture>

[Website](https://srisailesh.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/srisaileshn/)

## Try to make this cluster lose a write

Five nodes run [a small Raft built for this page](src/raft.py). Crash the leader, take down the majority, or send a write, then see what survives. Each button opens a prefilled GitHub issue. Submit it, and the picture updates in about a minute.

<!-- cluster:start -->
<!-- cluster:end -->

<details>
<summary><b>Why it's hard to beat</b></summary>
<br>

A write counts as committed only after three of the five nodes have it on disk. A new leader needs three votes, and nodes refuse to vote for anyone whose log is behind their own. Any two groups of three share a node, so every new leader already holds every committed write.

You can still lose a write that was never committed. Leave the leader running alone, send it a write, crash it, then bring back the other four.

The full-size version is [raftkv](https://github.com/Hellblazer704/raftkv), which also handles partitions, snapshots, disk failures and sharding.

</details>

## Projects

<a href="https://github.com/Hellblazer704/raftkv"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/raftkv-dark.svg"><img src="assets/raftkv-light.svg" alt="raftkv: a linearizable key-value store in Go" width="335"></picture></a>
<a href="https://github.com/Hellblazer704/nanolob"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nanolob-dark.svg"><img src="assets/nanolob-light.svg" alt="nanolob: a C++20 matching engine" width="335"></picture></a>
<a href="https://github.com/Hellblazer704/tinyserve"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tinyserve-dark.svg"><img src="assets/tinyserve-light.svg" alt="tinyserve: an LLM inference server" width="335"></picture></a>
<a href="https://github.com/Hellblazer704/execlab"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/execlab-dark.svg"><img src="assets/execlab-light.svg" alt="execlab: a trade execution research lab" width="335"></picture></a>
<a href="https://github.com/Hellblazer704/pitwall"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pitwall-dark.svg"><img src="assets/pitwall-light.svg" alt="pitwall: a Formula 1 strategy optimizer" width="335"></picture></a>
<a href="https://srisailesh.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/website-dark.svg"><img src="assets/website-light.svg" alt="Website: srisailesh.vercel.app" width="335"></picture></a>

## Bugs worth reading about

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
