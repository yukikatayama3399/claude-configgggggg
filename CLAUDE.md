# claude-configgggggg

## 送信の絶対ルール（2026-11-03 片山さん決定）

**他の人に届くメッセージは、片山さん本人の許可なしに絶対に送らない。**
社内連絡・個人宛て・顧客宛てのメール、Slack の投稿や返信、Messenger などすべて同じ。

- AI がやるのは**下書きまで**（Gmail の下書き、Slack の下書き、入力欄に入れるまで）。
  送信・投稿は、片山さんが自分のボタンや Enter で行う。
- 例外: 片山さんが自分で設定した定期実行（ルーティン）が、
  **片山さん自身への DM** や**あらかじめ決めたチャンネル**（#ai-news、#competitor-watch など）に
  投稿するものは、これまでどおり自動で送ってよい。
- 新しく定期実行や自動化を作るときも、宛先が片山さん本人か決まったチャンネル以外なら、送らずに下書きで止める。

## メール署名（2026-12-11 片山さん決定）

**AI が作るメール（下書き）はすべて、末尾に下の署名を一字一句そのまま付ける。例外なし。**
社外・社内、新規・返信、定期実行・手動の依頼を問わない。スキルやテンプレに別の署名が書いてあっても、こちらが優先。
署名を省く・短くする・行を足す・並べ替える・URL を変える、はどれもしない。

- 正本は `email/signature.txt`（下のブロックと同じ内容）。本文を組むときはこのファイルを読んで末尾に付ける。
- Gmail 本体の署名設定も同じ内容にしてある（2026-12-11）。Gmail コネクタの `create_draft` なら
  `includeSignature: true` でもよい。その場合は本文側に署名を書かない（二重にしない）。
- 仕組みでも止めている: `.claude/hooks/enforce_email_signature.py`（PreToolUse フック）が、
  署名の入っていない下書き・「媒体資料」の行が入った下書きの作成を拒否する。
  gog で作るときは `--body-file` で本文ファイルを渡す（フックが中身を確認できる）。
- 署名を変えるのは片山さんが指示したときだけ。変えるときは `email/signature.txt`・このブロック・
  Gmail の署名設定・定期実行の指示文（下記）を**同時に**揃える。
- 新しく定期実行やスキルを作ってメールを下書きさせるときは、指示文に署名の全文を必ず入れる
  （リポジトリを途中で clone する定期実行にはフックが効かないため）。

- **「▼HAWK 媒体資料 (Google Slide)」の行とそのURL（`x.gd/VEXzp`、`1jNYfsyb…` のスライド）は絶対に付けない。**
- 代わりに「▼MarkeZine」の3行を入れる（2026-12-11 追加）。
- 本文に「媒体資料は署名のリンクから」と書かない（署名にリンクはもう無い）。

```
━ FreakOut Inc., ━━━━━━━━━━━
株式会社フリークアウト
HAWK Division
片山 優希 Yuki Katayama
email: yuki.katayama@fout.jp
mobile: 090-9871-9937

〒106-0032 東京都港区六本木7-15-9
住友不動産六本木セントラルタワー ７F
tel: 03-6721-1742

▼HP
http://fout.jp/
▼HAWK
https://www.fout.co.jp/freakout/product/hawk/
▼MarkeZine
SNS広告運用、AIにどこまで任せるか。「HAWK」に見る“運用の未来”
https://markezine.jp/article/detail/77921
━━━━━━━━━━━━━━━━━━━━
```

署名が書いてある場所（2026-12-11 時点。署名を変えるときはここも全部揃える）:
- `email/signature.txt`（正本）と、このファイルの上のブロック
- Gmail 本体の署名設定
- フォーム返信トリアージ（trig_01B1bSkB75BHLFGRAfCVb2bN）の指示文と、それが読む
  `claude/clever-cannon-593o8s` の `.claude/skills/form-reply-triage/SKILL.md`
  （`claude/kind-lovelace-gt4omd` にも同じファイルがある）。いずれも新しい署名に差し替え済み。
