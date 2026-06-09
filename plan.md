# ポモドーロタイマー - 段階的実装計画

このドキュメントは、ポモドーロタイマー Web アプリケーション実装の段階的な実装計画を定義しています。
アーキテクチャ設計書および機能一覧に基づいて、5つの Phase に分けて実装を進めます。

---

## 📋 概要

UI モックアップで示されているように、このアプリは以下 3 つの主要部分から構成されています：

1. **タイマー表示**（円形プログレスバー + 時間表示）
2. **コントロールボタン**（開始・リセット）
3. **統計情報パネル**（今日の進捗）

これを実現するために、**Phase 0（準備）→ Phase 1～5（本実装）** という段階的アプローチを採用します。

---

## 🎯 Phase 0: 基盤・環境構築（1-2 時間）

### 目標
最小限の立ち上げで、全体的な動作確認まで完了

### 実装内容
- [ ] プロジェクト構造の作成
  - [ ] `pomodoro/` パッケージディレクトリ作成
  - [ ] `tests/` テストディレクトリ作成
  - [ ] `static/` と `templates/` ディレクトリ作成
  - [ ] 各種 `__init__.py` ファイル配置

- [ ] Flask アプリの最小実装（エンドポイント 1 つ）
  - [ ] `app.py` - Flask エントリポイント
  - [ ] `config.py` - 開発/テスト/本番設定
  - [ ] ルートエンドポイント (`GET /`)

- [ ] 依存パッケージ定義
  - [ ] `requirements.txt` - 本体パッケージ
  - [ ] `requirements-dev.txt` - テスト・開発用パッケージ

- [ ] テンプレート・静的ファイル構造
  - [ ] `templates/index.html` - 静的ホームページ
  - [ ] `static/css/style.css` - スタイルシート（スケルトン）
  - [ ] `static/js/app.js` - JavaScript（スケルトン）

- [ ] テスト環境構築
  - [ ] `pytest.ini` - pytest 設定
  - [ ] `tests/conftest.py` - フィクスチャ・環境設定

### 成果物
- HTML ホームページが表示される（タイマーは静的表示のみ）
- ディレクトリ構造が完成
- テスト実行環境が整備される

### テスト戦略
手動確認：ブラウザで `http://localhost:5000/` にアクセスしてホームページが表示されること

---

## 🎯 Phase 1: バックエンド基盤 + Model 層（3-4 時間）

### 目標
ドメイン層の実装、テスト駆動開発で基盤を作る

### 実装内容

#### Model 層実装
- [x] `pomodoro/models/session.py` - Session モデル
  - [x] `__init__()` - 初期化
  - [x] `start(start_time)` - セッション開始
  - [x] `stop(end_time)` - セッション終了
  - [x] `get_duration()` - 実際の作業時間（秒）計算

- [x] `pomodoro/models/statistics.py` - Statistics モデル
  - [x] 統計情報データ構造定義
  - [x] 統計計算用メソッド

#### ユーティリティ実装
- [x] `pomodoro/utils/time_utils.py` - 時間計算ユーティリティ
  - [x] `format_time(seconds)` - MM:SS 形式へ変換
  - [x] `get_today_date()` - 本日の日付取得
  - [x] `seconds_to_minutes(seconds)` - 秒を分に変換

#### ユニットテスト実装（52 テスト実装済み）
- [x] `tests/unit/test_session_model.py`
  - [x] `test_session_creation()` - セッション生成テスト
  - [x] `test_session_start()` - 開始時刻記録テスト
  - [x] `test_session_stop()` - 終了時刻記録テスト
  - [x] `test_session_duration_calculation()` - 時間計算テスト

- [x] `tests/unit/test_statistics_model.py`
  - [x] `test_statistics_creation()` - 統計情報生成テスト
  - [x] `test_add_session()` - セッション追加テスト
  - [x] `test_get_total_minutes()` - 累積時間計算テスト
  - [x] `test_get_average_session_time()` - 平均時間計算テスト
  - [x] `test_get_current_streak()` - ストリーク計算テスト
  - [x] `test_to_dict()` - 辞書変換テスト

- [x] `tests/unit/test_time_utils.py`
  - [x] `test_format_time_mm_ss()` - MM:SS フォーマットテスト
  - [x] `test_seconds_to_minutes()` - 秒→分変換テスト
  - [x] `test_get_today_date()` - 日付取得テスト
  - [x] `test_parse_time_string()` - 時間文字列パーステスト

