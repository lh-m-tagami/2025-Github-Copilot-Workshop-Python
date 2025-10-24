# ポモドーロタイマー Webアプリケーション アーキテクチャ設計書

## 📋 プロジェクト概要

ポモドーロテクニックに基づく時間管理Webアプリケーション。Flask、HTML/CSS/JavaScript を使用して、テスタブルで保守性の高いアーキテクチャで構築。

## 🏗️ システムアーキテクチャ

### アーキテクチャパターン
- **レイヤードアーキテクチャ** - プレゼンテーション層、サービス層、データアクセス層の分離
- **依存性注入** - テスタビリティと柔軟性の向上
- **リポジトリパターン** - データアクセスの抽象化
- **アプリケーションファクトリーパターン** - 設定の外部化

### 技術スタック
- **バックエンド**: Flask (Python)
- **フロントエンド**: HTML5, CSS3, Vanilla JavaScript
- **データベース**: SQLite / JSON File
- **テスト**: pytest, Flask-Testing
- **通知**: Web Notifications API
- **音声**: Web Audio API

## 📁 プロジェクト構成

```
pomodoro-timer/
├── app.py                    # Flaskアプリケーションファクトリー
├── architecture.md           # このファイル
├── requirements.txt          # 依存関係
├── config.py                 # アプリケーション設定
│
├── models/                   # データモデル層
│   ├── __init__.py
│   ├── timer.py             # タイマーコアロジック
│   └── repository.py        # データアクセス抽象化
│
├── services/                 # ビジネスロジック層
│   ├── __init__.py
│   └── timer_service.py     # タイマーサービス
│
├── static/                   # 静的ファイル
│   ├── css/
│   │   ├── style.css        # メインスタイル
│   │   └── responsive.css   # レスポンシブデザイン
│   ├── js/
│   │   ├── app.js          # メインアプリケーション
│   │   ├── timer.js        # タイマー制御
│   │   └── notifications.js # 通知機能
│   └── images/             # アイコン・画像
│
├── templates/               # HTMLテンプレート
│   └── index.html          # メインページ
│
└── tests/                  # テストコード
    ├── conftest.py         # pytest設定
    ├── unit/
    │   ├── test_timer.py
    │   ├── test_repository.py
    │   └── test_service.py
    ├── integration/
    │   └── test_api.py
    └── e2e/
        └── test_scenarios.py
```

## 🎯 主要コンポーネント設計

### 1. モデル層 (models/)

#### PomodoroTimer クラス
```python
class PomodoroTimer:
    """コアタイマーロジック"""
    - work_duration: int (25分)
    - break_duration: int (5分)
    - sessions_completed: int
    - is_running: bool
    - start_time: datetime
```

#### TimeProvider インターフェース
```python
class TimeProvider(ABC):
    """時間取得の抽象化（テスト時にモック可能）"""
    - now() -> datetime
    - sleep(seconds: float)
```

#### SessionRepository インターフェース
```python
class SessionRepository(ABC):
    """データ永続化の抽象化"""
    - save_session(session_data: Dict) -> bool
    - get_today_stats() -> Dict
    - get_all_sessions() -> List
```

### 2. サービス層 (services/)

#### TimerService クラス
```python
class TimerService:
    """ビジネスロジック処理"""
    - start_session(session_type: str) -> Dict
    - complete_session() -> Dict
    - get_current_status() -> Dict
    - reset_timer() -> Dict
```

### 3. プレゼンテーション層

#### Flask API エンドポイント
- `GET /` - メインページ表示
- `POST /api/start` - セッション開始
- `POST /api/complete` - セッション完了
- `POST /api/reset` - タイマーリセット
- `GET /api/status` - 現在の状態取得

#### フロントエンド JavaScript
- **app.js**: メインアプリケーション制御
- **timer.js**: タイマー表示・更新ロジック
- **notifications.js**: ブラウザ通知機能

## 🔄 データフロー

```
UI Events → JavaScript Timer → Local Storage ↔ Flask API → Service Layer → Repository → Database
```

