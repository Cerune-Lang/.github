# Cerune-Lang の公開リポジトリ

[English](projects.en.md) · [関係図と開発手順](workflows.ja.md) · [Organization](https://github.com/Cerune-Lang)

名前から各プロジェクトの README を開けます。そこに書かれたツールと設定を用意し、各リポジトリのルートでコマンドを試してください。パスの例は手元の実行ファイルに置き換えます。

![Cerune と公開プロジェクトを用途別にたどる全体図](diagrams/projects.ja.png)

## 言語・編集・観測

| リポジトリ | 役割 | 試し方・開発時の確認 |
| --- | --- | --- |
| [Cerune](https://github.com/Cerune-Lang/Cerune) | `.ceru` を型検査し、HIR・MIR・SSA・VM で実行。生成コードと元の式を照合 | `cerune run examples/floating_point.ceru`。処理系の変更は `cargo test --locked --lib` で検査 |
| [Cerune-vscode](https://github.com/Cerune-Lang/Cerune-vscode) | VS Code で構文を色分けし、スニペットを挿入 | フォルダを VS Code で開き、`F5` で起動したウィンドウで `.ceru` を開く |
| [Tint-St](https://github.com/Cerune-Lang/Tint-St) | Tint\* でソースと生成したコード、実行結果を並べて比較 | [ブラウザ版](https://tint.hokutaka.dev/)で試す。デスクトップ版は `npm ci` の後に `npm run tauri dev` |

## 実行結果の検証

| リポジトリ | 役割 | 試し方・開発時の確認 |
| --- | --- | --- |
| [Paletta](https://github.com/Cerune-Lang/Paletta) | 登録したソースとコンパイラを照合し、出力や停止位置を記録・再現 | `examples/plan.json` の `array` を `verify` で記録し、`replay` で再実行 |
| [Luve](https://github.com/Cerune-Lang/Luve) | MCP から手元の資料を検索し、Paletta の作例を名前で実行 | サブモジュールを取得し、`luve-check` で `paletta_cases` を呼ぶ |
| [Parallax](https://github.com/Cerune-Lang/Parallax) | 同じ入力を複数の経路に渡し、計算結果や最初に止まる式の違いを検出 | `python3 scripts/differential.py --binary /path/to/cerune --cases cases` で手元の実行ファイルを指定 |
| [Fracta](https://github.com/Cerune-Lang/Fracta) | 桁あふれや不正な入力で、停止前の出力と診断を検査 | `cerune run cases/checked_overflow.ceru` の停止を確認。回帰試験は `python3 -m unittest discover -s tests -v` |

## 機械語と OS

| リポジトリ | 役割 | 試し方・開発時の確認 |
| --- | --- | --- |
| [Ribune](https://github.com/Cerune-Lang/Ribune) | Cerune 製のコンパイラ Ribuné で整数式を x86-64 命令に変換 | `cerune project test --manifest Cerune.toml --tests Cerune.test.toml --allow-read .` で式の位置と命令を確認 |
| [Sashimi](https://github.com/Cerune-Lang/Sashimi) | Cerune が渡す x86-64 命令からアセンブリや ELF・COFF を生成 | `cargo run --example typed` で命令の組立てを試す |
| [Symnexa](https://github.com/Cerune-Lang/Symnexa) | ELF64 をリンクし、実験用 CI で LiseOS の起動を検査 | `cargo test` でリンク結果を確認 |
| [LiseOS](https://github.com/Cerune-Lang/LiseOS) | Cerune で書いたカーネルを Limine と QEMU で起動 | `bash scripts/iso.sh`、`bash scripts/smoke-qemu.sh --report` の順に実行 |

## 数値計算と実験

| リポジトリ | 役割 | 試し方・開発時の確認 |
| --- | --- | --- |
| [Quantelia](https://github.com/Cerune-Lang/Quantelia) | テンソルの計算を試し、数値を実行経路ごとに比較 | `cerune run examples/observable_numerics.ceru` を `run-vm` でも実行 |
| [Nerune](https://github.com/Cerune-Lang/Nerune) | 機械学習モデルを実験し、Nerune Studio で中間表現や計算状態を表示 | `cargo run --release --manifest-path tools/nerune_studio/Cargo.toml` で Studio を起動 |
| [Cisa](https://github.com/Cerune-Lang/Cisa) | Cerune 製の仮想 CPU で命令列を実行。Paletta でも同じ例を検査 | `cerune project run cpu --manifest Cerune.toml --allow-read . --route vm` で出力を読む |

## アプリとゲーム

| リポジトリ | 役割 | 試し方・開発時の確認 |
| --- | --- | --- |
| [Cordette](https://github.com/Cerune-Lang/Cordette) | Discord のリマインダーを予約し、[Cerune ライブラリ](https://github.com/Cerune-Lang/Cordette/tree/main/packages/discord)で投稿先と通知を確認 | Cerune 0.12.0 で `cerune project run sample --manifest Cerune.toml --allow-read .` を実行。Bot の登録前に試せる |
| [Repolarium](https://github.com/Cerune-Lang/Repolarium) | 複数の Git 作業ディレクトリを読み、Git CLI と libgit2 の結果を照合 | `git.windows.example.json` を参考にテスト用の作業先を登録。`node tests/check.cjs` で検査 |
| [stelle](https://github.com/Cerune-Lang/stelle) | Cerune で書いた RPG。入力に応じて地図や物語が変化 | `cerune run src/main.ceru` で遊び、`python3 scripts/check_browser.py --binary cerune` でブラウザ版を検査 |
| [Tarot](https://github.com/Cerune-Lang/Tarot) | カードを引く処理を Web 版と Windows 版で利用 | Web 版は `scripts/build-data.ps1` と `scripts/build-wasm.ps1` を実行し、`npm test` で検査 |

## 案内と導入

| リポジトリ | 役割 | 試し方・開発時の確認 |
| --- | --- | --- |
| [website](https://github.com/Cerune-Lang/website) | 本体の仕様書と作例から、日英の学習ページを作成 | `npm ci`、`npm run dev` の後、サーバーを止めて `npm run verify` |
| [setup-cerune](https://github.com/Cerune-Lang/setup-cerune) | GitHub Actions で公開キットの SHA-256 を確かめて CLI を導入 | `kits.json` で対応版を確認。`node --test test/setup.test.cjs` で導入手順を検査 |
| [.github](https://github.com/Cerune-Lang/.github) | Organization の案内、共同開発の手順、Issue と PR のひな形を管理 | [図の更新手順](../README.md)から一覧と図を更新 |
