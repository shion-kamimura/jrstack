# TypeScript patterns

SKILL.mdの規則を具体化する例。型システムと境界の原則も参照する。各例は独立した断片であり、既存の型やライブラリを参照する場合がある。

## Branded types

境界で検証し、内部では型を信頼する。

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error("Invalid agent id");
  return input;
}
```

## Discriminated unions

任意フィールドの組み合わせではなく、合法な状態だけを列挙する。

```ts
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

判別子の名前は統一する。

## Constructive modeling

非空配列やペアを型で表現する。

```ts
type NonEmpty<T> = [T, ...T[]];
type Pairs<T> = [T, T][];

const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;

function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)] ?? entries[0];
}
```

時間範囲は開始と期間で表現できる。ただし number だけでは負数や非有限値を排除できない。非負の期間が不変条件なら境界で検証する。

```ts
type NonNegativeDuration = number & {
  readonly __brand: "NonNegativeDuration";
};

function isNonNegativeDuration(value: number): value is NonNegativeDuration {
  return Number.isFinite(value) && value >= 0;
}

type TimeRange = { start: Date; durationMs: NonNegativeDuration };
```

有効な日時や終了日時の表現可能性も必要なら別途検証する。

## Simplest total type

空配列でも合計を計算できるなら通常の配列で十分。

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0);

function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

空配列を許容する場合は戻り値を Session | undefined にする方法もある。

## unknown over any

外部入力は unknown として絞り込む。

```ts
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    return input.foo;
  }
}
```

RPC、JSON、IPC、ファイル、環境変数、DBなどの境界に適用する。

## Schemas before guards

既存のスキーマから型を導出する。単一のガードのために新しい依存を追加しない。

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});
type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

失敗が想定内なら safeParse を使う。

## No unchecked casts

型アサーションは実行時検証を行わない。検証不足を隠すために使わない。型が先に存在するなら検証器にその型を指定できる。

```ts
type User = { id: string; name: string };
const userSchema: z.ZodType<User> = z.object({
  id: z.string(),
  name: z.string(),
});
```

既存の as を除く際は判別子の不足、広すぎる型、未検証の境界を調べる。

## Narrowing hierarchy

判別子、in、typeof/instanceof、型ガード、検証済みアサーションの順に検討する。

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2;
  return s.width * s.height;
}
```

## Type guards

型ガードは主張する条件を実際に検証する。

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

## Exhaustiveness

```ts
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}
```

戻り値のない分岐では void _exhaustive を使える。

## satisfies over as

```ts
const config = { theme: "dark", cols: 3 } satisfies Config;
```

型への適合性を確認しつつ、推論された型を維持する。リテラル型の維持は文脈型に依存する。

## Boundary validation

通信形式では互換性要件に応じて未知フィールドを扱う。永続化JSONはバージョン管理とパース失敗への対応を行う。内部の呼び出しで同じ検証を繰り返さない。

## Schema-derived types

生成済みの型から必要な部分を導出する。

```ts
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

## Object args

```ts
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

割り当てコストが重要な経路では例外とする。
