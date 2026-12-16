# パッケージ検証記録

Issue #31 の検証結果。再現手順は `scripts/verify-package.py`。

## 構文・内部参照

実行（リポジトリルート）:

```bash
python3 scripts/verify-package.py
```

結果（Asia/Tokyo 2026-12-16）:

| 項目 | 結果 |
| --- | --- |
| `plugin.json`（Agent Plugins 1.0.0 スキーマ） | PASS |
| `skills/*/SKILL.md` frontmatter（39件、name とディレクトリ一致） | PASS |
| jr-mode の `disable-model-invocation: true` | PASS |
| `agents/*.md` frontmatter（3件） | PASS |
| Playbooks（4件）の存在 | PASS |
| Skill / Agent / Playbook / references の相対リンク（67件） | PASS（欠落0） |

## ローカル配布レイアウト

Cursor のローカルプラグイン配置に合わせ、リポジトリ内容を `~/.cursor/plugins/local/jrstack` へコピーし、次を確認した。

| 項目 | 結果 |
| --- | --- |
| `plugin.json` が配布ルート直下にある | PASS |
| `skills/jr-mode` を含む Skill 39件 | PASS |
| `agents/*.md` 3件 | PASS |

## 対応クライアント上の代表ケース

| ケース | 結果 | 理由 |
| --- | --- | --- |
| インストール後に Skills が一覧できる | 未確認 | この検証環境に Cursor UI / `cursor-agent` が無く、プラグイン読み込み後の UI・CLI 応答を観測できない |
| jr-mode の明示起動 | 未確認 | 同上。frontmatter 上は明示起動のみ（`disable-model-invocation: true`） |
| jr-mode から Principles / Playbooks / 他 Skill の参照 | 構文上 PASS | 相対パス解決はスクリプトで確認。実行時の読み込みは未確認 |
| 委任（`agents/` のパス参照） | 構文上 PASS | 役割ファイルとリンクは確認。ホストへの委任先登録は初期対象外 |
| Claude Code | 対象外 | [ホスト選定](host-selection.md) どおり後続 |

## 確認できた対応範囲

- 配布形式: Agent Plugins 1.0.0（ルート `plugin.json` + `skills/`）
- ポータブル成分: Skills（jr-mode・Principles・個別 Skills・Playbooks を含む）
- 同梱だが非ポータブル: `agents/`（パス参照用の役割定義）
- インストール手順の文書化対象: Cursor のローカルプラグイン配置（下記 README）
- 未確認: 実クライアント上の起動・一覧・委任の挙動