- [x] `tests/conftest.py` - pytest フィクスチャ
  - [x] `temp_db` - テスト用一時 DB フィクスチャ
  - [x] `reset_env` - 環境リセットフィクスチャ

### 成果物
```
1.pomodoro/
├── config.py
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
├── pomodoro/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── session.py
│   │   └── statistics.py
│   └── utils/
│       ├── __init__.py
│       └── time_utils.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    └── unit/
        ├── __init__.py
        ├── test_session_model.py
        ├── test_statistics_model.py
        └── test_time_utils.py
```

### テスト結果
- **実装済みテスト**: 52 個
- **テストパス**: 100% (52/52 passed)
- **カバレッジ**: 95% ✅ (目標: 90% 以上)
- **実行時間**: 0.20 秒

---

## 🎯 Phase 2: Service 層 + Repository 層（4-5 時間）

### 目標
ビジネスロジック実装、DB 連携

### 実装内容

#### Service 層実装
- [ ] `pomodoro/services/session_service.py` - SessionService
  - [ ] `__init__(repository, time_provider)` - DI コンストラクタ
  - [ ] `create_work_session()` - 作業セッション作成
  - [ ] `create_break_session()` - 休憩セッション作成
  - [ ] `complete_session(session_id)` - セッション完了
  - [ ] `get_today_stats()` - 本日統計取得

- [ ] `pomodoro/services/stats_service.py` - StatsService
  - [ ] `calculate_stats(sessions)` - 統計計算
  - [ ] `get_completed_count(sessions)` - 完了数計算
  - [ ] `get_total_minutes(sessions)` - 累積時間計算

#### Repository 層実装
- [ ] `pomodoro/repositories/session_repository.py` - SessionRepository
  - [ ] `__init__(db_path)` - DB 初期化
  - [ ] `save(session)` - セッション保存
  - [ ] `get(session_id)` - セッション取得
  - [ ] `get_today_sessions()` - 本日セッション一覧取得
  - [ ] `create_table()` - テーブル作成

#### DB 設計
- [ ] SQLite スキーマ定義
  - [ ] `sessions` テーブル
    - `id` (PRIMARY KEY)
    - `session_type` (work/break)
    - `start_time` (TIMESTAMP)
    - `end_time` (TIMESTAMP)
    - `completed` (BOOLEAN)
    - `created_at` (TIMESTAMP)

#### ユニットテスト実装（10+ テスト）
- [ ] `tests/unit/test_session_service.py`
  - [ ] `test_create_work_session()` - 作業セッション作成テスト
  - [ ] `test_complete_session()` - セッション完了テスト
  - [ ] `test_get_today_stats()` - 統計取得テスト

- [ ] `tests/unit/test_stats_service.py`
  - [ ] `test_calculate_stats()` - 統計計算テスト
  - [ ] `test_completed_count()` - 完了数計算テスト

#### 統合テスト実装
- [ ] `tests/integration/test_repository.py`
  - [ ] `test_save_and_retrieve()` - 保存・取得テスト
  - [ ] `test_get_today_sessions()` - 本日セッション取得テスト
  - [ ] メモリ DB（`:memory:`）を使用した統合テスト

### 成果物
```
pomodoro/
├── models/
│   ├── session.py
│   └── statistics.py
├── services/
│   ├── session_service.py
│   └── stats_service.py
├── repositories/
│   └── session_repository.py
└── utils/
    └── time_utils.py

tests/
├── conftest.py
├── unit/
│   ├── test_session_model.py
│   ├── test_session_service.py
│   ├── test_stats_service.py
│   └── test_time_utils.py
└── integration/
    └── test_repository.py
```

### テスト戦略
- ユニット + 統合テスト（全体で 20+ テスト）
- Mock Repository を使用したサービステスト
- メモリ DB での統合テスト
- カバレッジ目標：85% 以上

---

## 🎯 Phase 3: API 層（2-3 時間）

### 目標
Flask エンドポイント実装

### 実装内容

#### Tier 1（必須）
- [ ] `pomodoro/api/blueprints.py` - API ブループリント
  - [ ] `POST /api/session/start` - セッション開始
    - リクエスト：`{session_type: "work" | "break"}`
    - レスポンス：`{session_id, start_time}`
  
  - [ ] `POST /api/session/stop` - セッション終了
    - リクエスト：`{session_id}`
    - レスポンス：`{duration, completed}`
  
  - [ ] `GET /api/stats/today` - 本日統計取得
    - レスポンス：`{completed_sessions, total_minutes, sessions}`

#### Tier 2（重要）
- [ ] `POST /api/session/reset` - タイマーリセット
  - リクエスト：`{session_id}`
  - レスポンス：`{status}`