### 状態管理フロー
1. **UI操作** - ユーザーのボタンクリック
2. **JavaScript処理** - フロントエンドでタイマー制御
3. **API通信** - 定期的にサーバーと同期
4. **サービス層** - ビジネスロジック実行
5. **データ永続化** - リポジトリ経由でデータ保存

## 🧪 テスタビリティ設計

### 依存性注入
- **TimeProvider**: 時間依存処理のモック化
- **SessionRepository**: データアクセスのモック化
- **アプリケーションファクトリー**: テスト用設定の注入

### テスト構成
- **単体テスト**: 各クラス・メソッドの独立テスト
- **統合テスト**: サービス間連携テスト
- **APIテスト**: HTTPエンドポイントテスト
- **E2Eテスト**: ユーザーシナリオテスト

### モックオブジェクト
```python
# テスト用プロバイダー
MockTimeProvider: 時間制御可能
InMemoryRepository: 高速データアクセス
```

## 🚀 主要機能

### コア機能
- **25分作業タイマー**: カウントダウン表示
- **5分休憩タイマー**: 自動切り替え
- **進捗追跡**: 完了セッション数・合計時間
- **統計表示**: 日次・週次・月次統計

### UX機能
- **円形プログレスバー**: 視覚的な進捗表示
- **ブラウザ通知**: セッション完了通知
- **音声アラート**: カスタマイズ可能
- **レスポンシブデザイン**: モバイル対応

### 技術機能
- **リアルタイム同期**: 複数タブ間での状態同期
- **オフライン対応**: Service Worker (PWA対応)
- **データ永続化**: ローカルストレージ + サーバー同期

## 📱 レスポンシブデザイン

### ブレークポイント
- **モバイル**: 320px - 768px
- **タブレット**: 768px - 1024px
- **デスクトップ**: 1024px+

### 画面サイズ別最適化
- **モバイル**: 縦画面、タッチ操作最適化
- **デスクトップ**: 中央配置、適切なサイズ制限

## 🔒 セキュリティ考慮事項

- **入力検証**: フォームデータのサニタイゼーション
- **CSRF対策**: Flask-WTF使用
- **XSS対策**: テンプレートエスケープ
- **データ保護**: 個人統計データの適切な管理

## 📈 パフォーマンス最適化

### フロントエンド
- **リソース最小化**: CSS/JS minification
- **画像最適化**: WebP対応、適切なサイズ
- **キャッシュ戦略**: Service Worker活用

### バックエンド
- **データベース最適化**: インデックス設定
- **API効率化**: 必要なデータのみ送信
- **静的ファイル配信**: CDN対応準備

## 🛠️ 開発・デプロイメント

### 開発段階
1. **Phase 1**: 基本タイマー機能
2. **Phase 2**: 統計・進捗機能
3. **Phase 3**: 通知・音声機能
4. **Phase 4**: PWA化・オフライン対応

### デプロイメント
- **開発環境**: Flask開発サーバー
- **本番環境**: Gunicorn + Nginx
- **CI/CD**: GitHub Actions
- **監視**: ログ管理・エラー追跡

## 🔧 設定管理

### 環境別設定
```python
class Config:
    WORK_DURATION = 25 * 60  # 25分
    BREAK_DURATION = 5 * 60  # 5分
    DATABASE_URL = "sqlite:///pomodoro.db"

class TestingConfig(Config):
    TESTING = True
    DATABASE_URL = ":memory:"
```

## 📚 今後の拡張性

### 機能拡張
- **チーム機能**: 複数ユーザー対応
- **カスタマイズ**: タイマー時間変更
- **統計分析**: より詳細な分析機能
- **外部連携**: カレンダー・タスク管理ツール連携

### 技術拡張
- **マイクロサービス化**: 機能別サービス分離
- **リアルタイム通信**: WebSocket活用
- **モバイルアプリ**: React Native / Flutter
- **AI機能**: 生産性分析・提案機能

---

この設計により、**保守性・テスタビリティ・拡張性**を備えたポモドーロタイマーWebアプリケーションを構築できます。