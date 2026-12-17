# プロジェクトをまたぐ開発

[English](workflows.en.md) · [リポジトリとコマンドの一覧](projects.ja.md) · [共同開発の手順](../CONTRIBUTING.md)

## 資料と記録をたどる

![本体の資料は website と Luve へ。Cisa の実行記録は Paletta を経由し、LiseOS の起動記録と共に Luve で確認できる。](diagrams/records.ja.png)

| 調べたいこと | 元の資料や記録 | 確認するところ |
| --- | --- | --- |
| 構文やコマンドの使い方 | [Cerune のリファレンス](https://github.com/Cerune-Lang/Cerune/tree/master/docs/reference) | [公式サイト](https://cerune.hokutaka.dev/) の解説。手元の版は Luve の `cerune_search` で検索 |
| 仮想 CPU の計算 | [Cisa の cpu.ceru](https://github.com/Cerune-Lang/Cisa/blob/main/src/cpu.ceru) を Paletta で実行した `program.record.json` | Luve の `cerune://evidence/cisa` で 20・10・12 の出力を確認 |
| カーネルの起動 | LiseOS の起動試験が書き出す `liseos.entry.json` | Luve の `cerune://evidence/liseos` で `main` への到達を確認 |

`luve-evidence` は起動時に2件の記録を読み、指定したコンパイラと ELF の SHA-256 を照合します。再検証するときは、[記録を作り直してから Luve を起動](https://github.com/Cerune-Lang/Luve#保存した結果を読む)します。

<a id="verify"></a>

## 配列の作例を6経路で照合する

[作例](https://github.com/Cerune-Lang/Paletta/blob/main/examples/array.ceru) の配列には文字列が1個入っています。`print(a)` は `["青空"]` と改行の計11バイトを出力し、次の `a[1]` で停止します。6経路で先行出力、停止理由、式の位置、NodeId がそろえば合格です。

![クライアントから作例名を受けた Luve が Paletta を呼び、通常4経路と保存後の2経路を照合して返す。](diagrams/verification.ja.png)

1. [Luve の準備手順](https://github.com/Cerune-Lang/Luve#登録した作例を試す)で指定版の Cerune、資料、検証計画とコンパイラの接続設定を用意し、`luve-check` を起動します。
2. MCP の `paletta_cases` で作例の一覧を取得します。`image_cases` にある作例は、HIR・MIR・SSA・VM に加えて保存した IR と VM 命令も実行します。
3. `paletta_verify` に `{"name":"array"}` を渡します。`structuredContent.passed` が `true` なら、`routes` の6件で `stdout_bytes` と `stop` を確認できます。生成に失敗した経路には `stage` が `build` と記録されます。

[計画の `images`](https://github.com/Cerune-Lang/Paletta/blob/main/examples/plan.json) を選ぶのは実行者です。保存データにはソース全文が入るため、Paletta はパイプで同じコンパイラに渡し、MCP には判定結果を返します。

## LiseOS が起動するまで

![通常は ld.lld、Symnexa の試験では実験用リンカが kernel.o を結合し、Limine と QEMU で起動する。](diagrams/native.ja.png)

[LiseOS のビルド](https://github.com/Cerune-Lang/LiseOS/blob/main/scripts/build.sh)は実線を通ります。専用ツールが Cerune のライブラリを呼び、`kernel/main.ceru` から `kernel.o` を作ります。標準のリンカは `ld.lld` です。破線は [Symnexa の CI](https://github.com/Cerune-Lang/Symnexa/blob/main/.github/workflows/ci.yml) でリンカを差し替える試験です。リンク後は ISO を作り、QEMU で起動して GDB で `main` への到達を確認します。

## 変更をどこから始めるか

| 変更したいもの | 最初に確かめること | 変更後の確認 |
| --- | --- | --- |
| 言語の動作 | Cerune で短い再現例を作り、出力と停止位置を記録 | 経路ごとの差は Parallax、異常入力への応答は Fracta に追加。元のアプリでも再実行 |
| 検証計画や結果 | Paletta の作例と再現試験 | Luve の `vendor/Paletta` と `Cerune.lock` を更新し、読取り許可と MCP の返答を確認 |
| Native の命令 | Sashimi の命令とオブジェクト | Cerune の `Cargo.toml` と `Cargo.lock` で参照先を確認し、生成結果を実行。必要に応じて上の起動試験を実施 |
| 導入方法や使い方 | 公開版は setup-cerune の `kits.json`、開発版は各 CI が使うコミット | 対象の版で作例を試し、Cerune の日英リファレンス、website、Luve に渡す資料を更新 |

複数の PR には相手のリンクと検証したコミットを残します。機能を提供する側から統合し、そのコミットを含む版で利用側の試験をやり直すと、動作が変わった箇所をたどれます。
