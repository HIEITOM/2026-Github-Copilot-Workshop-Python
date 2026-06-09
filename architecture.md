# ポモドーロタイマー Web アプリケーション - アーキテクチャ設計書

## 📋 概要

このドキュメントは、Flask と HTML/CSS/JavaScript を使用したポモドーロタイマー Web アプリケーションの詳細な設計仕様です。テストの容易性と保守性を考慮した階層型アーキテクチャを採用しています。

---

## 1. プロジェクト構成

### 1.1 ディレクトリ構造

```
1.pomodoro/
├── app.py                      # Flask アプリケーション（エントリポイント）
├── config.py                   # 設定ファイル（開発/テスト/本番）
├── requirements.txt            # 本体依存パッケージ
├── requirements-dev.txt        # テスト用依存パッケージ
├── pytest.ini                  # pytest 設定
│
├── pomodoro/                   # メインパッケージ
│   ├── __init__.py
│   ├── models/                 # データモデル層
│   │   ├── __init__.py
│   │   ├── session.py          # Session モデル（POJO）
│   │   └── statistics.py       # 統計情報モデル
│   │
│   ├── services/               # ビジネスロジック層
│   │   ├── __init__.py
│   │   ├── session_service.py  # セッション管理ロジック
│   │   └── stats_service.py    # 統計計算ロジック
│   │
│   ├── repositories/           # データ永続化層
│   │   ├── __init__.py
│   │   └── session_repository.py
│   │
│   ├── api/                    # Flask API層
│   │   ├── __init__.py
│   │   ├── blueprints.py       # API エンドポイント定義
│   │   └── decorators.py       # カスタムデコレータ
│   │
│   └── utils/
│       ├── __init__.py
│       └── time_utils.py       # 時間計算ユーティリティ
│
├── tests/                      # テストスイート
│   ├── __init__.py
│   ├── conftest.py             # pytest フィクスチャ・設定
│   ├── unit/                   # ユニットテスト
│   │   ├── test_session_model.py
│   │   ├── test_session_service.py
│   │   ├── test_stats_service.py
│   │   └── test_time_utils.py
│   ├── integration/            # 統合テスト
│   │   └── test_api_endpoints.py
│   └── fixtures/
│       └── sample_data.py
│
├── static/                     # 静的ファイル
│   ├── css/
│   │   └── style.css           # スタイルシート
│   └── js/
│       └── app.js              # フロントエンド JavaScript
│
└── templates/
    └── index.html              # メインページ（Jinja2テンプレート）
```

---

## 2. アーキテクチャ設計

### 2.1 レイヤード・アーキテクチャ

本プロジェクトは、責任を明確に分離した4層構造を採用しています：

```
┌─────────────────────────────┐
│   API層（Flask Blueprints）  │  ← HTTP リクエスト処理
├─────────────────────────────┤
│  Service層（ビジネスロジック）│  ← ドメイン主要ロジック
├─────────────────────────────┤
│ Repository層（データ永続化）  │  ← DB アクセス
├─────────────────────────────┤
│  Model層（ドメインモデル）   │  ← データ構造
└─────────────────────────────┘
```

### 2.2 各層の責務

#### **Model層**
- **目的**: ドメインのデータ構造を定義
- **特徴**: Pure Python クラス、ビジネスロジック最小化
- **テスト**: 容易（外部依存なし）

```python
# pomodoro/models/session.py
class Session:
    def __init__(self):
        self.id = None
        self.start_time = None
        self.end_time = None
        self.session_type = 'work'  # 'work' または 'break'
        self.completed = False
    
    def start(self, start_time):
        """セッションを開始"""
        self.start_time = start_time
    
    def stop(self, end_time):
        """セッションを終了"""
        self.end_time = end_time
        self.completed = True
    
    def get_duration(self):
        """実際の作業時間（秒）を計算"""
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return 0
```

#### **Repository層**
- **目的**: データ永続化の実装詳細を隠蔽
- **特徴**: Service から Repository への依存性注入
- **テスト**: Mock Repository を使用

