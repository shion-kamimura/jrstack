---
name: principle-migrate-callers-then-delete-legacy-apis
description: "古い呼び出し元が残っている状態で新しい内部APIを導入する際に適用する。互換レイヤーを維持するのではなく、同じ移行作業で呼び出し元を移行し、旧APIを削除する。"
disable-model-invocation: true
---

# Migrate Callers Then Delete Legacy APIs

- 新しい契約を検証するようテストを更新し、リファクタリング前の実装詳細だけを保護するテストを削除する。

**適用条件：**
- 後方互換性に依存する外部利用者がいない。
- プロジェクトが協調的な破壊的変更を受け入れられる。
- 新しいAPIが単純化またはリファクタリングの取り組みの一部である。
