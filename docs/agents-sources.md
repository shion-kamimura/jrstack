# Agentsの出典と変更点

初期の委任先定義。ホストへの登録方法はパッケージング工程で扱う。選定比較は [ホスト選定](host-selection.md) を参照。

| 役割 | 関係 | 方針 |
| --- | --- | --- |
| [jr-agent](../agents/jr-agent.md) | pstackの [poteto-agent](https://github.com/cursor/plugins/blob/main/pstack/agents/poteto-agent.md) を参考 | 親モードのSkillを読んでから作業する形を維持。モデル固定やCursor固有の起動前提は置かない。jr-modeの承認境界、返却形式、親による検証を追加 |
| [investigator](../agents/investigator.md) | jrstack独自 | how / why とswarmの分割調査向け。読み取り専用と根拠付き報告に限定 |
| [critic](../agents/critic.md) | jrstack独自 | interrogate向け。実行証明できた指摘のみを返し、修正しない |

pstackの `comment-sicko` は学習支援と役割の明確さの点で初期採用しない。著作権表示とMITライセンスは [LICENSES/pstack.txt](../LICENSES/pstack.txt) に保持する。
