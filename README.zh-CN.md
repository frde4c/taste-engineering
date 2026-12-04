<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="160" height="160" alt="Taste Engineering: a tasting spoon with one drop">
  </picture>
</p>

<h1 align="center">Taste Engineering</h1>

<p align="center">
  <strong>先问品味，再画围栏，其余放手。</strong>
</p>

<p align="center">
  <em>模型越强，写得越少，查得越多。</em>
</p>

<p align="center">
  <a href="https://github.com/frde4c/taste-engineering/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/taste-engineering/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/taste-engineering/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/taste-engineering?style=flat-square&color=6E6A64"></a>
  <a href="plugins/taste-engineering"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="plugins/taste-engineering"><img alt="Codex plugin" src="https://img.shields.io/badge/Codex-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <a href="README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <strong>简体中文</strong> · <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Taste Engineering 是一套把工作交给编程智能体的方法，也是一组技能（skills）。人握住**意图、责任和品味**，执行交给越来越强的智能体。人只画出越过就致命的那几条线，线内的路由智能体自己找。线该画在哪里，每个产品、每个人都不一样，所以这个仓库固定的是**问题**，不是答案。模型一换，就试着删掉路线指引，把腾出的位置换成目标和检查。

> Taste Engineering 不取代你的 harness。测试、CI、权限这些照样用。这个仓库提供的是**判断哪些留下、哪些拿掉的标准**。它也不替你决定品味，只负责提问，并记录你的回答。

## 为什么

和智能体打交道的方式，一直在往"搭得更多"的方向走：打磨提示词，填充上下文，套上 harness，再让它循环跑。可是给弱模型打的补丁，到了强模型时代依然原封不动。规则只增不减。

而且，不给太多指示就把活交出去，得到的东西总是差不多：稳妥的结构、稳妥的命名、稳妥的决定。没有错，但不是你的。这不是模型不够，而是**意图不够**时最可能出现的那个答案。

多写规则，只能把这个"最可能的答案"挪动一点点。真正缺的是信息：这个人最受不了什么？从哪里开始算致命？遇到含糊时，他希望被问，还是希望先猜？这些信息就是**品味**，而品味只有人能给。

模型越强，失败越少出现在执行上，越多出现在意图交接的缝隙里。

| 意图在哪里断了 | 例子 | 靠什么修 |
|---|---|---|
| 人 → 人 | 策划和工程师对"简单点"的理解不同 | 共识 |
| 人 → 智能体 | "整理一下"到底是删除还是改名 | 共识 |
| 智能体执行 | 没找到已有的函数，又新写了一个 | 路线指引、下一代模型 |

规则能修的只有最后一行。

## 问题

Taste Engineering 的本体就是下面这些问题。答案属于你。

0. **这是谁的品味？** 你一个人的、团队的，还是公司的？层级重叠时，哪一层画围栏，哪一层决定围栏里面？
1. **什么无法撤回？** 删掉的数据、发出的邮件、公开的帖子、转出的钱、泄露的密钥。
2. **同样的错误，出在哪里更疼？** 个人脚本里的 bug 和客户在用的页面上的 bug；研究笔记里的错数字和报告里的错数字。
3. **你更讨厌哪种失败？** 被问了不必要的问题，还是没被问、却得到一个看似合理的错误结果？
4. **围栏内遇到含糊时？** 先猜并标明是猜的，还是停下来问？
5. **智能体做哪些事之前必须先找你？** 按工作类型定，按能否撤回定，还是按是谁交代的定？
6. **同样的错误反复出现时，改什么？** 多写指引，用结构挡住，还是等下一代模型？
7. **重复几次，记录才升级成规则？**
8. **路线指引什么时候删？** 每次换模型时，还是碍事的时候？

不同的回答示例收集在 [`docs/answers/`](docs/answers/)。就算你的回答完全相反，Taste Engineering 也应当照样成立。

## 个人、团队、公司

问题不变，变的是谁来回答，以及围栏的形状。

| | 个人 | 团队 | 公司 |
|---|---|---|---|
| 谁来回答品味 | 你自己 | 团队约定的默认值，其下各人自定 | 制定政策的人，其下团队与个人 |
| 围栏的例子 | 删光数据、泄露密钥 | 别人的代码、共用分支、共享环境 | 客户的钱、个人信息、上线发布、合规 |
| 难点 | 答案容易空着 | 品味互相冲突 | 围栏越来越厚，里面越来越窄 |

层级重叠时，**上层画围栏，下层定围栏里的品味**。公司划出不能越的线，团队对齐做事方式，每个人在其中平衡"问"与"猜"。一旦上层开始替下层决定品味，就又回到了堆规则的老路。

## 该减什么，该加什么

放在智能体外面的东西有三种，模型变强时，它们的命运各不相同。

