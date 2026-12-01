# investing-skill

美股投资实战知识库 Agent Skill，覆盖 `P001`–`P298` 及日更盘评共 **314** 期体系化提炼文档（28 篇专题 + 1 篇全量单期索引），内置零依赖章节级精确检索引擎。

## 安装与升级

### 方式一：通过 `npx skills`（推荐，支持 Antigravity / Claude Code / Cursor / Codex）

```bash
# 全局安装
npx skills add metaif/investing-skill -g

# 检查更新与一键升级
npx skills check
npx skills update
```

### 方式二：Claude Code 原生插件市场

```text
/plugin marketplace add metaif/investing-skill
/plugin install investing-skill@investing-skill
```

## 目录结构

```text
├── .claude-plugin/marketplace.json
├── CHANGELOG.md
├── README.md
└── skills/
    └── investing-skill/
        ├── SKILL.md                  # 6步决策树、跨年份消歧表、主题路由与溯源规则
        ├── scripts/search_kb.py      # 零依赖检索引擎（同义词/代码/期数/精确行号）
        └── references/               # kb_index.json + 29 篇全量知识库文档
```

## 免责声明

本仓库内容为公开投研笔记的结构化学习整理，仅供个人学习与体系研究参考，不构成任何具体证券买卖或投资建议。
