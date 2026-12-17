# Cerune-Lang

日本語 | [English](README.en.md)

[全プロジェクトの役割と試し方](docs/projects.ja.md) · [連携図と開発手順](docs/workflows.ja.md) · [参加方法](CONTRIBUTING.md) · [脆弱性の報告](SECURITY.md)

![Cerune と公開プロジェクトを用途別にたどる全体図](docs/diagrams/projects.ja.png)

## 案内を更新する

[Organization のトップ](profile/README.md)は `profile/` にあります。公開リポジトリが増えたら、日英の `docs/projects.*.md` と `docs/diagrams/projects.*.mmd` に名前を加え、実際の使い方を表に書きます。受け渡すファイルや呼出し順を変えたときは `docs/workflows.*.md` と対応する図も更新します。

[Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) を使い、変更した原稿と同じ名前の PNG を作ります。次の例は日本語の全体図です。

```sh
mmdc -i docs/diagrams/projects.ja.mmd -o docs/diagrams/projects.ja.png -c docs/diagrams/mermaid.json -w 1500 -s 2 -b "#f7fbff"
```

Mermaid CLI 11.16.0 と日本語フォントを使って描画しました。原稿と画像を一緒に確認し、見出しと矢印が重ならずに読めることを確かめてください。[CI](.github/workflows/community.yml) で公開一覧との照合を行います。
