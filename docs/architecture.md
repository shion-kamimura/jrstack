# アーキテクチャ

pstackと同様に、中心となるSkillが作業に応じて原則と手順を読み込む構成を採用する。

## 現在の構成

```text
plugin.json          # Agent Plugins マニフェスト
skills/
  jr-mode/
    SKILL.md
    playbooks/
  principle-*/SKILL.md
  how/SKILL.md
  why/SKILL.md
  teach/SKILL.md
  ...
  typescript-best-practices/
    SKILL.md
    references/patterns.md
agents/
  jr-agent.md
  investigator.md
  critic.md
docs/
LICENSES/
```

[jr-mode](../skills/jr-mode/SKILL.md)、24 Principles、14の個別作業向けSkills、初期Playbooks、委任先3役割を実装済み。全一覧は[README](../README.md)を参照。

## 構成要素の責務

| 構成要素 | 責務 |
| --- | --- |
| jr-mode | 原則・手順の選択、自律性、学習介入、委任 |
| Principles | 開発作業に共通する品質基準 |
| Skills | 調査、説明、設計、検証など個別の作業 |
| Playbooks | 作業種別ごとの手順 |
| Agents | 委任先の役割、権限、返却形式、親の検証 |

必要な情報を段階的に読み込む。学習支援の指示はPrinciplesに混ぜない。Hooksは必要性が明らかになってから検討する。独自ランタイム、MCP、データベース、モード切り替え機構は初期要件としない。

## Playbooksの選択

[jr-mode](../skills/jr-mode/SKILL.md) は現在の工程に合う機能追加・不具合修正・性能課題・Hillclimbの手順を読む。Playbooksは作業順序と完了条件を定め、個別の調査・設計・計測には関連Skillを参照する。該当するPlaybookがない場合、既存の開発手順と原則・Skillsで進める。

## 委任先の選択

親は作業に応じて [jr-agent](../agents/jr-agent.md)、[investigator](../agents/investigator.md)、[critic](../agents/critic.md) を選ぶ。詳細は[jr-modeの委任](../skills/jr-mode/SKILL.md#委任)と[Agentsの出典](agents-sources.md)を参照。役割定義はパッケージに同梱しパス参照する。ホストへの委任先登録が必要ならクライアント拡張で足す。

## 配布形式

[Agent Plugins](https://agent-plugins.org/) の `plugin.json` で配布する。選定理由は [ホスト選定](host-selection.md)、検証結果は [verification](verification.md) を参照。Claude Code には同じリポジトリルートを `.claude-plugin/marketplace.json` で公開する（#45）。
