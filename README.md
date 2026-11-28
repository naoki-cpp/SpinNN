# SpinNN

SpinNNは、YIG（イットリウム鉄ガーネット）のスピン波を利用する計算と、磁化ダイナミクスを組み込んだ系列モデルをシミュレーションで研究するプロジェクトです。[研究目標とロードマップ](CONTEXT.md)

## LLGを組み込んだ言語モデル

LeonaQ-Orbit-9Bのアダプター内の疑似量子回路を、Landau–Lifshitz–Gilbert（LLG）方程式に従う8個の無次元スピンで置き換えます。トークンごとにスピンを初期化する版と、同じ入力内で状態を持ち越す版があります。スピン間の最近接リング結合は符号と強度を指定できます。

- [中間報告](analysis/spinnn-benchmark-interim-20261125-ja.html) · [タスク別実測スコア（CSV）](analysis/benchmark-results-20261127.csv)
- [LLGとリング結合の解説](analysis/llg-explained.html)
- [公開タスクの評価プロトコル](analysis/orbit-public-benchmark.md)
- [小規模モデルの実験ノートブック](analysis/track-c-llg-transformer.ipynb)
- [LLGアダプター](analysis/orbit_llg.py) · [学習ランナー](analysis/orbit_matched_train.py) · [評価ランナー](analysis/orbit_public_eval.py)

3条件の評価が揃った8タスクでは、等重み平均の正答率はQwen単体69.189%、LLG結合なし69.164%、反強磁性結合あり69.182%でした。結合ありとなしは同じ学習済み重みで比較しています。詳しい評価条件と未完了分は中間報告を参照してください。

## 実行

小規模実験のCPU環境は、`uv.lock` からセットアップできます。JupyterLabを使う環境で次を実行し、ノートブックで **SpinNN (CPU)** カーネルを選びます。

```shell
uv sync --locked --group notebook
uv run --locked --group notebook python -m ipykernel install --user --name spinnn-cpu --display-name "SpinNN (CPU)"
```

公開タスクのGPU評価は別環境で実行します。CUDA対応PyTorchと、[指定リビジョンのOrbit-9B](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/tree/22e37091bf5ebae21a5f61c22cb70db6b3f6982d)のローカル配置、および評価プロトコルに記載したLM Evaluation Harnessが必要です。モデル重みは各配布元から入手してください。

共通Qwen本体でBoolQの小規模な動作確認を行う例です。出力先は新規ファイルを指定します。

```shell
python analysis/orbit_public_eval.py ./orbit ./boolq-base.json --mode base --tasks boolq --limit 8 --precision fp16
```

持ち越し版はキャッシュなしで全文プレフィックスを渡し、パディングを含まない入力で使用します。学習と全件評価の条件は[評価プロトコル](analysis/orbit-public-benchmark.md)に記載しています。

## スピン波デバイスの検討

YIG遅延線の伝搬・減衰・時間記憶と、[固定結合のYIGモデル](analysis/designs/yig-fixed-coupling-pilot.md)を検討しています。[研究ノート](notes/)はDOIなどの外部出典と、手元で確認した原著PDFのページを記録しています。ローカルPDFへの参照は原著を手元に配置した場合に開けます。
