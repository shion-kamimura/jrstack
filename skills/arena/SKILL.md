---
name: arena
description: "同じ課題に複数の独立した候補を並列に作成し、評価して最良の要素を統合する。非自明な成果物の設計を比較するときに使用する。"
disable-model-invocation: true
---

# Arena

開始前にFrame、Fan out、Cross-judge、Pick、Graft、Verifyのタスク一覧を作る。

## Phase A: Frame

1. 各候補が作る成果物を定義する。
2. 課題固有の採点可能な評価基準を3〜6個定義する。候補には共通の課題を渡し、評価基準は選定に使う。
3. 利用可能なモデルから最低2つの独立した実行主体を選ぶ。判断の多様性が必要なら異なるモデルを選び、生成量が重要なら同一モデルの独立した実行でもよい。候補の役割は[jr-agent](../../agents/jr-agent.md)。推論の深さは[jr-modeの委任方針](../jr-mode/SKILL.md#委任)に従う。利用できないモデルは変更し、その事実を記録する。独立実行が不可能ならArenaとしての比較は実施できないと伝える。
4. principle-separate-before-serializing-shared-stateに従い、候補ごとにworktreeまたは独立した一時ディレクトリを用意する。

## Phase B: Fan out

全候補を並列に起動する。共通の課題、根拠資料、個別の出力先、[jr-agent](../../agents/jr-agent.md)の返却形式、検討した代替案と棄却理由を含む短い説明の提出を指示する。脱落は記録し、最低2候補が揃わなければ比較不能とする。

## Phase C: Cross-judge

候補完成後、親とは異なる提供元のモデルを優先して読み取り専用の評価者を起動する。役割は[investigator](../../agents/investigator.md)とし、各候補をパスで識別し、基準ごとに採点して推奨案を示させる。提供元を確認できない場合や評価者を起動できない場合は、その制約を明示する。

## Phase D: Pick

親は全候補を最後まで読み、基準ごとに採点して独立評価と比較する。不一致なら双方の根拠を読み直す。将来の保守担当者が不変条件を壊さず拡張できる案を選び、同等ならprinciple-laziness-protocolに従い境界やAPIが簡潔な案を優先する。

## Phase E: Graft

各不採用案から価値のある要素を通常1〜2個選び、principle-redesign-from-first-principlesに従い一貫した設計へ統合する。機械的に貼り合わせない。候補が収束した場合は共通案を採用し、統合は不要。大きく乖離した場合は課題を再定義してやり直す。

## Phase F: Verify

principle-prove-it-worksに従い統合成果物を検証する。問題が見つかれば課題設定を見直すか、見落とした候補の要素を再検討する。

## Outputs

統合成果物と、採用案・理由、独立評価の結果または省略理由、統合した要素と出典候補、棄却理由、収束・脱落、検証結果を返す。