- アカウント側のスキル `hawk-inbound-lead` の `references/templates.md`「署名（固定）」。
  **ここだけ古い署名のまま**（リポジトリからは書き換えられない。片山さんがスキル設定で差し替える）。
  差し替わるまでは、このスキルのテンプレの署名は使わず、上の署名を使う。

## High Impact チームの週報（2026-12-25 から）

片山さんは 2026-12-25 から High Impact チーム（Division Manager: 田中翼さん）。
毎週金曜 17:15〜（カレンダー「[社内]High Impact_Weekly Mtg」）に週次定例があり、
各自が Slack **#high-impact_週報**（C0B6P1YGZ8Q）に週報を投稿する。

- 活動履歴の拾い方と週報の型は `.claude/skills/hi-weekly-report/SKILL.md` が正。
- 毎週金曜 15:13 JST の定期実行（下書きを片山さんの自分宛 DM に送る）がこのスキルを使う。
  **#high-impact_週報 へは AI から投稿しない**（片山さんが貼って送る）。
- チームの共有シート「HighImpact_週次アクショントラッキング」
  （`1auzjaSh_2jJkm2oZuhaIPqRaNVATO_5WausYybAu35c`。demand週次入力ログ・案件動きログ等）は、
  片山さんの指示があるまで AI からは書き込まない（読むのは可）。入れる値の案を出すまで。

## 提案ステータス本番シートには書き込まない（2026-11-13 片山さん決定）

本番の「提案ステータス」（ヨミ管理）シート
`1KbOQJCgxaaAzTcQPmOgTjgYl8bCzZrOGyXhKUnK_ESs` は皆が共有しているので、
**AI からは一切書き込まない**（行追加・セル更新・タブ作成・前週タブのコピー・書式や入力規則の変更すべて）。
理由: 自動更新だと内容が重複したりノイズが入ったりするため。読み取り（ダイジェストや集計のため）は可。

- 今後の運用: 片山さんの手元にある**複製（片山手元メモ）**に週ごとの差分を反映 →
  片山さんが目で確認・てにをはを直す → 片山さんが本番へコピペ（週報メモ Doc と同じやり方）。
- **手元メモ**: 「【片山】提案ステータス 手元メモ」
  `1wqNkOTrJvsRKZlJz4EGMMHhqPDDCzK6sm5XJAIJZYbw`（共有ドライブの Yuki フォルダ、週報メモ Doc と同じ場所）。
  2026-11-13 に本番をファイルごと複製して作成（入力規則もそのまま）。
  **AI が提案ステータスの情報を書くのはここだけ。** 書いたセルは「変更ログ」タブに1セル1行で残す。
- 手元メモではステータスのほか、ヨミ・想定導入月・停滞理由・失注理由なども更新する
  （新フォーマット: クライアント名／担当／ステータス／ヨミ／想定導入月／Next Action／流入経路／議事録／週コメント／停滞理由／失注理由）。
  列はヘッダー名で探し、決め打ちしない。
- **ステータス・担当などのプルダウン（入力規則）は絶対に崩さない。**
  ベタ貼りのテキストにせず、プルダウンの選択肢と完全一致する値だけを書く（選択肢は dataValidation で読む）。
  コピペや copyPaste で上書きしない。本番へ反映するときは「値のみ貼り付け」にするとプルダウンが残る。
- ひでさんからの注意（手元メモでも守る）:
  - キーは A列のクライアント名。表記揺れを作らない（既存行・過去タブの表記をそのまま使う）。
  - その週に商談した企業、ヨミ／アクティビティ等に動きがあった企業だけを追加・更新する。
  - 「チームの日々のアクティビティの詳細を記した重要な資産」なので丁寧に扱う。
