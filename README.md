# 📄 Markdown変換ツール（Markdown to HTML Converter）

このプログラムは、Markdownファイル（.md）をHTMLファイルへ変換するシンプルなコマンドラインツールです。  

---

## 🎮 機能一覧

このツールでは、以下の処理が実行できます：

- **markdown**：MarkdownファイルをHTMLファイルに変換する  

---

## 🧩 使用方法

### 1. Python を実行できる環境を用意  
Python 3.12.3 が必要です。

### 2. 必要ライブラリをインストール  

```bash
pip install markdown
```
### 3. プログラムを実行
ターミナルで以下を実行
```bash
python file-converter.py <command> [arguments...]
```

## 🛠 コマンド詳細
markdown（Markdown → HTML 変換）
入力されたMarkdownファイルをHTMLに変換し、指定したファイルへ出力します。
```bash
python file-converter.py markdown <inputpath> <outputpath>
```
実行例
```bash
python file-converter.py markdown sample.md test.html
```
