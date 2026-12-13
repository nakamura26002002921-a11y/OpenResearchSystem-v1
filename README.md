# OpenResearchSystem

科学研究のプロセスを支援・自動化する、オープンで拡張可能な研究基盤です。ベンダー非依存(特定のAIサービスに依存しない)、研究データ非依存(Markdown/JSON/YAML/CSV)、根拠の追跡(provenance)、安全性(人間の承認)を設計の柱にしています。

## 現在の実装状況(Phase 0: 基盤)

実装済み:
- src layoutのPythonパッケージ `openresearch`
- CLI: `openresearch --help`, `openresearch validate-plan <file>`
- JSON Schema(Draft 2020-12): paper / experiment-plan / experiment-result
- `LLMProvider` Protocol、`ModelRequest`、`ModelResponse`(通信は未実装)
- `ExperimentPlan`、`ExperimentRunResult`、`ExperimentRunner` Protocol(GROMACS実行は未実装)
- pytestテスト(ネットワーク不要)

未実装(将来フェーズ): PDF解析、OCR、RAG、ベクトルDB、Knowledge Graph、GraphRAG、OpenRouter/OpenAI等の実通信、GROMACS実行、Docker、自律実験実行、自己改変。

## ディレクトリ構造

```
OpenResearchSystem/
├── AGENTS.md            # エージェント共通の開発ルール
├── configs/             # models / agents / experiments (YAML、秘密情報なし)
├── knowledge/           # papers, concepts, experiments, wiki
├── docs/                # architecture, roadmap, decisions/
├── schemas/             # JSON Schema (Draft 2020-12)
├── examples/            # 実験計画の例
├── src/openresearch/    # core, models, experiments, knowledge, retrieval, agents, orchestration, storage
├── workflows/  scripts/  tests/
```

## 開発環境

Ubuntu 22.04 LTS / Python 3.10以上 / uv / Git / pytest / Ruff / Mypy。

## インストール

```bash
./scripts/bootstrap-ubuntu.sh      # git, uv, 依存関係(内容を確認してから実行)
# または手動:
uv sync
```

## 使い方

```bash
uv run openresearch --help
uv run openresearch validate-plan examples/experiment-plan.example.json
```

終了コード: `0` 正常 / `1` スキーマ違反 / `2` ファイル不存在・不正JSONなど。

注意: スキーマはリポジトリの `schemas/` から読み込みます(`uv sync` による編集可能インストールが前提。別の場所を使う場合は環境変数 `OPENRESEARCH_SCHEMA_DIR`)。

## テスト

```bash
uv run pytest
uv run ruff check .
uv run mypy
```

## OpenCodeとOpenRouterの位置付け

- OpenCode: 開発用のコーディングエージェント。システムの中核ではなく、`AGENTS.md` と `opencode.json` で共通ルールを読むだけです。
- OpenRouter: 交換可能なLLM接続先の一つ。将来 `LLMProvider` の実装の一つとして追加し、OpenAI/Anthropic/ローカルLLMにも切り替え可能にします。
- APIキーはリポジトリに含めません(`.env` はGit管理外、`.env.example` は空の項目のみ)。

## データ管理方針

- 研究知識は Markdown / JSON / JSON Schema / YAML / CSV で保存。
- 論文・主張には出典を関連付け、文献の事実とAI生成仮説を区別。
- 大容量データ(軌跡ファイル等)はGit管理しない。実験結果・入力は上書きしない。
- 実験の実行には人間の明示的承認が必要。

## 今後の開発計画

`docs/development-roadmap.md` を参照。