```python
# pomodoro/repositories/session_repository.py
class SessionRepository:
    def __init__(self, db_path=None):
        self.db_path = db_path or 'sessions.db'
    
    def save(self, session: Session) -> Session:
        """セッションを保存"""
        # DB 保存処理
        pass
    
    def get(self, session_id: int) -> Session:
        """セッションを取得"""
        pass
    
    def get_today_sessions(self) -> list:
        """本日のセッション一覧を取得"""
        pass
```

#### **Service層**
- **目的**: ビジネスロジックを集約
- **特徴**: Model と Repository を使用、ドメインルールを実装
- **テスト**: Mock Repository を注入してテスト

```python
# pomodoro/services/session_service.py
class SessionService:
    def __init__(self, repository, time_provider=None):
        self.repository = repository
        # テスト時に時刻をモック可能
        self.time_provider = time_provider or datetime.now
    
    def create_work_session(self) -> Session:
        """新しい作業セッションを作成"""
        session = Session()
        session.session_type = 'work'
        session.start(self.time_provider())
        return self.repository.save(session)
    
    def complete_session(self, session_id: int) -> Session:
        """セッションを完了"""
        session = self.repository.get(session_id)
        session.stop(self.time_provider())
        return self.repository.save(session)
    
    def get_today_stats(self) -> dict:
        """本日の統計情報を取得"""
        sessions = self.repository.get_today_sessions()
        completed = [s for s in sessions if s.completed]
        total_time = sum(s.get_duration() for s in completed)
        return {
            'completed_sessions': len(completed),
            'total_minutes': int(total_time / 60),
            'sessions': sessions
        }
```

#### **API層**
- **目的**: HTTP リクエスト/レスポンス処理
- **特徴**: 薄い層、ビジネスロジックは Service に委譲
- **テスト**: Flask テストクライアントで統合テスト

```python
# pomodoro/api/blueprints.py
from flask import Blueprint, jsonify, request

api = Blueprint('api', __name__, url_prefix='/api')

@api.route('/session/start', methods=['POST'])
def start_session():
    try:
        session = session_service.create_work_session()
        return jsonify({
            'session_id': session.id,
            'start_time': session.start_time.isoformat()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@api.route('/session/stop', methods=['POST'])
def stop_session():
    try:
        data = request.get_json()
        session = session_service.complete_session(data['session_id'])
        return jsonify({
            'duration': session.get_duration(),
            'completed': session.completed
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@api.route('/stats/today', methods=['GET'])
def get_today_stats():
    stats = session_service.get_today_stats()
    return jsonify(stats), 200
```

---

## 3. ビジネスロジック仕様

### 3.1 セッション管理

#### セッション状態遷移

```
初期状態
   ↓
開始: start_session()
   ↓
実行中 (start_time セット)
   ↓
終了: stop_session()
   ↓
完了 (end_time セット, completed=true)
```

#### セッションタイプ

- **work**: 作業セッション（デフォルト25分）
- **break**: 休憩セッション（デフォルト5分）

### 3.2 統計情報

本日の統計として以下を提供：

| 項目 | 説明 |
|------|------|
| `completed_sessions` | 完了したセッション数 |
| `total_minutes` | 累積作業時間（分） |
| `current_streak` | 連続完了セッション数 |

---

## 4. API 仕様

### 4.1 エンドポイント一覧

| メソッド | パス | 説明 | レスポンス |
|---------|------|------|----------|
| POST | `/api/session/start` | セッション開始 | `{session_id, start_time}` |
| POST | `/api/session/stop` | セッション終了 | `{duration, completed}` |
| POST | `/api/session/reset` | セッションリセット | `{status}` |
| GET | `/api/stats/today` | 本日統計取得 | `{completed_sessions, total_minutes, sessions}` |

### 4.2 レスポンス例

**セッション開始:**
```json
{
  "session_id": 1,
  "start_time": "2026-06-09T10:00:00"
}
```

**本日統計:**
```json
{
  "completed_sessions": 3,
  "total_minutes": 75,
  "sessions": [
    {
      "id": 1,
      "start_time": "2026-06-09T10:00:00",
      "end_time": "2026-06-09T10:25:00",
      "duration": 1500,
      "completed": true
    }
  ]
}
```

