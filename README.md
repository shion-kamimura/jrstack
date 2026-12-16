# jrstack

**より良いソフトウェアを開発し、より優れたエンジニアになる。**

ジュニアエンジニアがAI駆動開発を通じて技術への理解と設計・判断能力を高めるためのエンジニアリングプラグイン。[pstack](https://github.com/cursor/plugins/tree/main/pstack)を参考に、作者自身の日常開発で利用し改善する。

実装は原則AIに委任し、重要な設計判断と技術への理解は人間が担う。

## 開発状況

中心となる[jr-mode](skills/jr-mode/SKILL.md)、24 Principles、14の個別作業向けSkills、初期Playbooks、委任先3役割を実装済み。配布形式は [Agent Plugins](https://agent-plugins.org/)（ルートの `plugin.json`）と Claude Code の marketplace（`.claude-plugin/marketplace.json`）。構文・内部参照の検証は済み。対応クライアント上の起動確認は[検証記録](docs/verification.md)を参照。

## インストール（Cursor）

ローカルプラグインとして入れる。

```bash
mkdir -p ~/.cursor/plugins/local
rm -rf ~/.cursor/plugins/local/jrstack
git clone https://github.com/shion-kamimura/jrstack.git ~/.cursor/plugins/local/jrstack
```

Cursor を再起動するか、Command Palette で Developer: Reload Window を実行する。Customize でプラグインと Skills が見えることを確認する。Teams / Enterprise では Local Plugin Imports の許可が必要な場合がある。

jr-mode は明示起動する（モデルによる自動起動はしない）。チャットで jr-mode を指定してから作業する。

構文と内部参照の再確認:

```bash
python3 scripts/verify-package.py
```

## インストール（Claude Code）

このリポジトリを marketplace として追加し、プラグインをインストールする。

```bash
claude plugin marketplace add shion-kamimura/jrstack
```

```bash
claude plugin install jrstack@jrstack
```

セッション内では `/plugin marketplace add shion-kamimura/jrstack` と `/plugin install jrstack@jrstack` でも同じ操作になる。

### 利用側プロジェクトで有効にする

複数の端末やクラウドセッションから同じリポジトリを開発する場合は、利用側リポジトリの `.claude/settings.json` に次を書いてコミットする。端末ごとのインストールが不要になる。

```json
{
  "extraKnownMarketplaces": {
    "jrstack": {
      "source": {
        "source": "github",
        "repo": "shion-kamimura/jrstack"
      }
    }
  },
  "enabledPlugins": {
    "jrstack@jrstack": true
  }
}
```

jr-mode は明示起動する（`/jrstack:jr-mode`）。jrstack 自体を変更しながら試すときは `claude --plugin-dir <jrstackのパス>` でローカルの内容を読み込む。

## 対応範囲

| 範囲 | 状態 |
| --- | --- |
| Agent Plugins としての Skills 配布 | 対応（`plugin.json` + `skills/`） |
| Cursor へのローカルインストール手順 | 文書化済み。UI 上の起動は未確認 |
| 委任先（`agents/`）のパス参照 | 同梱済み。ホスト登録は未実施 |
| Claude Code | 対応（`.claude-plugin/marketplace.json`）。Skills・Agents の読み込みを確認 |

詳細と未確認事項は[検証記録](docs/verification.md)、配布形式の選定は[ホスト選定](docs/host-selection.md)。

## Skills

jr-modeは明示的に起動し、作業に応じて必要なSkillを参照する。以下は実装済みのSkillと用途。

| Skill | 用途 |
| --- | --- |
| [how](skills/how/SKILL.md) | コードの構造と実行時の仕組みを知る |
| [why](skills/why/SKILL.md) | 開発履歴から設計理由を知る |
| [teach](skills/teach/SKILL.md) | 技術や変更を深く理解する |
| [unslop](skills/unslop/SKILL.md) | 文章の冗長さを除く |
| [architect](skills/architect/SKILL.md) | 型・API・モジュール境界を設計する |
| [typescript-best-practices](skills/typescript-best-practices/SKILL.md) | TypeScriptの実装品質を高める |
| [benchmark-checklist](skills/benchmark-checklist/SKILL.md) | 性能計測の妥当性を確認する |
| [technical-writing](skills/technical-writing/SKILL.md) | 技術文書を設計・推敲する |
| [reflect](skills/reflect/SKILL.md) | 開発中の教訓をSkill改善に反映する |
| [arena](skills/arena/SKILL.md) | 独立した複数案を比較・統合する |
| [interrogate](skills/interrogate/SKILL.md) | 実行証拠で変更を批判的にレビューする |
| [in-your-own-words](skills/in-your-own-words/SKILL.md) | 目的と課題を整理する |
| [swarm](skills/swarm/SKILL.md) | 並列作業の結果を集約する |
| [automate-me](skills/automate-me/SKILL.md) | 開発スタイルをモードSkillに反映する |

## Principles

すべての開発作業に共通する品質基準。各原則の詳細は個別のSkillを参照する。

<details>
<summary>24 Principles</summary>

| Principle | 分類 | 概要 |
| --- | --- | --- |
| [laziness-protocol](skills/principle-laziness-protocol/SKILL.md) | Core | 必要十分な最小変更 |
| [foundational-thinking](skills/principle-foundational-thinking/SKILL.md) | Core | 基礎となる型とデータ構造を先に設計 |
| [redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md) | Core | 要件を前提から設計し直す |
| [attack-the-premise](skills/principle-attack-the-premise/SKILL.md) | Core | 失敗が続く場合は前提を検証 |
| [subtract-before-you-add](skills/principle-subtract-before-you-add/SKILL.md) | Core | 不要な構造を先に削除 |
| [minimize-reader-load](skills/principle-minimize-reader-load/SKILL.md) | Core | 読み手の認知負荷を減らす |
| [outcome-oriented-execution](skills/principle-outcome-oriented-execution/SKILL.md) | Core | 目標構造に収束させる |
| [experience-first](skills/principle-experience-first/SKILL.md) | Core | 利用者体験を優先 |
| [exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md) | Core | 複数の案を比較 |
| [build-the-lever](skills/principle-build-the-lever/SKILL.md) | Core | 再実行可能な仕組みを作る |
| [model-the-domain](skills/principle-model-the-domain/SKILL.md) | Architecture | ドメインを構造で表現 |
| [boundary-discipline](skills/principle-boundary-discipline/SKILL.md) | Architecture | 境界で検証 |
| [type-system-discipline](skills/principle-type-system-discipline/SKILL.md) | Architecture | 型で不正な状態を排除 |
| [make-operations-idempotent](skills/principle-make-operations-idempotent/SKILL.md) | Architecture | 操作を冪等にする |
| [migrate-callers-then-delete-legacy-apis](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Architecture | 呼び出し側を移行して旧APIを削除 |
| [separate-before-serializing-shared-state](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Architecture | 共有状態をまず分離 |
| [prove-it-works](skills/principle-prove-it-works/SKILL.md) | Verification | 実成果物で動作を証明 |
| [fix-root-causes](skills/principle-fix-root-causes/SKILL.md) | Verification | 根本原因を修正 |
| [sequence-verifiable-units](skills/principle-sequence-verifiable-units/SKILL.md) | Verification | 検証可能な単位に分割 |
| [test-behavior-not-implementation](skills/principle-test-behavior-not-implementation/SKILL.md) | Verification | 観測可能な振る舞いをテスト |
| [explain-the-number](skills/principle-explain-the-number/SKILL.md) | Verification | 計測値の根拠を確認 |
| [guard-the-context-window](skills/principle-guard-the-context-window/SKILL.md) | Delegation | コンテキストを管理 |
| [never-block-on-the-human](skills/principle-never-block-on-the-human/SKILL.md) | Delegation | 不要な承認待ちを避ける |
| [encode-lessons-in-structure](skills/principle-encode-lessons-in-structure/SKILL.md) | Meta | 教訓を仕組みに反映 |

</details>

## Agents

jr-modeから委任する初期の役割。パッケージに同梱しパス参照する。ホストへの委任先登録が必要ならクライアント拡張で足す。

| 役割 | 用途 |
| --- | --- |
| [jr-agent](agents/jr-agent.md) | 承認済み範囲の実装・検証 |
| [investigator](agents/investigator.md) | 読み取り専用の調査 |
| [critic](agents/critic.md) | 実行証明に限定した批判的レビュー |

## 設計・開発

- [ビジョン](docs/vision.md)
- [基本思想](docs/philosophy.md)
- [jr-modeの方針](docs/modes.md)
- [アーキテクチャ](docs/architecture.md)
- [ロードマップ](docs/roadmap.md)
- [開発ルール](docs/development-workflow.md)

## 出典・ライセンス

Lauren Tanによるpstackの原則・SkillsをMITライセンスに基づいて翻訳・調整している。[Principlesの出典](docs/principles-sources.md)、[Skillsの出典と変更点](docs/skills-sources.md)、[Playbooksの出典と変更点](docs/playbooks-sources.md)、[Agentsの出典と変更点](docs/agents-sources.md)、[pstackのライセンス](LICENSES/pstack.txt)を参照。

学習支援の設計には[Claude CodeのOutput Styles](https://code.claude.com/docs/en/output-styles)も参考にする。

[MIT License](LICENSE)