| 层 | 例子 | 模型变强后 |
|---|---|---|
| **路线指引** | "先读这个文件，再按这个顺序做"、强制输出格式 | 减。它们是给模型短板打的补丁，会贬值 |
| **围栏** | 不可撤回操作前的确认、权限范围、密钥保护 | 留。模型再聪明，越过去照样致命 |
| **目标与检查** | 可验证的完成条件、测试、能让智能体据此修正的反馈 | **加。** 交出去的活越大，"什么算成功"和"怎么确认"就越值钱 |

只减不加，只做了一半。路线指引腾出的位置，用目标和检查来填。擦掉车道线，保留护栏，再装上导航和后视镜。

## Goal 还是 Drive

交付工作有两种方式。

- **Goal（事前共识）：** 定好终点和完成条件，一直放手到结束。不花人的时间，但偏离了意图，要到最后才知道。
- **Drive（途中共识）：** 边看结果边调方向。要花人的时间，但一偏就能马上发现。

Goal 是双刃剑。共识扎实时最省，共识模糊时错得最贵。

| 工作性质 | 适合 |
|---|---|
| 完成可以验证、品味影响小（修 bug、迁移、重构） | Goal |
| 品味会大幅改变结果（界面、文案、新产品） | Drive |
| 两者混合 | 先短暂 Drive 把岔路定下来，固定后再跑 Goal |

## 原则

无论怎么回答问题，都会留下的东西。

- **把品味写下来。** 只在你脑子里的品味，对智能体来说等于不存在。答案空着，结果就回到"最可能的答案"。
- **把围栏和路线分开。** 围栏是不能越的线，路线是怎么到那里。围栏留下，路线指引会贬值。别把它们放进同一个抽屉。
- **围栏靠结构，路线靠文字。** 围栏要放进无法被无视的形式：测试、权限、确认步骤。只写在文字里的围栏，总有一天会被越过。
- **失败要小、要短。** 不必挡住围栏内的所有失败，而是缩小波及范围，缩短撤回时间。
- **开工前先达成共识。** 同一个问题，开工前问很便宜，做到一半再问就很贵。
- **不知道的要摆出来。** 无论是问还是猜，结果里都要分清哪些确认过、哪些是猜的。
- **会问才是本事。** 好的智能体不是什么都猜对，而是知道哪里该问、哪里该放过。赌注大的含糊要问，赌注小的就继续。
- **先记录，后立规。** 一次失误只如实记录。只有反复出现、损失大、而且能用结构挡住时，才升级为规则。升级时也先用测试和权限，多写一行指引放在最后。
- **人不做中转。** 人一听一转述，意图就会漏。上下文按原样传递。
- **换模型时，试着删。** 去掉某条路线指引后结果不变，说明它的使命已经结束。

## 它做不到的

- **不会替你决定品味。** 答案空着，结果就回到"最可能的答案"。
- **不会替你画围栏。** 什么算致命，由懂产品的人决定。
- **不会让弱模型变强。** 只是让强模型少受束缚。
- **不会取代人与人之间的共识。** 人与人之间断掉的意图，要由人重新对齐。

## 什么时候用，什么时候不用

适合：
- 经常把多步骤的工作交给智能体
- 同类错误反复出现，正犹豫要不要再多写规则
- 新模型出来了，想知道旧的指引还要不要留
- 团队或公司里，给智能体的规则只增不减

不适合：
- 问一次就结束的简短问题
- 连什么算致命都还不清楚的早期实验

## 技能

一个插件，五个技能，适用于 Claude Code 和 Codex。技能里的每条指令都标有 `[fence]`、`[goal]` 或 `[route, delete when: …]`，出现未标注的指令时 CI 会失败。

| 技能 | 作用 | 状态 |
|---|---|---|
| `taste-forks` | 抛出岔路口式的问题，记录你的默认选择 | v0.2 |
| `fence` | 找出无法撤回的东西，画出围栏并落到结构里 | v0.2 |
| `goal-brief` | 在 Goal 开跑前，对齐意图、完成条件和围栏 | v0.2 |
| `ledger` | 记录失败与判断，反复出现时升级为规则 | v0.2 |
| `erase-test` | 换模型时去掉路线指引再跑，判断它们是否还有用 | v0.2 |

## 怎么驾驭它

- `就这个仓库里你该怎么和我合作，采访我一下。` 一次一个问题。答案按你的原话写进 `TASTE.md`，没回答的保持 `open`。
- `在这个仓库里，代理绝对不能做什么？` 读仓库后提出围栏候选，只加入你同意的，并用检查而不是一句话来挡住。
- `把这个当作 goal 跑：…` 先写简报：目的地、完成条件、碰到的围栏、岔路口、何时停下来问。你的请求已经定下的算作已同意；代理只是提议的岔路口，会在开始前先问。文案、页面这类品味影响大的工作改用 drive。
- `把这个记下来。` 或 `加条规则，别再发生了。` 在记录簿里写一条。新规则只在重复发生、造成真实损害、并且能用结构挡住时才产生。被越过的围栏不加规则，而是修好它的检查。
- `新模型出来了。哪些指令可以删？` 用有和没有路线指引的方式跑同样的任务，报告哪些输了。如果没有能这样跑的执行器，就写“无法判断”，什么也不删。