---

## 5. フロントエンド設計

### 5.1 主要なコンポーネント

#### **タイマー表示**
- SVG で円形プログレスバー実装
- リアルタイム更新（1秒ごと）

#### **コントロールボタン**
- 開始/停止/リセット
- 各ボタンは相応する API エンドポイントを呼び出し

#### **統計情報パネル**
- 本日の完了セッション数
- 累積作業時間

### 5.2 フロントエンドロジック

```javascript
// static/js/app.js

class PomodoroTimer {
  constructor(initialSeconds = 1500) {
    this.initialSeconds = initialSeconds;
    this.remainingSeconds = initialSeconds;
    this.isRunning = false;
    this.sessionId = null;
  }

  async start() {
    // API 呼び出し
    const response = await fetch('/api/session/start', {
      method: 'POST'
    });
    const data = await response.json();
    this.sessionId = data.session_id;
    this.isRunning = true;
    this.startInterval();
  }

  async stop() {
    this.isRunning = false;
    clearInterval(this.intervalId);
    // API 呼び出し
    await fetch('/api/session/stop', {
      method: 'POST',
      body: JSON.stringify({ session_id: this.sessionId })
    });
  }

  tick() {
    if (this.remainingSeconds > 0) {
      this.remainingSeconds--;
      this.updateDisplay();
    } else {
      this.stop();
    }
  }

  startInterval() {
    this.intervalId = setInterval(() => this.tick(), 1000);
  }

  updateDisplay() {
    // UI 更新
    document.getElementById('timer').textContent = 
      this.formatTime(this.remainingSeconds);
  }

  formatTime(seconds) {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  }
}
```

---

## 6. テスト戦略

### 6.1 テスト構成

```
Unit Tests (高速)
    ↓
Integration Tests (中速)
    ↓
E2E Tests (低速 - 必要に応じて)
```

### 6.2 ユニットテスト

**目的**: 個別コンポーネントの動作検証

```python
# tests/unit/test_session_service.py
import pytest
from datetime import datetime
from unittest.mock import Mock
from pomodoro.services.session_service import SessionService
from pomodoro.models.session import Session

@pytest.fixture
def mock_repository():
    return Mock()

@pytest.fixture
def session_service(mock_repository):
    return SessionService(mock_repository)

def test_create_work_session(session_service, mock_repository):
    """新規作業セッション作成のテスト"""
    # Arrange
    session = Session()
    mock_repository.save.return_value = session
    
    # Act
    result = session_service.create_work_session()
    
    # Assert
    assert result.session_type == 'work'
    mock_repository.save.assert_called_once()

def test_session_duration_calculation(session_service, mock_repository):
    """セッション期間の計算テスト"""
    # Arrange
    session = Session()
    start_time = datetime(2026, 6, 9, 10, 0, 0)
    end_time = datetime(2026, 6, 9, 10, 25, 0)
    session.start(start_time)
    session.stop(end_time)
    
    # Act & Assert
    assert session.get_duration() == 1500  # 25分 = 1500秒
```

### 6.3 統合テスト

**目的**: API エンドポイント全体の動作検証

```python
# tests/integration/test_api_endpoints.py
import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app('testing')
    with app.test_client() as test_client:
        yield test_client

def test_session_start_endpoint(client):
    """セッション開始エンドポイントのテスト"""
    response = client.post('/api/session/start')
    assert response.status_code == 200
    data = response.get_json()
    assert 'session_id' in data
    assert 'start_time' in data

def test_session_stop_endpoint(client):
    """セッション終了エンドポイントのテスト"""
    # セッション開始
    start_response = client.post('/api/session/start')
    session_id = start_response.get_json()['session_id']
    
    # セッション終了
    stop_response = client.post('/api/session/stop',
        json={'session_id': session_id})
    assert stop_response.status_code == 200
    data = stop_response.get_json()
    assert 'duration' in data
```

### 6.4 テスト設定ファイル

