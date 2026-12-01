---
name: typescript-best-practices
description: "TypeScriptのベストプラクティス。tsまたはtsxファイルを読む、編集する際に使用する。"
paths: ["**/*.ts", "**/*.tsx"]
disable-model-invocation: true
---

# TypeScript best practices

最初に **principle-type-system-discipline** を適用する。

| 規則 | 概要 |
| --- | --- |
| Discriminated unions | kindなどのリテラル判別子で不正な状態を表現できない型を作る。任意フィールドの寄せ集めを避ける。 |
| Branded types | プリミティブをブランド化し混同を防ぐ。境界で一度検証し、未検証のasではなく検証する型ガードを使う。 |
| Constructive modeling | 不正な値を構築できない表現を選ぶ。非空配列、ペアの配列、検証済みの非負の期間など。 |
| Simplest total type | 操作が全域的ならT[]を維持する。非nullアサーション、キャスト、起きないはずの例外が必要なら型を強める。 |
| unknown over any | 外部データはunknownとして扱う。 |
| Schemas before guards | 手書きガードの前に既存の実行時スキーマを利用し、型を導出する。 |
| No unchecked casts | 未検証の型アサーションを避ける。必要な場合は事前に妥当性を検証する。 |
| Narrowing hierarchy | 判別子、in、typeof/instanceof、型ガード、検証済みアサーションの順に検討する。 |
| Type guards | 主張する型を実際に検証する。isXまたはhasXと命名する。 |
| Exhaustiveness | default分岐でnever型への代入を使い、新しいバリアントの追加を検出する。 |
| satisfies over as | リテラル型を維持しながら適合性を確認する。 |
| Boundary validation | 境界で名前付きドメイン型へ変換し、内部では型を信頼する。**principle-boundary-discipline** を参照する。 |
| Schema-derived types | 新しい型を宣言する前にPick、Omit、Parameters、ReturnType、Awaited、typeofを検討する。 |
| Object args | 引数の意味が明確になるオブジェクトを使う。性能上重要な経路では例外とする。 |
| Real tests | 実行できるものをモックしない。実際のテスト機能、リソース解放の確認、稼働中のUI検証を優先する。 |
| Structured telemetry | IDから診断できる文脈を持つ構造化ログを使う。出荷コードにconsole.logを残さない。 |

例： [references/patterns.md](references/patterns.md)。
