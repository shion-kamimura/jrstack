# アーキテクチャ

pstackと同様に、中心となるSkillが作業に応じて原則と手順を読み込む構成を採用する。

## 現在の構成

```text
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
docs/
LICENSES/
```

[jr-mode](../skills/jr-mode/SKILL.md)、24 Principles、14の個別作業向けSkillsを実装済み。全一覧は[README](../README.md)を参照。

## 予定する構成

```text
skills/
  jr-mode/
    SKILL.md
    playbooks/
  principle-*/
  その他のSkills/
agents/
```

| 構成要素 | 責務 |
| --- | --- |
| jr-mode | 原則・手順の選択、自律性、学習介入、委任 |
| Principles | 開発作業に共通する品質基準 |
| Skills | 調査、説明、設計、検証など個別の作業 |
| Playbooks | 作業種別ごとの手順 |
| Agents | 委任先の役割と必要な指示 |

必要な情報を段階的に読み込む。学習支援の指示はPrinciplesに混ぜない。Hooksは必要性が明らかになってから検討する。独自ランタイム、MCP、データベース、モード切り替え機構は初期要件としない。

## Playbooksの選択

[jr-mode](../skills/jr-mode/SKILL.md) は現在の工程に合う機能追加・不具合修正・性能課題・Hillclimbの手順を読む。Playbooksは作業順序と完了条件を定め、個別の調査・設計・計測には関連Skillを参照する。該当するPlaybookがない場合、既存の開発手順と原則・Skillsで進める。

## 未解消の依存関係

サブエージェント定義、対応ホスト、マニフェスト、実際の呼び出し方法は未確定。