- [ ] `GET /api/sessions/today` - 本日セッション一覧
  - レスポンス：セッションリスト

#### エラーハンドリング
- [ ] 400 Bad Request - 不正なリクエスト
- [ ] 404 Not Found - セッション非存在
- [ ] 500 Internal Server Error - サーバーエラー
- [ ] JSON エラーレスポンス形式

#### App 統合
- [ ] `app.py` で API ブループリント登録
- [ ] CORS 設定（必要に応じて）

#### 統合テスト実装
- [ ] `tests/integration/test_api_endpoints.py`
  - [ ] `test_session_start_endpoint()` - セッション開始 API テスト
  - [ ] `test_session_stop_endpoint()` - セッション終了 API テスト
  - [ ] `test_get_today_stats_endpoint()` - 統計取得 API テスト
  - [ ] `test_error_handling()` - エラーハンドリングテスト

### 成果物
```
pomodoro/
├── api/
│   └── blueprints.py
└── ... (既存)

tests/
└── integration/
    ├── test_repository.py
    └── test_api_endpoints.py
```

### テスト戦略
- 統合テスト（Flask テストクライアント使用）
- Postman や curl で動作確認可能
- カバレッジ目標：80% 以上

---

## 🎯 Phase 4: フロントエンド基本実装（4-5 時間）

### 目標
UI の動作実装（UI デザインは簡略）

### 実装内容

#### Tier 1（必須）
- [ ] `templates/index.html` - HTML テンプレート
  - [ ] タイマー表示エリア（MM:SS）
  - [ ] 開始・リセットボタン
  - [ ] 統計情報表示エリア

- [ ] `static/css/style.css` - スタイルシート
  - [ ] 基本レイアウト（Flexbox/Grid）
  - [ ] ボタンスタイル
  - [ ] タイマー表示領域のスタイル
  - [ ] レスポンシブ対応（mobile-first）

- [ ] `static/js/app.js` - JavaScript
  - [ ] `PomodoroTimer` クラス実装
  - [ ] タイマー初期化（1500 秒 = 25 分）
  - [ ] `start()` - API 呼び出し + タイマー開始
  - [ ] `stop()` - API 呼び出し + タイマー停止
  - [ ] `reset()` - タイマーリセット
  - [ ] `tick()` - 1 秒ごとのカウントダウン
  - [ ] `updateDisplay()` - UI 更新
  - [ ] `formatTime()` - MM:SS フォーマット

- [ ] API 通信実装（fetch）
  - [ ] `POST /api/session/start` 呼び出し
  - [ ] `POST /api/session/stop` 呼び出し
  - [ ] `GET /api/stats/today` 呼び出し
  - [ ] エラーハンドリング（alert または UI 表示）

- [ ] 統計情報のリアルタイム更新
  - [ ] 完了セッション数表示
  - [ ] 累積作業時間表示

#### Tier 2（UI の改善）
- [ ] 円形プログレスバー（SVG）
  - [ ] SVG 円形バー実装
  - [ ] アニメーション付き進捗表示
  - [ ] パーセンテージ表示

- [ ] セッション完了後の自動進行
  - [ ] 作業 → 休憩 → 作業の自動切り替え

- [ ] セッション一覧表示
  - [ ] テーブル形式で本日のセッション表示

- [ ] ボタン状態管理
  - [ ] 実行中のボタン有効/無効切り替え

### 成果物
```
static/
├── css/
│   └── style.css
└── js/
    └── app.js

templates/
└── index.html
```

### テスト戦略
手動確認：
- ブラウザで `http://localhost:5000/` にアクセス
- 開始ボタンをクリック → タイマーが減少
- リセットボタンをクリック → タイマーが初期値に戻る
- 統計情報が正しく表示される

---

## 🎯 Phase 5: 拡張機能 + 最適化（3-4 時間）

### 目標
ユーザー体験を高める機能

### 実装内容

#### Tier 1（推奨）
- [ ] セッション一時停止・再開
  - [ ] `POST /api/session/pause` - 一時停止 API
  - [ ] `POST /api/session/resume` - 再開 API
  - [ ] UI に一時停止・再開ボタン

- [ ] ユーザー設定
  - [ ] `GET /api/settings` - 設定取得 API
  - [ ] `POST /api/settings` - 設定変更 API
  - [ ] 作業時間・休憩時間のカスタマイズ
  - [ ] ローカルストレージでの設定保存

- [ ] 基本テスト
  - [ ] 新機能のユニット・統合テスト

