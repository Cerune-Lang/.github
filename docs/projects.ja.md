# Cerune-Lang プロジェクト一覧

[English](projects.en.md) · [Organizationへ戻る](https://github.com/Cerune-Lang)

現在公開しているリポジトリの案内です。機能や使い方は各リポジトリのREADMEを参照してください。

## 言語と開発ツール

| リポジトリ | 内容 |
| --- | --- |
| [Cerune](https://github.com/Cerune-Lang/Cerune) | 静的型付け言語。HIR・MIR・SSA・VM での実行と複数形式のコード生成 |
| [setup-cerune](https://github.com/Cerune-Lang/setup-cerune) | GitHub Actions で配布済みの Cerune を検証し、PATH に追加 |
| [Luve](https://github.com/Cerune-Lang/Luve) | MCP クライアントで手元の仕様書を検索し、登録した作例を Paletta で検証 |
| [Sashimi](https://github.com/Cerune-Lang/Sashimi) | x86-64命令、アセンブリ、ELF/COFFオブジェクトの生成 |
| [Symnexa](https://github.com/Cerune-Lang/Symnexa) | Cerune・Sashimiのオブジェクトを結合する実験的なELF64リンカ |
| [Repolarium](https://github.com/Cerune-Lang/Repolarium) | 複数の作業ディレクトリでブランチ名と変更件数を読み、Git CLI と libgit2 の結果を照合 |
| [Tint*](https://github.com/Cerune-Lang/Tint-St) | Ceruneの中間表現・生成コード・実行結果を表示 |
| [Cerune-vscode](https://github.com/Cerune-Lang/Cerune-vscode) | VS CodeのCerune構文色分け・スニペット |

## 検証

| リポジトリ | 内容 |
| --- | --- |
| [Paletta](https://github.com/Cerune-Lang/Paletta) | HIR・MIR・SSA・VM の出力と停止位置を期待値と照合し、結果を記録・再現 |
| [Parallax](https://github.com/Cerune-Lang/Parallax) | IR、MIR、VMなどの実行結果を比較する差分テスト |
| [Fracta](https://github.com/Cerune-Lang/Fracta) | Ceruneの実行時安全性チェックを調べる研究用テスト |

## ライブラリとアプリ

| リポジトリ | 内容 |
| --- | --- |
| [Quantelia](https://github.com/Cerune-Lang/Quantelia) | 数値計算ライブラリの実験 |
| [Nerune](https://github.com/Cerune-Lang/Nerune) | Cerune向け機械学習ライブラリの実験 |
| [Cisa](https://github.com/Cerune-Lang/Cisa) | Ceruneで実装した小さな仮想CPU |
| [stelle](https://github.com/Cerune-Lang/stelle) | Ceruneで制作するCLI RPG |
| [Tarot](https://github.com/Cerune-Lang/Tarot) | Ceruneで制作するタロット占いアプリ（Web・Windows） |
| [LiseOS](https://github.com/Cerune-Lang/LiseOS) | Cerune製カーネルをLimineで起動するx86-64/QEMU実験 |

## サイト

- [website](https://github.com/Cerune-Lang/website) — [Ceruneのドキュメントサイト](https://cerune.hokutaka.dev/)のソース

各プロジェクトは開発中です。実装済み機能と予定は各リポジトリの説明を優先してください。
