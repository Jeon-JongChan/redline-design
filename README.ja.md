<p align="center">
  <a href="README.md">English</a> | <a href="README.ko.md">한국어</a> | <strong>日本語</strong> | <a href="README.zh.md">简体中文</a>
</p>

# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

ゲーム制作において、テキストプロンプトだけでは伝えにくい2Dアート（スプライト・テクスチャ・UI・コンセプトアート）や3Dモデルのシルエット・比率を、**赤ペン添削**でAIエージェントに伝えるための**サーバー不要・単一HTMLワークベンチ＆AIエージェントスキル**です。

---

## 主な機能

1. **サーバー不要の単一HTMLワークベンチ (`templates/workbench.html`)**
   - ローカルサーバーやビルド手順は不要です。
   - **編集・ブラッシュアップ・差し替えモード (`edit`)**: AIエージェントが既存の2D/3Dアセットをスキャン（コード生成モデルはファイルへ書き出し）し、`.redline/workbench.html` に自動埋め込みするため、ファイルを開くだけですぐに作業できます。
   - **新規作成モード (`create`)**: 白紙の2Dスケッチキャンバスから直接開始します。
2. **Three.js 3Dビューア＆自動四面図 (Front / Back / Side / Top)**
   - `.glb` / `.gltf` / `.obj` を読み込み、リファレンス画像がない3Dモデルには**正面・背面・側面・上面の2×2正投影シート**を自動生成し、ワンクリックで赤ペンキャンバスへ送れます。
3. **レイヤー分離2D赤ペンキャンバス**
   - 背景と赤ペン注釈レイヤーを分離。ブラシ(`B`)、矢印(`A`)、矩形(`R`)、楕円(`C`)、テキストメモ(`T`)、消しゴム(`E`)、Undo/Redo(`Ctrl+Z`/`Ctrl+Y`)に対応。
4. **2つのリクエスト送信方式**
   - **AIエージェントへ送信**: `.redline/requests/<id>/` に `composite.png`、`markup_only.png`、`request.json` を保存し、エージェント用指示文をコピーします。
   - **外部API直接呼び出し**: Gemini Image、OpenAI Images Edits、Meshy、Tripo3D、Custom REST に対応（APIキーはブラウザの `localStorage` のみに保存）。
5. **主要ゲームエンジン＆DCC書き出し + Blender連携**
   - **3D (`.glb`, `.gltf`, `.obj`, `.stl`)**: **Unity** (1m・Z反転)、**Unreal Engine 5** (1m=100cm)、**Godot 4** (ネイティブ `.glb`)、**Roblox Studio** (`3.57` Studsワンクリック)、**Three.js / Babylon.js / WebGL**、**Blender / DCC連携** (ピボット保持・`manifest.json`メタデータ管理)、**3Dプリント / CAD** (Z-Up `.stl`)。
   - **2D (`.png`, `.webp`)**: 元サイズまたは2のべき乗解像度 (`64`〜`4096`)、合成/背景のみ/赤ペンマスクのみ選択可能。

---

## インストールと使い方

1. このリポジトリをAIエージェントのスキルディレクトリ（例: `~/.gemini/config/skills/redline-design`）に配置します。
2. キャラクターやアセットの作成・修正・差し替え時に `redline-design` スキルを呼び出すと、`.redline/workbench.html` が自動生成されます。
3. 単体で試す場合は [`templates/workbench.html`](templates/workbench.html) を Chrome または Edge で開いてください。