- 2026-11-13 時点の定期実行:
  - 日次更新（trig_015FwE4GCRbtYhjUTgDk7Lax・毎日21:00）と水曜の週報（trig_01H9pNo2RxrpTioqPK3QV9yT・水10:00）は、
    提案ステータスの書き込み先を手元メモに切り替え済み。
  - 水曜 13:00 のアタックリスト（trig_01DqstE6ZYYDNnAs4cTda5MG）は、専用の会話からしか指示を変えられないため**停止**し、
    後継の trig_01Pefmts8iJJ2iShNSQtad7y（水12:47）に置き換えた（提案ステータスは本番・手元メモとも読むだけ）。
  - 平日9:30のダイジェストは新フォーマット対応版 trig_015cREuHJMCJ8AsZkX9fJZw3 に置き換え
    （旧 trig_017WKNBBa1dJnvy5Psf2TqVj は停止。同じ会話に投稿し、本番・手元メモとも読むだけ）。
  - 木曜のKPI集計は本番を読むだけ（書き込みなし）。
- 新フォーマットは本番の「1116週 （新フォーマット）」タブ（ひでさん作成）。
  2026-11-13 に手元メモの同タブへ、本番 1109週の片山担当47社を移行済み
  （ステータス・Next Action・議事録・失注理由を移行。ヨミ・想定導入月は片山さんが選ぶ。
  旧 In or Out から流入経路に当てはめられなかった9社は空欄）。手元メモのみ C列(ステータス)の入力規則を200行目まで延長。
- 未解決: 1123週以降の本番の週タブを誰が作るか（以前は水曜の週報ルーティンが作っていた）。

## Google Workspace 操作は gog を最優先で使う

Google Sheets / Docs / Calendar / Gmail / Drive などの Google Workspace 操作は、
**原則 gog (gogcli) を最優先で使う**こと。

理由:
- MCP の Google 連携（Google Drive コネクタ等）は読み取り中心で、
  Sheets のセル書き込みや Docs 本文書き込みのツールが無い。**書き込みが絡むタスクは gog を使う。**
- gog はスコープに sheets / docs / drive(full) 等を保有しており、
  Drive 権限があれば他人所有ファイルにも読み書きできる（検証済み）。

なお 2026-08-22 から Google 公式の **`gws` (Google Workspace CLI) も併設**している。
既定は引き続き gog（このファイルの手順とスキルが gog 前提のため）で、
**gog に無い API メソッドを叩きたいときだけ gws を使う**。
使い方と認証の仕組みは末尾の「gws (Google 公式 Google Workspace CLI)」を参照。

### セットアップ
- クラウド(web)セッションでは SessionStart フック
  (`.claude/hooks/session-start.sh`) が開始時に自動セットアップする。
- 手動で使う場合: `bash setup_gog_remote.sh`

### 認証は「1台」でしかやらない（重要な運用ルール）

**「正」の端末 = 会社 Mac**（2026-07-29 決定）。

`gog auth add` を叩くのは会社 Mac だけ。
**家 Mac・クラウド・CI では絶対に `gog auth add` を叩かない。**
必ず会社 Mac で `bash sync_gog_token.sh` を実行し、出力された3値を配る。

家 Mac で gog を使いたい場合も、認証はせず
会社 Mac が出した3値を環境変数として渡す（クラウドと同じ扱いにする）。

```bash
# 「正」の Mac でだけ実行
bash sync_gog_token.sh            # 既存トークンを書き出すだけ（安全）
bash sync_gog_token.sh --reauth   # 認証をやり直してから書き出す
```

配る先は2箇所あり、**別物なので両方更新が必要**:
1. Claude Code on the web の環境変数（クラウドセッション用）
2. GitHub Secrets（Actions を使う場合。`--gh-secrets` で自動 push 可）

