# アーキテクチャ

## 論理構成

```
        ┌──────────────────────────── cli ────────────────────────────┐
        │                                                             │
   orchestration  ──►  agents  ──►  models (LLMProvider)              │
        │                 │                                           │
        │                 ├──►  retrieval ──► knowledge ──► storage   │
        │                 │                                           │
        └────────────►  experiments (ExperimentRunner)                │
                           ├─ gromacs (adapter, 将来)                  │
                           └─ analysis (将来)                          │
                      core (共有型)  ◄── すべての層が依存可
```

## 層の責務

| 層 | 責務 | 状態 |
|----|------|------|
| core | 共有型・列挙 | 実装済み(最小) |
| models | `LLMProvider` Protocol、Request/Response | インターフェースのみ |
| experiments | `ExperimentPlan`/`RunResult`/`ExperimentRunner` | インターフェースのみ |
| knowledge | 論文・概念・Wikiの構造化と保存 | プレースホルダ |
| retrieval | 出典付き検索 | プレースホルダ |
| agents | 提案を生成する役割別エージェント | プレースホルダ |
| orchestration | ワークフローの実行・承認ゲート | プレースホルダ |
| storage | ファイル/メタデータの永続化 | プレースホルダ |
| cli | 利用者向けコマンド | `validate-plan` |

## 依存規則
- 依存は上から下へ。`core` は他層をimportしない。
- 外部サービスはProtocolの背後に置く(OpenRouter等は `models` の実装の一つ)。
- 実験実行は常に承認ゲートを通る(`approval.required` は `true` 固定)。

## データと出典
- 保存形式はMarkdown/JSON/YAML/CSV。スキーマは `schemas/`。
- 主張は `kind`(`literature_fact` / `ai_hypothesis`)と根拠(`paper_id` + 位置)を持つ。文献の事実には根拠が必須。
