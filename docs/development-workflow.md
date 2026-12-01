# 開発ルール

個人運用を前提にGitHub FlowとConventional Commitsを採用する。

## ブランチ

mainは安定した最新版とし、直接コミットせずPRを経由する。作業ブランチはmainから作成し、原則として1 Issueにつき1ブランチとする。

形式：`<type>/<issue番号>-<英語のケバブケース>`

種別：feat、fix、docs、refactor、test、chore、ci、build、perf、style、revert。

例：`feat/4-learning-mode`、`docs/5-engineering-principles`。

## コミット

[Conventional Commits 1.0.0](https://www.conventionalcommits.org/ja/v1.0.0/)に従う。

形式：`<type>(<scope>): <日本語の変更概要>`。scopeは任意で英語とする。

| 種別 | 用途 |
| --- | --- |
| feat | 新機能 |
| fix | 不具合修正 |
| docs | 文書 |
| refactor | 振る舞いを変えない内部改善 |
| test | テスト |
| style | フォーマット |
| perf | 性能改善 |
| build | ビルド・依存関係 |
| ci | CI/CD |
| chore | 保守作業 |
| revert | 変更の取り消し |

例：`feat(mode): Learningモードを追加`。破壊的変更は ! または BREAKING CHANGE フッターで明示する。変更は論理的な単位に分け、無関係な変更を混ぜない。

## Issue・PR

1. Issueで目的、変更範囲、完了条件を定義する。
2. 作業ブランチを作成する。
3. 実装・検証・コミットを行う。
4. PRを作成し、関連Issueを Closes #番号 で関連付ける。
5. 差分をセルフレビューし、検証結果と未確認事項を確認する。
6. Squash Mergeし、作業ブランチを削除する。

PRタイトルもConventional Commitsに準拠し、Squash Merge時のコミット件名に使用する。重要な設計判断は人間が承認する。AIも同じルールに従う。

## GitHub設定の目標

mainへのPR必須、承認人数0、線形履歴、force pushと削除の禁止、Squash Mergeのみ許可、マージ後のブランチ自動削除。CI導入後に必須チェックを追加する。設定による強制と文書上のルールは区別する。