**GitHub Secrets は会社 Mac から配らない方がよい**（2026-08-24 実測）。
Mac の gog は client_secret を keychain に退避しており、ディスク上の
`credentials.json` には入っていない。そこから作った `GOG_CREDENTIALS_B64` は
128 文字（クラウドで動いている値は 412 文字）で、**配った先でリフレッシュが失敗する**。
`GOG_TOKEN_EXPORT_B64` も 1212 文字 対 4336 文字で中身が違い、スコープが
細っている可能性がある。
→ **クラウド(web)のセッション環境変数に入っている実証済みの3値を、
そのまま GitHub Secrets に貼るのが正解。** Mac も `gh` も経由しない。
`sync_gog_token.sh` は client_secret が無い credentials を配ろうとすると
中断する（続行するなら `GOG_SYNC_ALLOW_NO_SECRET=1`）。

バラバラに認証すると壊れる理由:
- **スコープが縮む**: `gog auth add` の `--services` の既定値は `user` なので、
  指定を忘れると 22 個あるスコープが最小構成に上書きされる。
  `sync_gog_token.sh` は現在のスコープ一覧を明示的に渡してこれを防いでいる。
- **gog のバージョン差**: ローカルとクラウドで版が違うとトークン形式が合わず
  import が壊れる。`sync_gog_token.sh` は
  `setup_gog_remote.sh` の `GOG_VERSION` と一致しない場合は中断する。
- **keyring パスワード不一致**: `GOG_KEYRING_PASSWORD` は全環境で同一必須。

なお「再認証すると他端末のトークンが即失効する」わけではない。
リフレッシュトークンは同一クライアント×同一アカウントで個数上限があり
（100個程度）、端末が数台なら共存する。
本当のリスクは上記のスコープ縮小とバージョン差。

※ Cloud Console の「OAuth ユーザー数の上限 100」は**別の指標**。
　 あれは未承認の機微スコープで同意できる**ユーザー数**の上限であって、
　 リフレッシュトークンの個数上限とは無関係。混同しないこと。

### 使い方の基本
**グローバルフラグはサブコマンドの「前」に置く**（`gog --account ... sheets get ...`）。
サブコマンドの後ろに置くと `unknown flag` になる。

- アカウント指定: `--account`（`-a`） … `gog --account yuki.katayama@fout.jp ...`
- JSON 出力: `-j` / TSV 出力: `-p`
- 変更せず意図だけ表示: `-n`（`--dry-run`）
- 確認プロンプトを出さない: `--no-input`（CI 用）／スキップする: `-y`（`--force`）

`--readonly` の注意点:
- **コマンド実行時のグローバルフラグとしては存在しない。**
  `gog --readonly calendar events` / `gog calendar events --readonly` は
  どちらも `unknown flag --readonly` になる。
- 存在するのは `gog auth add --readonly`（=認可の時点で読み取り専用スコープを取る）だけ。
  既に書き込みスコープで認証済みのトークンを、実行時に読み取り専用へ落とす用途には使えない。

実行時に安全側へ寄せたい時は代わりにこれを使う:
- `-n` … 書き込みコマンドを実行せず、やろうとした内容だけ出す
- `--gmail-no-send` … Gmail の送信をブロック
- `--disable-commands 'gmail.send,sheets.update'` … コマンド単位で禁止
- `--enable-commands '...'` … 許可したコマンドだけに制限

### よく使う例
```bash
# Sheets 読み
gog --account yuki.katayama@fout.jp sheets get <ID> "<タブ名>!A1:C3"
# Sheets 書き
gog --account yuki.katayama@fout.jp sheets update <ID> "<タブ名>!W1633" "値"
# Docs 読み
gog --account yuki.katayama@fout.jp docs cat <docId>
# Docs 書き
gog --account yuki.katayama@fout.jp docs write <docId> --text "本文"
```

### 使える API / 使えない API（2026-07-29 実測）

| API | 状態 |
|---|---|
| Sheets | ✅ 読み書き可（`sheets update` → `sheets get` で往復確認） |
| Docs | ✅ 読み書き可（`docs write` → `docs cat` で往復確認） |
| Drive | ✅ 作成・一覧・検索・削除 可 |
| Gmail | ✅ 可（`gmail labels list`） |
| Calendar | ✅ 可（`calendar events --today`） |
| Slides | ✅ 読み書き可（下記の注意点あり） |

