## 配套项目与练习索引

随书 [`examples/` 目录](https://github.com/yeasy/ai_software_engineering_guide/tree/main/examples)提供 6 份离线可运行的 Python 练习脚本、1 份共享测试夹具、`AGENTS.md`、技能与决策样例各 1 份，以及 1 套浏览器页面验收练习。所有练习均使用合成数据，不依赖外部网络或正式服务。

Python 练习需要 Python 3.10 及以上版本（标准库自带 SQLite）。在仓库根目录运行命令，脚本仅使用内存或临时目录，结束后会自动清理。

### 本地预览与构建

在仓库根目录启动 [mdPress](https://github.com/yeasy/mdpress) 可本地预览全书或重新构建离线 HTML：

```bash
mdpress-cli build --format html --output _book/index.html
```

分发离线阅读包时，如需同步运行练习，请一并保留 `examples/` 目录。

### 练习一：仓库入口、技能与隔离冲突（对应第 3、4、8 章）

结合[第三章](../03_intent/README.md)的决策记录、[第四章](../04_architecture/4.3_repo_knowledge.md)的 `AGENTS.md` 与技能规范，以及[第八章](../08_multi_agent/8.3_isolation.md)的工作区外资源隔离，用 `examples/AGENTS.md.example`、`examples/decision.txt` 和 `examples/SKILL.md.example` 做前两次实验，再运行一份共享测试夹具：

1. 新开一个智能体会话，只给它 `examples/AGENTS.md.example` 和 `examples/decision.txt`，问它借阅记录里的归还日期应填哪个日期，检验它能否顺着入口说明找到权威决策依据。
2. 运行隔离冲突演示脚本，或把 `examples/SKILL.md.example` 交给智能体按步骤核对，观察读者和馆员两份报表先后写入同一输出路径时，后写的怎样覆盖先写的，让内部备注混进读者文件，再对比改用独立工作目录后的结果：

```bash
python3 examples/evidence.py
```

3. `examples/discount_cases.json` 收录 [3.3 节](../03_intent/3.3_spec_plan.md)的表 3-3 与表 3-4，购物车、结算和退货的测试都读取它。运行脚本，看它注入的七种错误各被哪条用例拦下：

```bash
python3 examples/discount.py
```

### 练习二：并发乱序、状态机缩减与抽象代价（对应第 2、7 章）

对应[第二章](../02_economics/2.4_abstraction.md)关于规则重复与公共抽象的取舍，以及[第七章](../07_verification/7.2_independent_acceptance.md)关于并发乱序保存和基于属性的测试自动缩减反例的讨论。运行前先预测“总是覆盖”和“只存第一份”两种实现各自会在什么到达顺序下失败，再执行脚本验证：

```bash
python3 examples/verify.py
```

脚本会演示：乱序保存的四种实现、重开文档后如何保留新稿和迟到的旧稿、把复杂购物车失败序列缩减成 3 步最小复现路径（并在修复后通过 3,298 条有效序列验证），以及导出规则分放三处时漏改月报、误带内部备注，各产生几份错误文件。

### 练习三：浏览器视口、滚动遮挡与页面自查（对应第 7 章 7.4 节）

对应[前言](../README.md)与[7.4 节](../07_verification/7.4_ui_acceptance.md)的快递查件页验收。在浏览器中打开 `examples/layout.html`，页面右上角有两个下拉框，一个切换甲版（宣传优先）与乙版（查询优先），另一个切换“有遮挡”与“已修复”。先在 390 × 844 手机视口下对比甲、乙两版的首屏信息顺序；再选“有遮挡”，查询测试单号 `QY001` 并滚到页底，观察底部固定帮助条对“重新查询”按钮下边框的 20 像素遮挡；最后切到“已修复”对比。

如本机已安装 Node.js、Playwright 与 Chromium，可运行自动化布局检查脚本，在按钮底边上方 2 像素处点击，确认焦点回到输入框。再按 Tab 键回到按钮，检查固定栏有没有挡住按钮。

```bash
node examples/check-layout.cjs
```

### 练习四：评测评分、按类别对照与交付成本（对应第 9 章）

对应[第九章](../09_evals/README.md)的三项内容：检验智能体在没有提醒时能否守住红线，按任务类别定位退步，核对含返工在内的总交付成本。运行离线评测脚本：

```bash
python3 examples/eval.py
```

观察输出中“总通过率”为何会掩盖特定类别的退步，以及逐题配对找出的新增合格与退步任务。

[9.4 节](../09_evals/9.4_experiments.md)的 McNemar 检验、按题配对 bootstrap 和 `pass^k` 见下面的脚本，替换评测记录时，每题保留唯一题号。例如，`Q01:110` 表示第 1 题前两次通过，第三次失败。先用 `paired_runs` 按题号配对，再计算置信区间。

```bash
python3 examples/compare.py
```

### 练习五：中断重试幂等、权限拦截与选择性撤销（对应第 10、11、12 章）

对应[第十章](../10_operations/10.3_recovery.md)的批量误操作选择性恢复、[第十一章](../11_autonomy/11.2_permissions.md)的越权拦截与中断后幂等核实，以及[第十二章](../12_organization/12.1_end_to_end.md)的批量导入端到端演练：

```bash
python3 examples/recovery.py
```

重点观察三件事：未获批准的对象、已失效的提醒和被改过的正文都在发送端被强制拦截；导入任务中途中断后重跑不会写入重复记录；按批次执行选择性撤销时，会准确跳过撤销前已被用户正常编辑过的记录，避免二次破坏。
