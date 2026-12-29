<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Srisailesh. I build systems and ML infrastructure from scratch, then try to break them." width="100%"></picture>

[Website](https://srisailesh.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/srisaileshn/)

## Try to make this cluster lose a write

Five nodes run [a small Raft built for this page](src/raft.py). Crash the leader, take down the majority, or send a write, then see what survives. Each button opens a prefilled GitHub issue. Submit it, and the picture updates in about a minute.

<!-- cluster:start -->
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/cluster-0-dark.svg"><img src="assets/cluster-0-light.svg" alt="Raft cluster: n3 leads term 1" width="100%"></picture>

<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C1&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/crash-1-dark.svg"><img src="assets/crash-1-light.svg" alt="Crash n1" width="130"></picture></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C2&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/crash-2-dark.svg"><img src="assets/crash-2-light.svg" alt="Crash n2" width="130"></picture></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C3&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/crash-3-dark.svg"><img src="assets/crash-3-light.svg" alt="Crash n3" width="130"></picture></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C4&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/crash-4-dark.svg"><img src="assets/crash-4-light.svg" alt="Crash n4" width="130"></picture></a>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Ccrash%7C5&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/crash-5-dark.svg"><img src="assets/crash-5-light.svg" alt="Crash n5" width="130"></picture></a>
<br>
<a href="https://github.com/Hellblazer704/Hellblazer704/issues/new?title=raft%7Cwrite&amp;body=Press%20the%20green%20button%20below%20without%20changing%20the%20title.%20The%20cluster%20on%20the%20profile%20updates%20in%20about%20a%20minute."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-dark.svg"><img src="assets/write-light.svg" alt="Send a write" width="130"></picture></a>

<sub>Nobody has played yet. So far: 0 crashes, 1 election.</sub>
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