### Slides の使い方（2026-07-29 に API 有効化して疎通確認済み）

`slides create` 直後のスライドには、**空のプレースホルダ2個**が入っている:
`i0` = タイトル、`i1` = サブタイトル。ここに `insert-text` で流し込む。

注意: **`read-slide` は空のプレースホルダを表示しない**ので、
「要素が無い」と誤解しやすい。objectId を確実に知るには `slides raw` を見る。

```bash
PID=<presentationId>
gog --account ... slides create "タイトル"          # 作成
gog --account ... slides raw "$PID"                 # objectId を確認(空要素も見える)
gog --account ... slides list-slides "$PID"         # スライド一覧
gog --account ... slides insert-text "$PID" i0 "見出し"
gog --account ... slides replace-text "$PID" "旧" "新"
gog --account ... slides read-slide "$PID" p        # 読み返し
```

#### スピーカーノート（既知バグと回避策）

**`slides update-notes` はノートが空のスライドで必ず失敗する。**
既存ノートを消す処理が先に走り、空(長さ0)に対して削除範囲 0〜0 を投げるため
`Invalid requests[0].deleteText: The startIndex 0 must be less than the endIndex 0`
になる。一度ノートが入っていれば `update-notes` は正常に動く（検証済み）。

**回避策: ノート図形の objectId を直接 `insert-text` で埋める。**

```bash
# 1) speakerNotesObjectId を取得（通常 i3 だが必ず raw で確認する）
gog --account ... slides raw "$PID" \
  | python3 -c "import sys,json;print(json.load(sys.stdin)['slides'][0]['slideProperties']['notesPage']['notesProperties']['speakerNotesObjectId'])"

# 2) その objectId に insert-text（update-notes ではなく insert-text を使う）
gog --account ... slides insert-text "$PID" i3 "ノート本文"

# 3) 以降は update-notes でも上書きできる
gog --account ... slides update-notes "$PID" p --notes "差し替え後のノート"
```

つまり**初回だけ `insert-text`、2回目以降は `update-notes`** でよい。
一律 `insert-text` で書くのが単純で安全。

フラグ名注意: ノート本文は `--notes` / `--notes-file`。`--text` は `unknown flag`。

前提: この疎通には OAuth プロジェクト側で Slides API が有効である必要がある。
無効だと `slides list-slides` / `raw` / `insert-text` / `replace-text` が全て
`Slides API is not enabled for this OAuth project` で落ちる。
紛らわしいのは **`slides create` は Drive API 経由なので無効でも成功する**点で、
「空のスライドは作れるが中身を書けない」状態になる。
再度この症状が出たら API 有効化を疑う（手順は下記）。

### API を有効化する手順（Slides は 2026-07-29 に実施済み）

API を追加で有効化したくなったら、OAuth プロジェクト `317751427169` で ON にする。
**このプロジェクトは @gmail.com 個人アカウント所有**（プロジェクト名 `My First Project`）
なので、Cloud Console には **@gmail.com でログインして**作業する。
@fout.jp では `resourcemanager.projects.get` が拒否されて画面すら開けない（実測済み）。

```
https://console.cloud.google.com/apis/api/slides.googleapis.com/overview?project=317751427169
```

API 有効化はプロジェクト側の設定なので、対象スコープを既にトークンが持っていれば
**有効化後は再認証も環境変数の更新も不要**。リトライすれば通る。
Slides でこれを実証済み（有効化しただけで、既存トークンのまま書き込みが成功した）。
付与済みスコープは `gog auth list` で確認できる（現在 22 個）。

### OAuth 設定の構造（触ると壊れる箇所）

| 項目 | 現在の値 | 触ってよいか |
|---|---|---|
| プロジェクト所有者 | **@gmail.com 個人アカウント** | — |
| 実際に使うアカウント | **@fout.jp**（外部ユーザーとして同意） | — |
| 公開ステータス | **本番環境** | ❌ 変えない |
| ユーザーの種類 | **外部** | ❌ 変えない |

