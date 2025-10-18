# X自動投稿BOT 利用ガイド

1. GitHubアカウント作成（無料）
2. X（旧Twitter）デベロッパー登録 → APIキー取得
3. このフォルダをGitHubにアップロード
4. Settings → Secrets に APIキーを設定
   - TW_CONSUMER_KEY
   - TW_CONSUMER_SECRET
   - TW_ACCESS_TOKEN
   - TW_ACCESS_TOKEN_SECRET
5. GitHub Actions の workflow を有効化
6. 初回テスト投稿 → 自動投稿開始

文章やハッシュタグの追加・編集は posts.txt と HASHTAGS 配列を編集するだけでOK
