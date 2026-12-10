# Talks

ad-motsu の登壇・LT資料置き場です。

🌐 一覧ページ: https://ad-motsu.github.io/talks/

## 資料一覧

<!-- TALKS:START -->
| 日付 | イベント | タイトル | 形式 | 資料 |
| --- | --- | --- | --- | --- |
| 2026-12-10 | [yokohama.sre #0](https://yokohama-sre.connpass.com/event/411796/) | [レガシー環境の中でAIをがんばってつかう](./2026/2026-12-10-yokohama-sre-0/) | LT | [フォルダ](./2026/2026-12-10-yokohama-sre-0/) |
<!-- TALKS:END -->

## 構成

```
talks/
├── _data/talks.yml        # 資料一覧の元データ（ここだけ編集すればOK）
├── _template/README.md    # 発表フォルダ用テンプレート
├── 2026/
│   └── 2026-12-10-event-name/
│       ├── README.md      # 発表ページ（概要・リンク）
│       └── slides.pdf     # スライド本体
├── index.html             # GitHub Pages の一覧ページ
└── scripts/update_readme.py
```

## 資料の追加手順

1. `_template/` をコピーして `年/YYYY-MM-DD-イベント名/` フォルダを作る
2. `README.md` に本文を書く（画像は `images/` に置き、alt に内容を書く）。スライドPDFがあれば一緒に置く
3. `_data/talks.yml` に1件追加する
4. push する
   - README の「資料一覧」は GitHub Actions が自動更新
   - 一覧ページは GitHub Pages が自動で再ビルド

### 1ページ資料とAI用テキスト

- 各フォルダの `README.md` が、そのまま1ページの資料（文字と画像を縦に流す形）になります
- ページ上部の「🖥 発表モード」で文字が大きくなり、Space / → で見出しごとに送れます
- 同じフォルダの `llm.txt` は README.md の中身をそのまま出すテキスト版です。「📋 AI用テキストをコピー」でAIに貼り付けられます
- 全資料の目次は https://ad-motsu.github.io/talks/llms.txt

Speaker Deck や Docswell にだけ置いている資料は、フォルダを作らず `talks.yml` に `slides:` のURLだけ書けば一覧に載ります。

手元で README を更新する場合は `python3 scripts/update_readme.py`（要 PyYAML）。

## 注意

- 公開リポジトリです。社内情報・顧客名・内部URL・アカウントIDなどが写り込んでいないか確認してから置いてください。
- 資料の著作権は作者に帰属します。