### 使っている OAuth クライアント（2026-08-22 確認）

プロジェクト `317751427169` にはデスクトップクライアントが2つある。
**gog が使っているのは `gog-fout`**（client_id は `317751427169-bdbna2uqsh...`、
2026-06-04 作成）。もう1つの `gog`（2026-05-28 作成）は使っていない。
どちらか分からなくなったら:

```bash
grep -o '"client_id"[^,]*' "$HOME/Library/Application Support/gogcli/credentials.json"
```

**クライアント シークレットは触らない。**
- `gog-fout` には既にシークレットが2本ある（2026-07-29 作成、両方「有効」）。
  **Google の上限は2本**なので、追加するには既存のどれかを無効化→削除が必要。
- どちらが gog の使っている値かは Console では判別できない（マスク表示のみ）。
  当てで消すと gog の refresh が壊れる。**消すな。**
- Google は既存クライアントの **secret の表示・ダウンロードを廃止**した。
  よって「既存の secret を取り出して他のツールに渡す」ことはできない。
  gws に別途 secret が必要になったら、**新しいクライアントを作る**方が安全
  （ローテーションではなく新規作成。`gws auth login` は会社 Mac で1回だけ）。

Cloud Console の「対象」画面にある2つのボタンは**どちらも押してはいけない**:

- **「テストに戻る」** … 押すとテスト中に戻り、
  リフレッシュトークンの寿命が **7日** に戻って毎週切れるようになる。
  現在は本番環境なのでこの問題は起きていない（トークンが16日以上生存を実測）。
- **「内部に公開」** … 押すと同意できるユーザーが
  「プロジェクト所有組織の内部ユーザー」に限定される。
  所有者は個人 @gmail.com で組織を持たないため、
  **外部ユーザーである @fout.jp が同意できなくなり全機能が停止する。**
  「内部の方が安全そう」に見えるが、この構成では逆に壊れる。

なお「未確認のアプリ」警告が同意時に出るのは、機微スコープが未審査のまま
本番公開されているため。自分だけで使う分には支障はない。

構造的な留意点: @fout.jp の Gmail / Drive のデータを、
**個人所有の OAuth クライアント経由で扱っている**状態。
会社の情シスポリシー次第では問題になり得るし、
fout.jp 側でサードパーティアプリのアクセスが制限されると一斉に止まる。
恒久運用するなら会社側プロジェクトへの移設を検討する余地がある。

## gws (Google 公式 Google Workspace CLI)

2026-08-22 導入・**疎通確認済み**（クラウドセッションで `drive.files.list` が通った）。
`@googleworkspace/cli`（Rust 製バイナリ、コマンド名は `gws`）。
Google Discovery Service を実行時に読んでコマンドを生成するので、
**Workspace の API メソッドはひと通り叩ける**のが gog との一番の差。

### gog と gws の使い分け

| 用途 | 使うもの |
|---|---|
| 日常の Sheets / Docs / Slides / Drive / Gmail / Calendar 操作 | **gog**（既定。手順もスキルもこちら前提） |
| gog にサブコマンドが無い API・メソッド（admin, chat, forms, script など） | **gws** |
| 生の API レスポンス（JSON）をそのまま扱いたい | **gws** |

### コマンドの形（gog と違う）

gog はフラグ指向、**gws は「サービス → リソース → メソッド」＋ JSON パラメータ**。

```bash
gws <service> <resource> [sub-resource] <method> --params '<JSON>'

gws drive files list  --params '{"pageSize":10,"fields":"files(id,name)"}'
gws sheets spreadsheets values get --params '{"spreadsheetId":"<ID>","range":"タブ名!A1:C3"}'
gws docs documents get --params '{"documentId":"<docId>"}'
gws gmail users labels list --params '{"userId":"me"}'
gws calendar events list --params '{"calendarId":"primary","maxResults":5}'
```