#### Tier 2（オプション）
- [ ] ダークモード対応
  - [ ] CSS カスタムプロパティで実装
  - [ ] ローカルストレージで保存

- [ ] セッション削除機能
  - [ ] `DELETE /api/session/<session_id>` API
  - [ ] UI 削除ボタン

- [ ] 統計グラフ表示
  - [ ] Chart.js インテグレーション
  - [ ] 日別・週別集計グラフ

- [ ] 通知機能
  - [ ] Web Notifications API
  - [ ] セッション終了通知
  - [ ] 休憩終了通知

### テスト戦略
統合テスト + E2E テスト

### カバレッジ目標
- 80% 以上

---

## 📊 実装粒度の指針

### 各 Phase での推奨粒度

| Phase | 粒度 | 実装単位 | テスト戦略 |
|-------|------|--------|----------|
| 0 | **大粒度** | 全体構造 | 手動確認 |
| 1 | **小粒度** | Model クラス | ユニットテスト |
| 2 | **中粒度** | Service + Repository | ユニット + 統合テスト |
| 3 | **中粒度** | API エンドポイント | 統合テスト |
| 4 | **大粒度** | JS コンポーネント | 手動確認 |
| 5 | **小粒度** | 機能ごと | 統合テスト |

---

## 🔄 段階間の依存関係

```
Phase 0（準備）
   ↓
Phase 1（Model層 - 独立）
   ↓
Phase 2（Service層 - Phase 1 依存）
   ↓
Phase 3（API層 - Phase 2 依存）
   ↓
Phase 4（フロント - Phase 3 依存）
   ↓
Phase 5（拡張）
```

---

## 🎬 実装の推奨順序（各 Phase 内）

各 Phase で以下の順序で進めることをお勧めします：

1. **テスト定義** → `tests/` 配下にテストファイル作成
2. **実装** → 対応する機能を実装
3. **テスト実行** → pytest で検証
4. **リファクタリング** → 必要に応じて調整
5. **次の層へ** → 次の層へ進む

---

## 📋 実装チェックリスト例（Phase 1）

### Session モデル実装チェック
- [ ] `pomodoro/models/session.py` ファイル作成
- [ ] `Session` クラス定義
- [ ] `__init__()` メソッド実装
- [ ] `start(start_time)` メソッド実装
- [ ] `stop(end_time)` メソッド実装
- [ ] `get_duration()` メソッド実装
- [ ] ユニットテスト実装（最低 4 テスト）
- [ ] pytest 実行確認（全テスト合格）

### Statistics モデル実装チェック
- [ ] `pomodoro/models/statistics.py` ファイル作成
- [ ] データ構造定義
- [ ] ユニットテスト実装
- [ ] pytest 実行確認

### ユーティリティ実装チェック
- [ ] `pomodoro/utils/time_utils.py` ファイル作成
- [ ] `format_time()` 関数実装
- [ ] `get_today_date()` 関数実装
- [ ] ユニットテスト実装（最低 3 テスト）
- [ ] pytest 実行確認

### テスト環境チェック
- [ ] `tests/conftest.py` 作成
- [ ] フィクスチャ定義
- [ ] pytest 実行確認

---

## ⏱️ 推定所要時間

| Phase | 目安時間 | 実績 |
|-------|---------|------|
| Phase 0 | 1-2 時間 | - |
| Phase 1 | 3-4 時間 | - |
| Phase 2 | 4-5 時間 | - |
| Phase 3 | 2-3 時間 | - |
| Phase 4 | 4-5 時間 | - |
| Phase 5 | 3-4 時間 | - |
| **合計** | **17-23 時間** | - |

---

## 📌 実装開始前の確認事項

1. **Python バージョン**: 3.9 以上推奨
2. **仮想環境**: 環境構築前に確認
3. **依存パッケージ**: requirements.txt を参照
4. **エディタ**: VS Code で Python 拡張機能をインストール

---

## 🚀 次のステップ

**今すぐ始めるなら：**

1. **Phase 0 の実装** （約 15 分）
   → プロジェクト構造を作成し、ホームページを表示

2. **Phase 1 の開始** （次のセッション 1-2 時間）
   → Session モデルとテストで基盤を作成

3. **段階的に Phase 2→3→4→5** へ進む

このアプローチにより：
- ✅ テストを通じた品質確保
- ✅ 各段階で動作確認可能
- ✅ 機能追加時の回帰防止
- ✅ コードの保守性向上

---

**作成日**: 2026-06-09  
**バージョン**: 1.0
