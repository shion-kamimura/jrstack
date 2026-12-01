# AGENTS.md

## 適用範囲

このリポジトリで作業するすべてのAIエージェントに適用する。jrstackを開発するための指示であり、利用者向けプラグインの実行時指示とは区別する。

## 作業開始前

- [README.md](README.md) と [開発ルール](docs/development-workflow.md) を読む。
- 対象Issue、現在のブランチ、関連する既存実装・文書を確認する。
- 設計に関わる作業では [基本思想](docs/philosophy.md)、[jr-modeの方針](docs/modes.md)、[アーキテクチャ](docs/architecture.md)、[ロードマップ](docs/roadmap.md) の関連箇所を読む。
- 重要な設計判断やIssueの範囲を超える変更は人間の承認を得る。既存の変更を無断で破棄しない。

## Issue・PRの運用

開発ルールを正とし、次の手順を守る。

1. 既存Issueを確認し、該当するものがなければ作成する。
2. Issue作成前に、改善・機能追加なら [改善提案テンプレート](.github/ISSUE_TEMPLATE/feature_request.md)、不具合なら [バグ報告テンプレート](.github/ISSUE_TEMPLATE/bug_report.md) を読む。本文の全見出しを維持し、具体的な内容とテンプレート指定のラベルを設定する。目的、変更範囲、完了条件を明確にする。完了条件はチェックリストにする。
3. mainから開発ルールに従った作業ブランチを作成する。原則1 Issueにつき1ブランチとし、mainへ直接コミットしない。
4. Issueの範囲内で実装・検証し、Conventional Commitsに従って論理的な単位でコミットする。
5. PR作成前に [PRテンプレート](.github/PULL_REQUEST_TEMPLATE.md) を読む。全見出しとチェック項目を維持し、関連Issueを `Closes #番号` で指定する。PRタイトルもConventional Commitsに従う。
6. 作成後、Issue・PRの本文、ラベル、関連付け、ブランチ、差分を確認する。不足があれば修正する。
7. セルフレビューを行い、マージは人間の指示に従う。マージする場合はSquash Mergeを使用し、作業ブランチを削除する。

該当しない項目は削除せず、該当なしと理由を記載する。未実施の確認事項にチェックを付けない。

## 設計・実装方針

- Principlesは開発作業に共通する品質基準とし、学習支援はjr-mode・Playbooks・Skillsの適切な責務に分離する。
- Principlesは独立した `skills/principle-*/SKILL.md` として管理する。
- pstack由来のPrinciplesは原文を確認し、適用条件と指示の意味を維持して日本語化する。出典、参照リビジョン（blob SHA等）、著作権表示、ライセンス条件を保持する。独自の変更は明示する。
- Principlesの導入は分類単位でIssue・PRを分ける。
- 文書・Issue・PR・コミットの概要は日本語とし、ファイル名、識別子、仕様上のキーは英語とする。

## 検証・報告

- 変更に応じた検証を実施し、実行した確認と結果を記録する。Skill変更ではfrontmatter、参照先、指示の整合性を確認する。
- 実行できない検証、未確認事項、制約、リスクを明記する。未実施の検証を成功と報告しない。
- 秘密情報や不要な個人情報をコミット・Issue・PRに含めない。
- 最終報告には変更内容、検証結果、未確認事項、Issue・PRへのリンクを含める。
