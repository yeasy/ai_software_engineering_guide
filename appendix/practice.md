## 配套项目与练习索引

随书 [`examples/` 目录](https://github.com/yeasy/ai_software_engineering_guide/tree/main/examples)提供 6 份离线可运行的 Python 练习脚本、1 份共享测试夹具、`AGENTS.md`、技能与决策样例各 1 份，以及 1 套浏览器页面验收练习。练习使用合成数据。Python 脚本和查件页均可离线运行，不连接生产服务。

Python 练习需要 Python 3.10 及以上版本（标准库自带 SQLite）。在仓库根目录运行命令，脚本仅使用内存或临时目录，结束后会自动清理。

### 本地预览与构建

在仓库根目录用 [mdPress](https://github.com/yeasy/mdpress) 构建中英文离线版。构建完成后，按命令输出的路径打开相应的 HTML 文件。

```bash
mdpress-cli build --format html --output _book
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

对照四种保存方式的结果。重新打开文档后，旧会话中迟到的两稿能找回吗？会不会覆盖新稿？

购物车的失败序列能缩减到 3 步，修复后应通过 3,298 条有效序列的检查。再看导出结果，漏改月报和误带内部备注，分别会生成几份错误文件？

### 练习三：浏览器视口、滚动遮挡与页面自查（对应第 7 章 7.4 节）

[前言](../README.md)提到手机上的按钮被挡住了。打开 `examples/layout.html`，按 [7.4 节](../07_verification/7.4_ui_acceptance.md)的步骤复现。

1. 把视口设为 390 × 844，分别查看甲版和乙版。不滚动页面，能看到哪些内容？
2. 选择乙版和“有遮挡”，查询 `QY001`。等网点信息出现后滚到页底。固定的帮助条遮住了“重新查询”按钮下方约 20 像素。分别点击按钮中央和靠近底边的位置，结果一样吗？
3. 切到“已修复”，重复查询和点击。确认整个按钮可见，两处都能点击。

如本机已安装 Node.js、Playwright 与 Chromium，可运行自动化布局检查脚本，在按钮底边上方 2 像素处点击，确认焦点回到输入框。再按 Tab 键回到按钮，检查固定栏有没有挡住按钮。

```bash
node examples/check-layout.cjs
```

### 练习四：评测评分、按类别对照与交付成本（对应第 9 章）

[第九章](../09_evals/README.md)讲到，两个方案得分相同，擅长的任务可能不同。先看一组页面验收记录。

```bash
python3 examples/eval.py
```

两版都通过了 10 项任务中的 8 项。哪一项由失败变为通过，哪一项退步了？再看另一组成本记录。两种方案都花了 360 元，每项合格交付的成本为什么不同？

再用 [9.4 节](../09_evals/9.4_experiments.md)的 30 道题复算。每题有 3 次运行记录。例如，`Q01:110` 表示第 1 题前两次通过，第三次失败。替换记录时要保留唯一的题号，`paired_runs` 靠它把两版结果配在一起。

```bash
python3 examples/compare.py
```

脚本用 `HOLDOUT` 标出 8 道模拟留出题。先核对两组成绩。首轮净增的两题来自哪一组？

再合并 30 道题练习统计方法。用首轮新增通过的 5 题和退步的 3 题做 McNemar 检验。再看全部 3 次的结果，用配对自助法估计两版平均通过率之差。新版的 `pass@3` 约为 97%，`pass^3` 却只有 50%。有多少道题至少通过了一次，又有多少道题每次都通过？

### 练习五：中断重试幂等、权限拦截与选择性撤销（对应第 10、11、12 章）

这份脚本用三组独立的记录演示[第十章](../10_operations/10.3_recovery.md)的选择性恢复、[第十一章](../11_autonomy/11.2_permissions.md)的发送授权与重试，以及[第十二章](../12_organization/12.1_end_to_end.md)的导入中断与撤销。

```bash
python3 examples/recovery.py
```

- 图纸误改名后，为什么东门恢复原名，西门保留新名？东门后来修改的图纸还在吗？
- 发送提醒时，收件人未获批准、读者已经取书或正文被改动，都会被拦下。服务已受理但应答丢失时，脚本怎样确认无需重发？
- 导入中断后重试，联系人没有重复添加。撤销后，林青的号码 101 和 204 为什么都保留了，周禾的记录却被删掉了？
