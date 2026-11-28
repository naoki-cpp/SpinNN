# Orbit-9B の公開実装と LLG 版への反映

確認対象は Hugging Face の公開リビジョン `22e37091bf5ebae21a5f61c22cb70db6b3f6982d`。Python ソース、設定、評価 JSON を読み取った。モデル重みの取得と公開コードの実行はしていない。

## 公開コードで確認できたこと

- **挿入箇所と入出力**。 `attach_adapters` はゼロ始まりで 15、31 番の Transformer ブロックの `mlp.down_proj` にフックを追加する。 `RingAdapter.forward` はその出力を FP32 で処理し、学習パラメータを持たない LayerNorm、4096→8 の線形射影、π 倍の tanh を経て回路へ入れる。16 個の観測値を線形に 4096 次元へ戻し、0.1 倍して元の FFN 出力へ足す。最後に元の dtype へ戻す。[orbit.py](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/orbit.py) · [orbit_config.json](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/orbit_config.json)
- **内部演算と履歴**。 `RingPath` は各トークンの 8 入力から 256 振幅の積状態を作る。4 経路がそれぞれ 3 段の RY/RZ と隣接ペアの CNOT を通る。 `RingCore` は入力依存の softmax 確率の平方根と学習位相で経路を重みづけし、8 個ずつの Z 期待値と経路間の相関を出力する。各トークンの回路入力はそのトークンの FFN 出力で、リング内部の状態は次トークンに渡さない。文脈依存性はベース側の隠れ表現から入る。[orbit.py](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/orbit.py)
- **パラメータの内訳（コードからの計算）**。1 箇所あたり入力射影 32,776、出力射影 65,536、回路角 192、ルーティングと位相 40 で計 98,544。2 箇所で 197,088。約 99.76% は入出力射影にある。比較では総パラメータ数に加え、同じ入出力射影を持つ対照を用意すると内部演算への帰属を調べやすい。[orbit.py](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/orbit.py)
- **推論と学習の確認範囲**。 `RingPath.compile` は勾配を無効にして固定のユニタリ行列をキャッシュする。 `generate.py` はチャットテンプレートを適用し、CUDA 上で貪欲デコードする。公開ツリーには学習スクリプトや訓練例の明細を確認できなかった。モデルカードが示す AdamW、1,000 例、200 更新、学習率 0.0002、検証交差エントロピーによる選択は公開設定として扱う。[generate.py](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/generate.py) · [モデルカード](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/raw/main/README.md)
- **評価の差**。公開 JSON から計算した 10 タスク平均は、Orbit がQwen3.5-9B単体（アダプターなし）から約 **+0.053 ポイント**、同規模 MLP から約 **+0.477 ポイント**。1 箇所版はQwen3.5-9B単体とほぼ同点だった。2 箇所版と 1 箇所版はパラメータ数が異なり、公開値は seed 17。LLG 版でもベースとの差とアダプター対照との差を別々に報告し、複数シードで方向を確認する。[evaluation/results.json](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/evaluation/results.json)

## Track C の次の比較案

現在の [小型Transformerのアダプター比較](../analysis/track-c-llg-frozen-adapter.ipynb) は、FFN 出力への 0.1 倍残差、共通ベース、同規模 MLP、毎トークンリセット版を実装済み。Orbit のトークン単位処理と比較するなら、**リセット版がより直接の構造対照**で、持ち越し版は Track C 独自の仮説を検証する。

次の試行では、小型の同一ベースと挿入位置で、アダプター入力にパラメータなし LayerNorm を全条件共通で適用する。LLG、リセット LLG、線形化 LLG では入力飽和・射影寸法・残差倍率を揃える。MLP は同規模の追加学習に対する対照として残す。まず 1 箇所のまま保持テキストの次トークン損失と遅延別検索を複数シードで測る。追加位置を評価する場合は、一箇所版と二箇所版の総予算を揃えた比較も行う。逐次生成を使う段階では、持ち越し LLG の状態を KV キャッシュとともに管理し、全文プレフィックス計算とトークン逐次計算のロジット一致を検証する。
