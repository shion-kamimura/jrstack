# 構成案（暫定）

pstackの構造とエンジニアリング思想を参考に、ジュニアエンジニア向けに適応する。Claude Code公式の学習・解説プラグインも参考にする。

```text
skills/
  jrstack-mode/
    SKILL.md
    modes/
      learning.md
      engineering.md
      delivery.md
    playbooks/
      feature.md
      bug-fix.md
      refactor.md
  principle-*/
  teach/
  reflect/
  architect/
agents/
docs/
```

中心のSkillがモードと作業に応じて必要な原則・手順を参照する。原則とPlaybooksは共通化し、モード固有の指示は差分に限定する。必要な情報を段階的に読み込む構成を参考にする。

Skillsを中心とし、Hooksやサブエージェントは必要性を検討して導入する。Hooksの実行とモデルによる指示遵守は区別する。独自ランタイム、MCP、データベースは初期要件としない。

機能開発の手順候補：調査、理解、設計、実装、検証、振り返り。モードに応じて学習介入を変更する。

個別の原則、Skill名、ホスト別のマニフェスト、実装方式は未確定。既存OSSのコードや指示文を転用する前にライセンスと著作権表示の条件を確認する。
