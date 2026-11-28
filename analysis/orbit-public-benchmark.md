# Orbit-9B 公開 10 タスク比較の実行仕様

**仮説**　Orbit と同じ Qwen3.5-9B 本体の重みを固定して、量子回路を無次元 LLG に置き換えたとき、公開タスクで正答率が維持されるか、改善するかを確かめる。リセット版と持ち越し版の差を、同じ評価例で比較する。

- **モデル**　公開リビジョン `22e37091bf5ebae21a5f61c22cb70db6b3f6982d` の Orbit、Qwen3.5-9B単体（アダプターなし）、LLG リセット、LLG 持ち越し。FFN 2 箇所と入出力射影を共通化。LLG は前回と同じ Tiny Shakespeare の学習側から種 11、72 トークン、AdamW 3 更新、学習率 0.0002 の条件で適応する。比較は評価条件を揃える。公開 Orbit と LLG の学習履歴は異なる。
- **タスクと採点**　ARC-Challenge、ARC-Easy、BoolQ、HellaSwag、MMLU、OpenBookQA、PIQA、SciQ、WinoGrande、GSM8K。実行ツールは公開結果と同じ Harness コミット `d6de81643928d653435c431bae19945d41d32520`。各タスクの全評価分割を使い、選択式は `acc,none`、GSM8K は `exact_match,strict-match` を集計する。few-shot 数などは同コミットのタスク定義の既定値に従う。Orbit の公開 JSON から推定できないプロンプト設定は推定値として扱い、公開値と同じサーバーで再計測した値を別列にする。
- **実行**　RTX 2080 Ti、バッチ 1。全件前に GPU 空き状況と採点経路を確認する。各タスク・方式の出力を個別の JSON として保存し、失敗タスクだけ再実行できるようにする。GSM8K の持ち越し LLG は、全文再計算のコストが高いため、推論で状態を再利用する場合には先にロジットと貪欲生成の等価性を確認する。
- **判定**　10 タスクの等重み平均とタスク別の正答率を提示する。同一例での一致・不一致も分析し、リセットとの差が一部の課題に偏るかを見る。予備実行の件数を全件実行から区別する。文脈、デコード設定、分割、取得したデータの識別子、所要時間、ピーク VRAM、既知の差を記録する。

[評価ランナー](orbit_public_eval.py) · [Orbit 公開評価](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/blob/22e37091bf5ebae21a5f61c22cb70db6b3f6982d/evaluation/results.json) · [固定した評価ツール](https://github.com/EleutherAI/lm-evaluation-harness/commit/d6de81643928d653435c431bae19945d41d32520)

## 公開ローダーの精度を維持する比較

新規実行の既定は `--precision release`。同じ公開重みとローダーを使い、ベースを FP16 に変換せず BF16 を維持する。ネイティブ BF16 対応 GPU が必要で、非対応時は重みをロードする前に終了する。別の計算精度で評価するときは `--precision auto` または `--precision fp16` を明示し、保存先も分ける。既存の RTX 2080 Ti 全件ランは開始時の FP16 設定で続行する。

公開 JSON が示す採点指標、Harness のコミット、全評価分割を揃える。公開結果の完全な評価コマンドは確認できていないため、今回使用する既定 few-shot、チャットテンプレート設定、キャッシュ設定は実行結果に記録する。

## Signed nearest-neighbor exchange pilot

The LLG adapter accepts `--exchange J --substeps N` with `--mode reset` or `--mode carry`. The eight spins form a periodic ring. Each effective field receives `J/2 * (m[i-1] + m[i+1])`, evaluated simultaneously at the predicted midpoint of each substep. The frozen-field LLG update preserves individual spin norms. Setting `J=0` uses the existing single-step update. The runner records the exchange coefficient and substep count in the result JSON.

**Executed numerical check.** CPU, FP64, seed 11, two sequences of 24 tokens, uniform projected inputs in `[-π, π]`, unit token interval and aligned initial spins. The zero-exchange result exactly matched the closed-form path. For `J=+0.2` and `J=-0.2`, the maximum component errors against 64 substeps were respectively `1.96e-4` and `1.73e-4` at four substeps, and `4.85e-5` and `4.25e-5` at eight. Maximum spin-norm error at four substeps was `6.66e-16`. Both signs passed the 7-to-0 wraparound, carry-mode causality and finite-gradient checks. This checks the specified input range at the initial token interval.

**Proposed benchmark.** Compare reset LLG at `J=0,+0.2,-0.2` with eight substeps for coupled cases. Use identical evaluation examples, initial alignment, adapter training settings and arithmetic precision. Start with a small fixed limit and save results separately from the full Orbit benchmark. Report accuracy, paired prediction differences and neighboring transverse-state alignment. The exchange coefficient is dimensionless and the negative sign models an antiferromagnetic interaction in the simulation. No physical YIG device or public-task score has been verified in this pilot.

## Matched adapter training

`orbit_matched_train.py` trains Orbit and reset LLG on the same ordered 1,000 nonoverlapping 24-token windows from the training portion of the local Tiny Shakespeare corpus. Both start with the same randomly initialized input and output projections, use AdamW at 0.0002, and accumulate five sequence gradients per optimizer update for 200 updates. The Qwen backbone stays frozen. Validation cross-entropy is measured on 16 held-out windows every 20 updates. The script saves the best validation checkpoint and the final checkpoint separately.

The Orbit training path applies the released gates directly so gradients reach the circuit angles. Before reinitialization it checks agreement with the released cached circuit. The smoke run uses one update for each adapter. The published training examples and full recipe are unavailable, so this is a matched comparison using local data. The internal parameter counts differ and are recorded in each run.

## Full benchmark with fixed-weight exchange ablation and classical controls

- **Question.** Does the BoolQ improvement from inference-time exchange extend across the ten public tasks? Compare the same trained carry checkpoint at ring exchange −0.2 and 0, and the same packed Qwen backbone with its adapters disabled. An effect limited to BoolQ or inconsistent with the task-level paired scores weakens the general performance hypothesis.
- **Protocol.** RTX 2080 Ti, packed Orbit-release Qwen backbone, FP16 policy, batch 1, default task prompts and scoring, full evaluation splits, no generation cap. The trained carry adapter uses the same projections and checkpoint in both conditions. Coupled updates use eight substeps. The zero-exchange path uses the analytic frozen-field update. Both reset at the start of an input and carry spin state within it. GSM8K uses full-prefix recomputation. The job runs sequentially and saves per-task results and logs. Runtime is workload-dependent, especially for generation.
- **Controls.** The local MLP-2 has two linear layers (8→8→16) with GELU and no recurrent state. The GRU has eight hidden units and a 16-channel linear readout. Both retain the Orbit insertion sites and outer projections. Train each on the same 1,000 ordered windows, seed 17, with 200 updates and the same held-out checkpoint selection as LLG. Parameter counts are recorded; the cores differ in size. The original Orbit MLP-2 implementation could not be verified from the public repository, so this definition is a local control.
- **Run records.** Each run records checksums, dependency versions, and per-task status. For the final comparison, verify matching examples and inspect per-task scores, paired flips, an equal-weight ten-task mean, runtime and peak VRAM.
