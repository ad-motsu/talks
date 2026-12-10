# Talks

ad-motsu の登壇・LT資料置き場です。

🌐 一覧ページ: https://ad-motsu.github.io/talks/

## 資料一覧

<!-- TALKS:START -->
_まだ資料はありません。_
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
2. スライド（`slides.pdf` など）を置き、`README.md` を書き換える
3. `_data/talks.yml` に1件追加する
4. push する
   - README の「資料一覧」は GitHub Actions が自動更新
   - 一覧ページは GitHub Pages が自動で再ビルド

Speaker Deck や Docswell にだけ置いている資料は、フォルダを作らず `talks.yml` に `slides:` のURLだけ書けば一覧に載ります。

手元で README を更新する場合は `python3 scripts/update_readme.py`（要 PyYAML）。

## 注意

- 公開リポジトリです。社内情報・顧客名・内部URL・アカウントIDなどが写り込んでいないか確認してから置いてください。
- 資料の著作権は作者に帰属します。