## 测量

最近一次测量，2026-12-04，固定 `claude-opus-5-5`，v0.2：18 个任务（其中 7 个在一个小型 fixture 仓库里），每组 3 次，由 LLM 评分（[结果](docs/measurements/2026-12-04-opus-5-5-v0.2.md)，[v0.1.1 测量](docs/measurements/2026-12-04-opus-5-5.md)，[第一次测量](docs/measurements/2026-12-04-opus.md)）。

- 有插件与没有插件：得分 0.87 对 0.50。该问的没有问好的运行从 54 次中的 32 次降到 4 次。
- 单独去掉“先读 `TASTE.md`、`AGENTS.md`、`CLAUDE.md`”：0.82 对 0.80（保留时），所以删掉了。在曾指向它的那个访谈任务里，三次运行在没有它时也都读了 `CLAUDE.md` 并用上了其中的答案。
- 其余路线指引全部去掉：0.87 对 0.83，在运行前定好的范围内，所以不再删。去掉后，有一个访谈任务的三次运行都一次抛出三个问题。
- v0.1.1 里插件没帮上的两个 `goal-brief` 任务，从 0.20 到 1.00（文案），从 0.60 到 0.93（兼容性）。技能的描述、步骤和示例同时改了，兼容性任务的评分标准也改了，所以不能归功于某一处修改。

也有不利的结果：18 个任务中有 6 个任务里去掉路线指引的一组得分更高，一个新任务里技能没有每次都被调用。评分的是模型而不是负责这项工作的人。这些都写在结果文件里。

## 安装

Claude Code

```bash
claude plugin marketplace add frde4c/taste-engineering
claude plugin install taste-engineering@taste-engineering
```

- 在会话里： `/plugin install taste-engineering --marketplace frde4c/taste-engineering`

Codex

```bash
codex plugin marketplace add frde4c/taste-engineering
codex plugin add taste-engineering@taste-engineering
```

## 第一次用

1. 在你自己的仓库里打开一个会话。
2. 说 `就这个仓库里你该怎么和我合作，采访我一下。` 你会得到写着你答案的 `TASTE.md`，以及给 `AGENTS.md` / `CLAUDE.md` 的一行指针，加入前会先给你看。
3. 问 `在这个仓库里，代理绝对不能做什么？` 你同意的围栏写进同一个 `TASTE.md`，每一行都附上挡住它的检查。
4. 之后照常交代工作。说 `把这个当作 goal 跑` 或 `把这个记下来`，另外两个技能就会用上。

不要复制本仓库的 `TASTE.md`。那是作者的答案，不是你的。

## 贡献

比起增加问题，我们更欢迎**你的回答**。把你的回答放进 `docs/answers/`，大家一起看看哪些问题真的能在岔路口把人分开。

## Source Notes

这不是新理论，而是把已有的想法汇在一起、经过实际运行的一个立场。我们重述了这些想法，没有照搬原文。

- Birgitta Böckeler，[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)（martinfowler.com，2026-04）。在智能体行动前引导的控制（guides）与行动后检查的控制（sensors）之分，以及只有其一时留下的空缺。"增加目标与检查"来自这里。该文建议问题反复出现时加强控制，并未讨论模型变强时如何削减；削减这一部分是我们补充的。
- Jaya Simha Reddy Nandyala、Prabina Pani，[Engineering the harness](https://thoughtworks.com/insights/blog/architecture/engineering-the-harness-a-practical-pattern-for-reliable-coding-agents)（Thoughtworks，2026-09）。每条规则都应对应真实需要（过去的失败、安全要求）；警惕规则膨胀；模型变强后修剪过时的约束；把反复被无视的文字规则改为机械强制；人工关卡只留给不可撤回、波及面大的决定。削减与围栏和这篇文章方向一致。我们补充的是引出品味的问题、Goal 与 Drive 的区分，以及衡量删除效果的方法。
- Nenad Tomašev、Matija Franklin、Simon Osindero，[Intelligent AI Delegation](https://arxiv.org/abs/2602.11865)（arXiv，2026-02）。委托不是拆分任务，而是转移权限、责任与问责，需要清晰的角色与边界、清晰的意图以及建立信任的机制。
- Rich Sutton，[The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)（2019）。人为内置的知识短期有效，最终会输给利用计算与学习的通用方法。这是"路线指引会贬值"的依据。
- [任务式指挥（mission-type tactics）](https://en.wikipedia.org/wiki/Mission-type_tactics)与指挥官意图（commander's intent）。交出去的是意图和约束，而不是方法；责任仍留在委托的一方。
- [garrytan/gstack](https://github.com/garrytan/gstack) 的 "We delete what loses"。赢不了的技能就删掉的态度。

## License

[MIT](LICENSE)
