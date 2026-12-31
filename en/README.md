# Software Engineering in the Age of AI

**Delivering reliable software with coding agents**

When AI writes the code, what work remains for software engineers? This book explains how to specify what an agent should build, verify its work independently, choose a model, and release software safely.

**[Read online](https://baohua.ai/books/ai_software_engineering_guide/en/)** · [Contents](https://github.com/yeasy/ai_software_engineering_guide/blob/main/en/SUMMARY.md) · [Chinese edition](https://baohua.ai/books/ai_software_engineering_guide/) · [Download PDF](https://github.com/yeasy/ai_software_engineering_guide/releases/latest/download/ai_software_engineering_guide-en.pdf)

<img src="cover.jpg" width="210" alt="Cover of Software Engineering in the Age of AI">

## About This Book

A developer asks an AI assistant to design a web page. The assistant produces a layout almost immediately and reports that it has checked the result.

The developer opens the page on a phone and finds a button partly covered. Asked to look again, the assistant comes back with a long list of flaws.

**If the flaws were so easy to spot, why did the assistant miss them the first time?**

[Coding agents](01_intro/README.md) can now write the code. Engineers still have to check each change. Verification has become the bottleneck.

**How does software engineering change when AI writes all the code?**

## Why I Wrote This Book

A [study of more than 500,000 GitHub developers](https://www.nber.org/papers/w35275) compared three generations of tools, from code completion to autonomous programming. The researchers estimated a cumulative **240%** increase in weekly commits per developer. Among the repositories each developer had recently worked on, the number with a release that week rose by only **30%**. As coding gets faster, the rest of the delivery process matters more.

**When coding is no longer the bottleneck, where should engineers focus their efforts?**

The chapters that follow examine which practices still work and which need to change, from requirements and design through testing and release.

The books listed under [Further Reading](#further-reading) cover agent design, context management, and AI security in depth. This book focuses on **how teams can deliver reliable software with coding agents**.

## Where to Start

This book is for software engineers, architects, and engineering leads who have used at least one coding agent.

- **Reading the book in order.** Start with [Chapter 1](01_intro/README.md) and [Chapter 2](02_economics/README.md) to see where the bottleneck has moved and how engineering decisions change as the cost of writing code approaches zero. Then read the remaining chapters in order.
- **Introducing AI into a legacy system.** [Chapter 5](05_legacy/README.md) shows how to capture existing behavior in characterization tests, compare old and new implementations side by side, and combine deterministic rules with agents to migrate code safely.
- **Reducing review delays and UI rework.** [Chapter 7](07_verification/README.md) shows how to verify changes in stages, have agents inspect the pages they build, and tailor reviews to risk. Use the [companion exercises](appendix/practice.md) to run an acceptance test.
- **Choosing or changing models.** [Chapter 9](09_evals/README.md) shows how to use past tasks from your project to build a small evaluation suite and reduce the risks of migration.
- **Managing permissions and releases.** Read the sections on sandboxing and prompt injection in [Chapter 6](06_harness/README.md), then read [Chapter 10](10_operations/README.md) through [Chapter 12](12_organization/README.md). Decide who can release software, who handles recovery, and which tasks agents may perform unattended.

## How the Book Is Organized

- **Part I · The Shifting Bottleneck (Chapters 1–2)** · [Chapter 1](01_intro/README.md) explains how the bottleneck moved from writing code to verifying and understanding it. [Chapter 2](02_economics/README.md) examines what happens to engineering costs and system complexity when writing code costs almost nothing.
- **Part II · Intent and Architecture (Chapters 3–5)** · [Chapter 3](03_intent/README.md) shows how to turn tacit knowledge into testable requirements. [Chapter 4](04_architecture/README.md) shows how to encode constraints in module boundaries, types, and repository knowledge. [Chapter 5](05_legacy/README.md) explains how to introduce agents safely into legacy systems.
- **Part III · Constraints and Verification (Chapters 6–9)** · [Chapter 6](06_harness/README.md) shows how to enforce constraints in the agent’s runtime. [Chapter 7](07_verification/README.md) builds layered verification and risk-based review. [Chapter 8](08_multi_agent/README.md) explains how to integrate changes from agents working in parallel. [Chapter 9](09_evals/README.md) uses real tasks to evaluate and select models.
- **Part IV · Autonomy and Organization (Chapters 10–12)** · [Chapter 10](10_operations/README.md) covers gradual rollouts, AI-assisted troubleshooting, and recovery from operational errors. [Chapter 11](11_autonomy/README.md) examines how to grant agents more autonomy in stages, let them work unattended, and assign responsibility. [Chapter 12](12_organization/README.md) follows a change through delivery and considers how engineering teams and the skills they need are evolving.
- **Appendices** · [Companion projects and exercises](appendix/practice.md), [glossary](appendix/glossary.md), and [references](appendix/references.md).

## Further Reading

- [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/) · Retrieval, memory, and context compression.
- [Harness Engineering Guide](https://baohua.ai/books/harness_engineering_guide/en/) · Agent runtimes, tools, and security controls.
- [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/) · Prompt injection, the risks of tool use, and defense in depth.

<details>

<summary>More books in the series</summary>

- [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/) · Agent architecture, reasoning, and collaboration.
- [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/) · Exercises in prompt design and evaluation.
- [Claude Technical Guide](https://baohua.ai/books/claude_guide/en/) · The Claude API, tool use, and coding workflows.
- [LLM Internals](https://baohua.ai/books/llm_internals/en/) · The principles and architecture of large language models.

</details>

## Feedback and Contributions

Report errors or suggest improvements on [GitHub Issues](https://github.com/yeasy/ai_software_engineering_guide/issues), or [submit a pull request](https://github.com/yeasy/ai_software_engineering_guide/pulls).

<details>

<summary>Local development and preview</summary>

On macOS, install [mdPress](https://github.com/yeasy/mdpress) and start the preview server from the English edition’s directory.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

Open the [local preview](http://localhost:9000).

</details>

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

You may share and adapt the book for noncommercial purposes as long as you give credit and distribute any adaptations under the same license.
