# 初期対応ホストの選定

Issue #30 の比較記録と選定結果。人間の承認済み。

## 比較観点

| 観点 | 意味 |
| --- | --- |
| 配布 | インストール単位としてまとめて渡せるか |
| 明示起動 | jr-mode を人間が明示したときだけ起動できるか |
| 同梱ファイル参照 | Skill・Playbook・Agent 間の相対パス参照が使えるか |
| 委任 | サブエージェント役割を同梱し、親から委任できるか |

## 候補

ロードマップの調査対象と、現在のリポジトリ構成（`skills/`・`agents/`）に合うものを候補とする。独自ランタイムや MCP 専用ホストは初期要件外とする。

### Agent Plugins（オープン標準）

- マニフェスト: リポジトリ直下の `plugin.json`（`$schema` 必須）
- 同梱（ポータブル）: `skills/`。`mcp.json` は任意。Agents は v1 のポータブル成分ではない
- 明示起動: Skill frontmatter の `disable-model-invocation: true` を、対応クライアントが解釈する。jr-mode は既にこの設定
- 委任: 役割定義は `agents/*.md` として同梱し、親 Skill から相対パスで参照する。ホストへの委任先「登録」はクライアント拡張であり、初期は必須としない
- 配布: Agent Plugins 対応クライアント（Cursor、Grok Bot、VS Code、GitHub Copilot 等）が同じパッケージを読める
- 制約: v1 でポータブルなのは Skills と MCP。hooks・commands・agents のホスト登録は各クライアントの拡張領域

### Cursor Plugins

- マニフェスト: `.cursor-plugin/plugin.json`
- 同梱: `skills/`、`agents/` をマニフェストで明示できる（[pstack](https://github.com/cursor/plugins/tree/main/pstack) と同型）
- 明示起動・同梱参照: 現行構成と整合する
- 委任: `agents/*.md` をホストの委任先として登録できる
- 制約: Cursor 固有形式。他クライアントへのそのままの配布は標準の対象外

### Claude Code Plugins

- マニフェスト: `.claude-plugin/plugin.json`
- 同梱・明示起動・委任: Skills／Agents を同梱できる。`disable-model-invocation` もサポート
- 制約: Agent Plugins とは別形式。対応は後続 Issue とする

### 見送り（初期）

| 候補 | 理由 |
| --- | --- |
| 手動コピーのみ（マニフェストなし） | 配布単位とバージョンが曖昧になり、#31 の再現可能な検証が難しい |
| Cursor Plugins のみ | 複数の対応クライアントへ最初から届かない |
| Claude Code 同時対応 | 形式が異なり、初期範囲を広げる。後で足す |

## 比較結果

| 観点 | Agent Plugins | Cursor Plugins | Claude Code |
| --- | --- | --- | --- |
| 配布 | 対応クライアント間で同一パッケージ | Cursor 向け | Claude Code 向け |
| 明示起動 | frontmatter を対応クライアントが解釈 | 対応 | 対応 |
| 同梱ファイル参照 | 現行の `skills/`・相対パスを維持 | 同左 | 同左（コマンド接頭辞に注意） |
| 委任 | 役割 Markdown の同梱とパス参照。登録は拡張 | ホスト登録まで一括しやすい | ホスト登録まで一括しやすい |
| 既存資産との整合 | `skills/` 配置が標準の固定位置と一致 | pstack と同型 | 間接的 |
| リポジトリ変更量 | ルート `plugin.json` の追加が中心 | `.cursor-plugin/` 追加 | `.claude-plugin/` 追加と文書更新 |

## 選定結果

**配布形式は Agent Plugins とする。Claude Code 対応は後続とする。**

理由:

1. ルート `plugin.json` と `skills/` で、対応クライアントに最初から Skills を届けられる。
2. 現行の `skills/`・Playbooks・`disable-model-invocation` をほぼそのまま使える。
3. 委任先は `agents/` の Markdown を同梱し、jr-mode からパス参照する。ホスト固有の委任先登録が必要になったらクライアント拡張で足す。
4. Claude Code は形式が異なるため、初期範囲に含めない。

## 配布構成

```text
plugin.json      # Agent Plugins マニフェスト
skills/          # 既存（jr-mode・Principles・個別 Skills・Playbooks）
agents/          # 既存（役割定義。ポータブル成分ではなく同梱ファイル）
```

`plugin.json` の内容:

- `$schema`: `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`
- `name`: `jrstack`
- `version` / `description` / `author` / `license` / `repository` / `keywords`

インストール手順の確定、対応クライアント上の起動検証、README への手順反映は #31 で行う。

## 追記: Claude Code 対応（#45）

利用側リポジトリを複数環境（PC・タブレット・クラウドセッション）から開発する用途で、Claude Code 対応を追加した。

- `.claude-plugin/marketplace.json` を追加し、リポジトリルート（`source: "./"`）を `jrstack` プラグインとして公開する。
- `.claude-plugin/plugin.json` は置かず、marketplace エントリに `strict: false` でマニフェスト情報を持たせる。Claude Code は既定の `skills/`・`agents/` を自動検出するため、既存構成を変えずに済む。
- `plugin.json`（Agent Plugins）は変更しない。`name`・`version`・`description`・`license` は両方で揃え、`scripts/verify-package.py` で一致を検証する。
- 利用側は `.claude/settings.json` の `extraKnownMarketplaces` と `enabledPlugins` で有効化する。

`.claude-plugin/plugin.json` を追加する案は、マニフェストが2つになり二重管理になるため見送った。
