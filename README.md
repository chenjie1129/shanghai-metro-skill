# Shanghai Metro Skill · 上海轨道交通出行规划

面向 **Personal Agent / AI Agent** 的可复用技能（Skill）：让 Agent 获得「上海轨道交通出行规划」能力——规划线路、计算票价、比较票种、提醒换乘与机场/火车站接驳。票价规则以 **2026-12-01 起实施的上海申通地铁新票价**为基准。

> ⚠️ 这不是一个 App，而是一份「**给 Agent 的操作手册 + 参考数据 + 可执行工具**」的组合包。任何支持 Skill 机制的 Personal Agent（DeepSeek Harness、Claude Code、OpenCode、Codex 等）加载后，即可按规则回答上海地铁出行问题。

---

## Personal Agent 如何「学习」这个 Skill

一个 Skill = 可插拔的「**知识 + 行为程序**」。Agent 的学习过程分四步，分别对应本仓库的四个组成部分：

### ① 发现（Discovery）—— 靠 frontmatter 路由

Agent 启动时扫描技能目录，读取 `SKILL.md` 顶部的 YAML frontmatter：

```yaml
name: shanghai-metro
description: 上海轨道交通出行规划助手。用于帮用户规划……触发词：上海地铁、坐地铁、怎么去、路线规划、换乘、票价、多少钱、一日票、计次票、虹桥机场、浦东机场、迪士尼……
```

`description` 里的**触发词就是路由规则**：用户提问一旦命中（「从人民广场到迪士尼怎么坐」「票价多少钱」），Agent 的技能路由器就会激活本 skill。
👉 **想让 Agent 触发更准，就调 `description` 里的触发词。**

### ② 加载主指令（Load）—— `SKILL.md` 就是「行为程序」

Agent 读到 `SKILL.md` 正文后获得四样东西：

- **何时用**（§1 使用时机）
- **SOP 六步**（§8：明确起讫 → 定位站点 → 算线路换乘 → 算票价 → 选票种 → 补风险提示）
- **边界**（§9：只做轨交、不编造数据、排除磁浮/金山铁路/市域线）
- **降级预案**（§8.1：查不到时「换源 → 拓扑拼接 → 区间估算 → 回问消歧 → 诚实兜底」）

### ③ 按需取数据/工具（Lazy-load）

| 文件 | 角色 | Agent 何时用 |
|:--|:--|:--|
| `references/line-network.md` | 线路网络快照 | 需要线路走向/终点站/枢纽接驳时**查阅** |
| `scripts/fare.py` | 单程票价计算器 | 拿到里程后**执行**：`python3 scripts/fare.py 14.5` |

「主指令常驻 + 资料/脚本按需加载」的结构，让 Agent 不浪费上下文，只在真正需要时才取用。

### ④ 执行与自我约束（Execute + Guardrails）

Agent 按 SOP 执行时遵守三条硬约束：

1. **易变数据必须核实**：站名 / 里程 / 首末班 → 官方工具或联网搜索，不凭训练记忆。
2. **查不到就降级 + 标注**：按 §8.1 降级，并用 `✅ 官方确认 / ⚠️ 估算 / ❓ 未确认` 三档标注确定性。
3. **确定性规则用脚本算**：票价用 `fare.py` 按里程算，不口算、不拍脑袋。

---

## 目录结构

```
shanghai-metro-skill/
├── SKILL.md                    # 主指令：SOP、票价规则、票种、换乘、边界、降级预案
├── README.md                   # 本文件（Personal Agent 学习指南）
├── references/
│   └── line-network.md         # 线路网络快照（1–18号线+浦江线+市域线、枢纽接驳）
└── scripts/
    └── fare.py                 # 单程票价计算器（2026-12-01 新计价规则）
```

---

## 安装到你的 Personal Agent

**通用做法**：把整个 `shanghai-metro-skill/` 目录拷进 Agent 的技能目录，重启 Agent 即生效。

| Agent | 技能目录 |
|:--|:--|
| DeepSeek Harness (DSH) | `~/.agents/skills/shanghai-metro/` |
| Claude Code | `~/.claude/skills/shanghai-metro/`（或项目内 `.claude/skills/`） |
| OpenCode | `~/.config/opencode/skills/shanghai-metro/` |
| Codex | `~/.codex/skills/shanghai-metro/`（按 Codex 规范微调 frontmatter） |

> 各平台 Skill 规范大同小异，核心是 `SKILL.md` 的 `name` + `description` frontmatter。若目标平台要求额外字段（如 `allowed-tools`、`model`、`metadata` 等），在 frontmatter 里按该平台规范补齐即可，**正文无需改动**。

---

## 快速示例

问：「我现在在三门路，需要到汶水路」

Agent 加载本 skill 后输出：

- **线路**：三门路 →10号线(往航中路方向)→ 海伦路 →换4号线→ 上海火车站 →虚拟换乘1号线→ 汶水路
- **里程/票价**：约 14.5 km → **6 元**（12-01 起新价）
- **票种**：单程票 / 扫码即可，无需一日票或计次票
- **提醒**：上海火车站为虚拟换乘（出闸再进）；新票价 12-01 生效，之前仍为旧价

---

## 数据来源与时效

- **规则基准**：上海申通地铁官方公告（2026-11-23 发布，2026-12-01 实施）
- **官方查询**：service.shmetro.com（路径/票价/时刻/实时运营）
- **易变数据**（站名、线路终点、里程、首末班）以官方或联网为准；本仓库只保证**规则**准确。

## License

[MIT](./LICENSE)
