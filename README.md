# Econometric Research Workflow

一个面向 Codex 的可复用计量研究工作流 Skill，用于组织可审计的面板数据、DID、交错 DID、IV、机制分析、稳健性分析和有限规格探索。

它把“研究设计—数据治理—候选注册—估计—诊断—人工审核—报告复现”连接起来，同时保留探索性分析与正式因果结论之间的边界。

## 适用场景

当研究需要下列一种或多种能力时，可以使用本 Skill：

- 审计已有研究项目、数据来源、代码、结果和覆盖风险；
- 冻结研究问题、估计对象、样本、处理、结果变量和识别假设；
- 在预先登记的有限空间内探索控制变量、IV、机制变量、滞后项、事件窗口或估计器组合；
- 组织 DID、交错 DID、连续处理强度、IV 和外部机制结果链；
- 记录每一个成功、失败、不显著、不支持或因数据缺失而未估计的规格；
- 生成带有数据版本、软件版本、估计器、诊断和限制说明的可复现报告。

本 Skill 是工作流和治理层，不是数据下载器、自动化显著性搜索器或某个具体项目的研究设计。具体项目的变量、路径、估计对象、估计器和阶段门应放在项目适配器及其权威研究合同中。

## 核心研究边界

本 Skill 不把“找到一组显著结果”作为停止条件，也不允许根据 p 值自动选择或晋升控制变量、IV、机制、样本、变换、滞后、事件窗口或估计器。

- 所有规格必须在运行前登记，并保存完整结果，包括不显著和失败结果；
- 平行趋势和 placebo 通常关注“不拒绝无效假设”，这不等于证明平行趋势成立；
- 稳健性需要综合比较方向、大小、区间、支持、重叠和识别假设，而不是要求所有 p 值都小于 0.05；
- IV 的统计相关性不等于排除限制成立，正式 IV 使用必须经过项目规定的人工审核门；
- 机制变量必须位于结果指数之外，并满足时间顺序和可解释的外部结果链；
- 探索性 `full-chain` 标记不能自动升级为正式因果结论；
- 数据、估计器或审批门缺失时，应记录阻塞原因并停止相应分支。

## 工作模式

根据任务选择最小必要模式：

| 模式 | 用途 |
| --- | --- |
| `audit` | 只读盘点项目、数据、代码、依赖、结果、合同和覆盖/覆盖风险 |
| `contract` | 冻结或审查研究问题、estimand、样本、处理、变量角色、估计器和阶段门 |
| `stage` | 暂存、清洗和验证候选数据，不直接写入权威主面板 |
| `explore` | 在有限且已登记的规格空间内运行探索性组合 |
| `review` | 审查识别、支持、预趋势、弱 IV、直接渠道、机制、稳健性和多重检验 |
| `report` | 生成带溯源、搜索分母、失败记录和限制说明的探索性或确认性报告 |

推荐顺序为：`audit → contract → stage → explore → review → report`。不需要执行估计时，不要进入 `explore`；不具备识别和阶段门证据时，不要把探索结果写成正式因果结论。

## 目录结构

```text
econometric-research-workflow/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── identification-gates.md
│   ├── project-adapter.md
│   ├── protocol-schema.md
│   ├── results-schema.md
│   └── specification-search.md
└── scripts/
    ├── audit_project.py
    ├── generate_specifications.py
    ├── validate_config.py
    └── validate_result_registry.py
```

## 安装和调用

### 作为全局 Skill 使用

1. 克隆本仓库：

   ```bash
   git clone https://github.com/YinsuWang/econometric-research-workflow-skill.git
   ```

2. 将克隆得到的仓库目录放入 Codex 的 Skill 目录，并命名为 `econometric-research-workflow`。常见目录形式为：

   ```text
   <Codex skills directory>/econometric-research-workflow/
   ```

3. 重新打开 Codex，然后显式调用：

   ```text
   使用 $econometric-research-workflow 审计这个计量研究项目。
   ```

如果所在环境提供 Skill 安装器，也可以直接使用该 GitHub 仓库作为安装来源。不同 Codex 部署的 Skill 目录位置可能不同，应以本机配置为准。