```python
# tests/conftest.py
import pytest
import sys
from pathlib import Path

# プロジェクトパスを追加
sys.path.insert(0, str(Path(__file__).parent.parent))

@pytest.fixture
def temp_db(tmp_path):
    """テスト用一時データベース"""
    db_path = tmp_path / "test.db"
    return str(db_path)

@pytest.fixture(autouse=True)
def reset_env(monkeypatch):
    """各テスト前に環境をリセット"""
    monkeypatch.setenv('FLASK_ENV', 'testing')
```

```ini
# pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --cov=pomodoro --cov-report=html
markers =
    unit: Unit tests
    integration: Integration tests
```

---

## 7. 技術スタック

### 7.1 バックエンド

| コンポーネント | 技術 |
|-------------|------|
| フレームワーク | Flask 2.x |
| セッション管理 | Flask-Session |
| DB/永続化 | SQLite / SQLAlchemy（必要に応じて） |
| テスト | pytest, pytest-cov |

### 7.2 フロントエンド

| コンポーネント | 技術 |
|-------------|------|
| マークアップ | HTML5 |
| スタイル | CSS3 |
| スクリプト | Vanilla JavaScript（ES6+） |
| HTTP通信 | Fetch API |

### 7.3 開発・デプロイ

| 用途 | ツール |
|------|--------|
| 本番サーバー | Gunicorn |
| ホスティング | Docker / Heroku（オプション） |
| ライブリロード | Flask の開発サーバー |

---

## 8. 依存性管理

### 8.1 requirements.txt（本体）

```
Flask==2.3.0
Flask-Session==0.5.0
python-dateutil==2.8.2
```

### 8.2 requirements-dev.txt（開発・テスト）

```
pytest==7.4.0
pytest-cov==4.1.0
pytest-mock==3.11.1
pytest-flask==1.2.0
```

---

## 9. 実装フェーズ

### Phase 1: 基盤構築
- [ ] プロジェクト構造の作成
- [ ] Flask アプリケーションのセットアップ
- [ ] 基本的なテンプレート作成

### Phase 2: Model & Service 層
- [ ] Session、Statistics モデルの実装
- [ ] SessionService、StatsService の実装
- [ ] ユニットテスト作成

### Phase 3: Repository & API 層
- [ ] SessionRepository の実装
- [ ] Flask API エンドポイント作成
- [ ] 統合テスト作成

### Phase 4: フロントエンド
- [ ] HTML/CSS/JavaScript 実装
- [ ] タイマーロジック実装
- [ ] UI/UX 改善

### Phase 5: テスト・最適化
- [ ] テストカバレッジ 80% 以上を目指す
- [ ] パフォーマンス最適化
- [ ] ドキュメント完成

---

## 10. 設定管理

### 10.1 config.py

```python
import os

class Config:
    """基本設定"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key')
    SESSION_TYPE = 'filesystem'

class DevelopmentConfig(Config):
    """開発環境"""
    DEBUG = True
    TESTING = False
    DATABASE = 'pomodoro.db'

class TestingConfig(Config):
    """テスト環境"""
    DEBUG = True
    TESTING = True
    DATABASE = ':memory:'

class ProductionConfig(Config):
    """本番環境"""
    DEBUG = False
    TESTING = False
    DATABASE = os.getenv('DATABASE_URL')

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
```

---

## 11. 注意事項

### 11.1 設計上の考慮点

- **テスト優先**: 各層が独立してテスト可能な設計
- **責務分離**: 層ごとに明確な責任を定義
- **依存性注入**: Service に Repository を注入
- **モック可能性**: 外部依存を最小化

### 11.2 パフォーマンス

- クライアント側タイマーで負荷軽減
- サーバー側では時刻検証のみ実施
- ローカルストレージで一時データ保存

### 11.3 保守性

- 各レイヤーは独立して修正可能
- テストコード充実で回帰防止
- ドキュメント整備

---

## 12. 参考リンク

- [Flask 公式ドキュメント](https://flask.palletsprojects.com/)
- [pytest 公式ドキュメント](https://docs.pytest.org/)
- [PEP 8 - Python スタイルガイド](https://www.python.org/dev/peps/pep-0008/)

---

**版管理**

| 版 | 日付 | 内容 |
|----|------|------|
| 1.0 | 2026-06-09 | 初版作成 |

