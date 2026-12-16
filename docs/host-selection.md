# 初期対応ホストの選定

Issue #30 の比較記録。配布物のマニフェストは、この文書の選定結果と人間の承認に基づいて追加する。

## 比較観点

| 観点 | 意味 |
| --- | --- |
| 配布 | インストール単位としてまとめて渡せるか |
| 明示起動 | jr-mode を人間が明示したときだけ起動できるか |
| 同梱ファイル参照 | Skill・Playbook・Agent 間の相対パス参照が使えるか |
| 委任 | サブエージェント役割を同梱し、親から委任できるか |

## 候補

ロードマップの調査対象と、現在のリポジトリ構成（`skills/`・`agents/`）に合うものを候補とする。独自ランタイムや MCP 専用ホストは初期要件外とする。

### Cursor Plugins

- マニフェスト: `.cursor-plugin/plugin.json`（単一プラグイン構成ではリポジトリ直下）
- 同梱: `skills/`、`agents/` をマニフェストで明示できる（[pstack](https://github.com/cursor/plugins/tree/main/pstack) と同型）
- 明示起動: Skill frontmatter の `disable-model-invocation: true` により、モデルの自動起動を抑止できる。jr-mode は既にこの設定
- 委任: `agents/*.md` をプラグインとして登録し、親 Skill から役割定義を参照できる
- 配布: Git リポジトリからのローカル／マーケットプレイス導入。単一プラグインなら `marketplace.json` は不要
- 制約: Cursor 固有の hooks・commands・rules は初期に必須ではない。Marketplace 公開は別工程

### Claude Code Plugins

- マニフェスト: `.claude-plugin/plugin.json`
- 同梱: 既定で `skills/`・`agents/` をスキャン。Skill は `/<plugin>:<skill>` で起動
- 明示起動: 同じく `disable-model-invocation: true` をサポート
- 委任: `agents/` のサブエージェント定義を同梱できる
- 配布: `--plugin-dir` での一時読み込み、または marketplace 経由のインストール
- 制約: プラグイン名が Skill／Agent のコマンド名に接頭辞として付く。Cursor 向け参考実装（pstack）との対応は間接的

### 見送り（初期）

| 候補 | 理由 |
| --- | --- |
| Agent Plugins（オープン標準のみ） | Skills／MCP 中心で、jrstack が必要とする Agents 同梱が Cursor Plugins ほど明確でない |
| 手動コピーのみ（マニフェストなし） | 配布単位とバージョンが曖昧になり、#31 の再現可能な検証が難しい |

## 比較結果

| 観点 | Cursor | Claude Code |
| --- | --- | --- |
| 配布 | 単一リポジトリ直下の `.cursor-plugin/plugin.json` で足りる | `.claude-plugin/plugin.json` で足りる |
| 明示起動 | `disable-model-invocation` 対応。現行 frontmatter をそのまま使える | 同左 |
| 同梱ファイル参照 | 現行の相対パス構成（`skills/`・`agents/`・Playbooks）を維持できる | 同左。コマンド名にプラグイン接頭辞が付く点だけ注意 |
| 委任 | pstack と同様に `agents/` をマニフェスト登録できる | `agents/` を同梱できる。登録名の接頭辞はホスト側仕様に従う |
| 既存資産との整合 | 設計の直接参照が pstack（Cursor プラグイン） | 学習支援調査の対象だが、配布構成の直接ひな型ではない |
| リポジトリ変更量 | マニフェスト追加が中心 | マニフェスト追加が中心。呼び出し表記の文書更新が追加で必要 |

## 推奨

**初期対応ホストは Cursor Plugins とする。**

理由:

1. jrstack の構成と指示は pstack を直接の参考にしており、Cursor の単一プラグイン配置と一致する。
2. 現行の `skills/`・`agents/`・`disable-model-invocation` をほぼそのまま配布物にできる。
3. 作者の日常開発環境での利用（ビジョンの前提）と、後続の #31 実行検証を一本化しやすい。

Claude Code は第二候補とし、Cursor 向けパッケージと実行検証のあと、必要なら別 Issue で対応する。両ホスト同時対応は初期範囲に含めない。

## 承認後に用意する配布構成（Cursor）

選定が承認されたら、次をリポジトリ直下に追加する。

```text
.cursor-plugin/
  plugin.json
skills/          # 既存
agents/          # 既存
```

`plugin.json` の想定内容:

- `name`: `jrstack`
- `skills`: `./skills/`
- `agents`: `./agents/`
- `version` / `description` / `author` / `license` / `repository`

インストール手順の確定と README 反映は #31 で行う。この Issue ではパッケージの内容と配置の確認までとする。