### 作为项目内 Skill 使用

也可以把整个目录放入目标项目，例如：

```text
my-study/
└── skills/
    └── econometric-research-workflow/
```

然后在项目的 `AGENTS.md` 或其他权威入口中登记：

- 何时读取本 Skill；
- 项目适配器的位置；
- 哪些研究合同、冻结数据和阶段门具有更高优先级；
- 哪些操作需要用户或项目负责人批准。

不要把本仓库中的 BRI-EP 特定适配器、数据或结果复制到其他项目；每个项目都应新建自己的适配器。

## 项目适配器

适配器是通用 Skill 与具体项目之间的路由层，至少应登记：

- 项目名称、研究问题、分析单位和时间范围；
- 结果变量、处理变量、候选控制变量、IV 和机制变量的角色；
- 数据原始目录、派生目录、元数据目录和版本规则；
- 主 estimand、比较组、估计器、固定效应和聚类方式；
- 候选规格空间、计算预算和结果注册表位置；
- 权威研究合同、样本冻结文件和阶段门入口。

适配器只能提供路由和项目参数，不能覆盖项目的冻结数据、权威合同、识别判断或阶段门。详细字段约定见 [`references/project-adapter.md`](references/project-adapter.md) 和 [`references/protocol-schema.md`](references/protocol-schema.md)。

## 辅助脚本

脚本只使用 Python 标准库，负责确定性辅助工作，不替代研究者对识别和结果的判断。

```bash
# 只读盘点一个研究项目
python scripts/audit_project.py path/to/project --output audit.json --hash

# 校验项目适配器
python scripts/validate_config.py path/to/project/research_config/study_adapter.json

# 根据适配器生成确定性的规格 JSONL
python scripts/generate_specifications.py \
  path/to/project/research_config/study_adapter.json \
  outputs/specifications.jsonl \
  --max-specs 200

# 校验结果注册表
python scripts/validate_result_registry.py outputs/results.jsonl
```

Windows PowerShell 可将多行命令写成一行，或使用反引号进行换行。脚本的完整参数可通过 `--help` 查看。

## 结果注册和报告要求

每条规格应有稳定的规格 ID，并在运行前登记至少以下信息：

- 结果、处理、控制、IV、机制、样本和变换；
- estimand、估计器、固定效应、比较组和聚类方式；
- 数据版本、代码版本、软件和包版本；
- 随机种子、bootstrap 或重抽样设定；
- 预先定义的诊断、支持条件和失败处理规则。

结果记录应保留估计成功、估计失败、不显著、符号冲突、支持不足、缺失和被识别门拒绝的规格。报告应说明搜索空间分母、排除原因、多个比较处理、有效样本、支持范围、识别假设和未解决限制。

具体字段请参阅 [`references/results-schema.md`](references/results-schema.md)；有限搜索和停止规则请参阅 [`references/specification-search.md`](references/specification-search.md)；DID、IV、机制、控制和报告放行规则请参阅 [`references/identification-gates.md`](references/identification-gates.md)。

## 当前能力边界

本仓库提供：

- Codex Skill 入口和调用元数据；
- 项目审计、适配器校验、有限规格生成和结果注册表校验；
- DID/IV/机制识别门、数据治理和可复现报告的通用规则。

本仓库目前不内置：

- 具体项目数据或受许可限制的原始数据；
- 通用 Stata 估计 wrapper；
- SQLite/Parquet 结果后端；
- 自动数据下载、API 凭据管理或云端运行服务。

因此，完整估计仍需要目标项目自己的数据、代码、Python 环境、Stata 及相应社区命令，并且必须遵循目标项目的研究合同和审批规则。

## 版本和贡献

当前仓库是可复用计量研究工作流的初版。扩展时应优先增加可验证、可迁移的规则或脚本，避免把单个项目的变量名称、数据路径、一次性失败经验或显著性结果硬编码到通用 Skill 中。

任何新增自动化都应保留有限搜索空间、完整结果注册、识别门和人工审核边界。
