# Playbooksの出典と変更点

Lauren Tan による pstack の Playbooks を日本語に翻訳し、jrstack の承認方針と実行環境に合わせて調整した。著作権表示と MIT ライセンスは [LICENSES/pstack.txt](../LICENSES/pstack.txt) に保持する。参照日は2026-12-03（日本時間）。SHA は Git blob SHA。

| Playbook | 原文 | SHA | 主な変更 |
| --- | --- | --- | --- |
| [機能追加](../skills/jr-mode/playbooks/feature.md) | [feature.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/poteto-mode/playbooks/feature.md) | `27d76a56eb074ed1d8910b289b318d1aa0b80c0a` | 人間による重要な設計判断と jr-mode の委任方針を適用。コミットの整理は対象プロジェクトの手順に従う |
| [不具合修正](../skills/jr-mode/playbooks/bug-fix.md) | [bug-fix.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/poteto-mode/playbooks/bug-fix.md) | `0e9e734ed6e940a7ac512befb73f03bb7e6a150c` | 操作手段を一般化し、未搭載のループコマンドや TDD Skill の代わりに原因の絞り込みと再現テストの手順を本文に記載 |
| [性能課題](../skills/jr-mode/playbooks/perf-issue.md) | [perf-issue.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/poteto-mode/playbooks/perf-issue.md) | `f5264c29516b7c6b63369369f58e07c8db5c0773` | トレースの採取・解析手段を一般化し、既存の benchmark-checklist の比較条件を明記 |
| [Hillclimb](../skills/jr-mode/playbooks/hillclimb.md) | [hillclimb.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/poteto-mode/playbooks/hillclimb.md) | `dbcff8f923eab39976bb2e34b89b328d4385e825` | 未搭載の記録 Skill を追跡対象外の採否ログで代替。未搭載の自動再開手順への参照を省略 |

4本とも、エージェント指定と委任には jr-mode の方針を適用する。PR を作成する場合は対象プロジェクトの手順に従う。jr-mode では搭載済みの手順から選び、該当しない作業は既存の開発手順と原則・Skills で進める。
