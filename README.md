# AI 时代的软件工程

**用编码智能体交付可靠的软件。** 当代码都由 AI 编写，软件工程师还需要做什么？本书沿软件生命周期，讲解怎样让编码智能体理解需求，以及团队怎样独立验证、评测选型和安全发布。

**[在线阅读](https://baohua.ai/books/ai_software_engineering_guide/)** · [English](https://baohua.ai/books/ai_software_engineering_guide/en/) · [全书目录（GitHub）](https://github.com/yeasy/ai_software_engineering_guide/blob/main/SUMMARY.md) · [下载 PDF](https://github.com/yeasy/ai_software_engineering_guide/releases/latest/download/ai_software_engineering_guide-zh.pdf)

<img src="cover.png" width="210" alt="《AI 时代的软件工程》封面">

## 关于本书

你有没有遇到过这种情况：让 AI 帮忙设计页面布局，它很快就做好了，还说已经检查过。

你换到手机上一看，按钮被挡住了。再让它仔细检查一遍，它又挑出来一堆问题。

**既然一眼就能看出来，为什么非得要返工呢？**

现在写代码的工作完全可以交给[编码智能体](01_intro/README.md)，但还需要工程师逐项检查，验证已经成为新的瓶颈。

**当所有的代码都由 AI 编写，软件工程会发生哪些变化？**

## 为什么写这本书

一项[针对 50 多万名 GitHub 开发者的研究](https://www.nber.org/papers/w35275)比较了从代码补全到自主编程的三代工具。据估算，开发者每周提交代码的次数累计增加了 **240%**。在他们近期参与的仓库中，每周发布过新版本的仓库数只增加了 **30%**。编写代码之外的工作越来越重要。

**当写代码不再是瓶颈，软件工程师该把精力放在哪里？**

本书从需求分析、系统设计讲到测试和发布，讨论哪些经验依然适用，哪些做法需要改变。

本书不讲怎样构建智能体，也不深入上下文管理和安全攻防的技术细节，这些内容见[延伸阅读](#延伸阅读)中的同系列图书。本书关注的是：**团队用编码智能体开发软件，怎样保证交付的质量**。

## 从哪里开始

本书面向软件工程师、架构师和研发团队负责人，默认读者用过至少一种编码智能体。

- **第一次读** · 从[第一章](01_intro/README.md)和[第二章](02_economics/README.md)开始，看清瓶颈转到了哪里、哪些成本变了，再按全书顺序读下去。
- **在老系统里引入 AI** · 先读[第五章](05_legacy/README.md)，用特征测试固定现有行为，再结合新旧影子比对、确定性规则与智能体，安全改造存量代码。
- **被代码评审和页面返工拖慢** · 读[第七章](07_verification/README.md)，搭建分层验证漏斗，做好页面自查和风险分级评审，跟着[配套练习](appendix/practice.md)做一次验收。
- **要为团队选模型或换模型** · 读[第九章](09_evals/README.md)，用项目里的真实历史任务构建轻量评测集，低风险完成迁移。
- **负责智能体的权限、发布与团队治理** · 读[第六章](06_harness/README.md)的沙箱与提示注入，再读[第十章](10_operations/README.md)至[第十二章](12_organization/README.md)，划定发布、恢复、无人值守与组织分工的边界。

## 全书结构

- **第一部分：范式倒置（第 1–2 章）** · 看清瓶颈从写代码转向验证与理解（[第一章](01_intro/README.md)），拆解零成本代码下的工程经济学与系统熵增（[第二章](02_economics/README.md)）。
- **第二部分：意图与架构（第 3–5 章）** · 把隐性知识写成可验证的意图（[第三章](03_intent/README.md)），把约束写进模块边界、类型与仓库知识（[第四章](04_architecture/README.md)），在存量系统中安全引入智能体（[第五章](05_legacy/README.md)）。
- **第三部分：约束与验证（第 6–9 章）** · 把约束写进运行环境（[第六章](06_harness/README.md)），搭建分层验证、按风险评审（[第七章](07_verification/README.md)），集成多个智能体并行完成的改动（[第八章](08_multi_agent/README.md)），用真实任务评测与选型（[第九章](09_evals/README.md)）。
- **第四部分：放手与组织（第 10–12 章）** · 做好渐进发布、AI 排障与误操作恢复（[第十章](10_operations/README.md)），落实渐进授权、无人值守与责任归属（[第十一章](11_autonomy/README.md)），贯通端到端交付，并探讨研发组织演化与工程素养（[第十二章](12_organization/README.md)）。
- **附录** · 查阅[配套项目与练习索引](appendix/practice.md)、[术语表](appendix/glossary.md)和[参考文献](appendix/references.md)。

## 延伸阅读

- [大模型上下文工程权威指南](https://baohua.ai/books/context_engineering_guide/) · 深入学习检索、记忆和上下文压缩的技术实现。
- [智能体 Harness 工程指南](https://baohua.ai/books/harness_engineering_guide/) · 了解智能体运行时、工具层和安全机制的工程实现。
- [大模型安全权威指南](https://baohua.ai/books/ai_security_guide/) · 查阅提示注入、工具调用风险和纵深防御。

<details>

<summary>更多系列图书</summary>

- [智能体 AI 权威指南](https://baohua.ai/books/agentic_ai_guide/) · 学习智能体的架构、推理与协作。
- [大模型提示词工程指南](https://baohua.ai/books/prompt_engineering_guide/) · 练习提示词的设计与评估。
- [Claude 技术指南](https://baohua.ai/books/claude_guide/) · 学习 Claude API、工具调用和编程工作流。
- [大模型原理与架构](https://baohua.ai/books/llm_internals/) · 理解大语言模型的原理与架构。

</details>

## 反馈与贡献

欢迎在 [GitHub Issues](https://github.com/yeasy/ai_software_engineering_guide/issues) 报告勘误或提出建议，也可以[提交 Pull Request](https://github.com/yeasy/ai_software_engineering_guide/pulls)。

<details>

<summary>本地开发与预览</summary>

在 macOS 上安装 [mdPress](https://github.com/yeasy/mdpress)，然后在仓库根目录启动本地预览。

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

启动后打开[本地阅读地址](http://localhost:9000)。

</details>

## 许可证

本书采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可证。

您可以自由分享和演绎，但需署名、非商业使用、相同方式共享。