引数が分からないときはスキーマを引く: `gws schema drive.files.list`
書き込み系のボディは `--json '<JSON>'`。実行せず内容だけ見るなら `--dry-run`。
ページングは `--page-all`（NDJSON、既定10ページまで）。

`+` 始まりのヘルパーもある: `gws gmail +send` / `gws sheets +read` /
`gws calendar +agenda` / `gws drive +upload` など。

### 認証は gog のトークンを流用している（新規認証しない）

`setup_gws_remote.sh` が gog の refresh token を authorized_user 形式に組み直して
`~/.config/gws/credentials.json` に置く。**クラウドで `gws auth login` は絶対に叩かない**
（「認証は1台でしかやらない」ルールは gws にもそのまま効く）。

- スコープは gog と同一（現在 22 サービス分）
- client_secret は `GOG_CREDENTIALS_B64` の中に入っている（2026-08-22 実測）。
  Mac のディスク上のコピーからは gog が secret を keychain に抜いているため、
  **Mac で `setup_gws_remote.sh` は失敗するが、クラウドでは成功する**。
  Mac でも動かしたいなら Cloud Console で新しいクライアントを作る
  （既存クライアントのシークレットは触らない。理由は上記）
- 失効したら直すのは 1 箇所。「正」の Mac で `bash sync_gog_token.sh --reauth`
- 状態確認: `gws auth status`（`token_valid` / `scopes` / `enabled_apis` が JSON で出る）
- 疎通確認: `bash check_gws_apis.sh`（読み取り専用）

**gws も SessionStart フックで自動セットアップされる**（gog と同じ扱い）。
セッション開始ログの `[session-start] gws setup: OK` / `FAILED` で状態が分かる。
FAILED なら `bash setup_gws_remote.sh` を手で叩いてエラーを読む。

Mac で使うときは**リポジトリのクローン内で** `bash setup_gws_remote.sh` を叩く。
環境変数が無い端末では、ローカルの gog から直接トークンをもらう。
会社 Mac には gog のアカウントが 2 つ（`@fout.jp` / `@gmail.com`）入っているので、
スクリプトはアカウントを明示して取り出す（既定 `@fout.jp`、`GWS_ACCOUNT` で変更可）。

gog は client_secret を keyring に退避することがあり、その場合 gog 管理下の
`credentials.json` にも token export にも入っていない（会社 Mac は実際にこの状態）。
候補は `GWS_CLIENT_SECRET_JSON` → `~/.gog_sync/gog_env_*.env` →
gog 管理下の credentials.json → token export の順に見る。
どこにも無ければ Cloud Console で**同じ OAuth クライアントに「シークレットを追加」**し
（Google は既存 secret の表示・DL を廃止した）、`GWS_CLIENT_SECRET=<値>` で渡す。
クラウドはこれをセッション環境変数に入れておけばよい。
**古いシークレットは無効化しないこと**（gog がそれで動いている）。
対象クライアントは gog の client_id で判別する。

環境変数 `GWS_CREDENTIALS_B64` があればそちらが優先される。
会社 Mac で `gws auth export --unmasked` した値を配れば gog と独立した認証にできるが、
その場合は**認証が2系統に増える**ので通常はやらない。

### 注意点

- API の有効/無効は OAuth プロジェクト側の設定なので、**gog と gws で共通**。
  Slides のように無効だと `not enabled` で落ちるのも同じ（有効化手順は上記）。
- Linux 用バイナリは `bin/gws_<version>_linux_amd64.tar.gz` として同梱しており、
  クラウドではダウンロード不要（gog と同じ方式）。Mac では npm から取る。
  バージョンを上げるときは tarball と `setup_gws_remote.sh` の `GWS_VERSION` の
  **2箇所を同時に**揃える。
- gws は 100+ の Agent Skills を配布しているが、このリポジトリには入れていない
  （必要になったら `npx skills add https://github.com/googleworkspace/cli`）。
