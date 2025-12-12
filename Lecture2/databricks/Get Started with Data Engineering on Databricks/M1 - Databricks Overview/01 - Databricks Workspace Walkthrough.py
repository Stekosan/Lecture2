# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Databricks Workspace ウォークスルー
# MAGIC
# MAGIC このウォークスルーでは、次のような Databricks Workspace のいくつかの重要なコンポーネントについて説明します:
# MAGIC
# MAGIC 1. **Explore the Databricks Workspace Homepage** ハイレベルなナビゲーションに役立つことを理解してください。
# MAGIC
# MAGIC 1. **Utilize the navigation panel** さまざまなDatabricks機能を切り替えます。 
# MAGIC
# MAGIC 1. **Inspect and change user settings**。
# MAGIC
# MAGIC 1. **Execute the Classroom Setup** を実行します。
# MAGIC    
# MAGIC 1. **Navigate Workspace assets and objects** では、Databricks インターフェイスのさまざまな領域を効率的に移動する方法について説明します。
# MAGIC
# MAGIC 1. **Work with notebooks** では、ノートブックでのコードの作成、編集、実行方法について説明します。
# MAGIC
# MAGIC 1. **Unity Catalog and Catalog Explorer** では、データへの安全なアクセスを確保するために、さまざまなユーザーやグループに権限を割り当てて管理する方法と、Unity Catalogに登録されているさまざまなアセットを見つける方法について説明します。 
# MAGIC
# MAGIC 1. **(Optional) Compute** では、UI を使用して新しいクラスターを作成する方法について説明します。 
# MAGIC
# MAGIC 1. **(Optional) Git Functionality** では、Git リポジトリに接続して Git フォルダを作成する方法について説明します。
# MAGIC
# MAGIC **メモ**: このデモでは、コーディングはほとんど行われません。

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Databricks Workspace ホームページを見る
# MAGIC
# MAGIC 1. 左上の **Databricks logo** をクリックすると **Welcome to Databricks** という画面が表示されます。
# MAGIC
# MAGIC 1. 次のラベルの付いた 5 つの異なるタブが表示されます:
# MAGIC    - **Recents**
# MAGIC    - **Favorites**
# MAGIC    - **Popular**
# MAGIC    - **Mosaic AI**
# MAGIC    - **What's New**
# MAGIC
# MAGIC 1.  **Recents** の下に、最近開いた、または作業したすべてのノートブックが表示されます。
# MAGIC
# MAGIC 1.  **Favorites** で、Databricks内のノートブック、テーブル、またはあらゆる種類のアセットをお気に入りに登録すると、ここに表示されます。 アイテムをお気に入りに登録するには、オブジェクト名の近くにある星のアイコンを選択します。
# MAGIC
# MAGIC 1.  **Popular** では、ワークスペース内の人気のあるテーブル、ノートブック、その他のアセットを見つけることができます。 これらは、過去 30 日間に同僚が十分な頻度でエンゲージした、あなたがアクセスできるオブジェクトです。
# MAGIC
# MAGIC 1.  **Mosaic AI**の下には、Mosaic AI Model Servingに登録された新しく追加されたモデルと注目のモデルが表示されます。 
# MAGIC
# MAGIC 1.  **What's New**では、プラットフォームに関する最近のお知らせやアップデートを確認できます。 この画面から、機能の詳細を確認したり、環境内でそれを確認したり、お知らせから直接オブジェクトを作成したりできます。 
# MAGIC
# MAGIC 1. さらに、画面上部に **Search** があり、プラットフォーム内のデータ、ノートブック、またはその他のオブジェクトや資産を検索できます。 
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. ナビゲーションパネルを利用する
# MAGIC
# MAGIC
# MAGIC 1. 左上の **hamburger icon** (3本の水平線が重なり合っている)をクリックします。 それをクリックすると、左側のサイドバーナビゲーションが表示または非表示になります。 それが非表示の場合、ハンバーガーアイコンにカーソルを合わせるとナビゲーションパネルを表示できます。
# MAGIC
# MAGIC
# MAGIC
# MAGIC 1. 左側のサイドバーの上部には、次の項目があります:
# MAGIC    - **+ New**
# MAGIC    - **Workspace**
# MAGIC    - **Recents**
# MAGIC    - **Catalog**
# MAGIC    - **Jobs and Pipelines**
# MAGIC    - **Compute**
# MAGIC    - **Marketplace**
# MAGIC
# MAGIC 1. サイドバーのナビゲーションメニューの最上部にある **+ New** をクリックすると、新しいものを作成するオプションが表示されます:
# MAGIC     - **Add or upload data**
# MAGIC     - **Notebook**
# MAGIC     - **Query** 
# MAGIC     - **Dashboard**
# MAGIC     - **Genie space**
# MAGIC     - **Job**
# MAGIC     - **ETL Pipeline**
# MAGIC     - **Legacy Alert**
# MAGIC     - **Alert**
# MAGIC     - **Experiment**
# MAGIC     - **Model**
# MAGIC     - **App**
# MAGIC     - 一番下に **More** が表示され、以下を使用して作成できます:
# MAGIC       - **Git folder**
# MAGIC       - **Cluster**
# MAGIC       - **SQL Warehouse**
# MAGIC       - **Serving Endpoint**
# MAGIC
# MAGIC 1. また、 **SQL** メニューのグループもあります:
# MAGIC    - **SQL Editor**
# MAGIC    - **Queries**
# MAGIC    - **Dashboards**
# MAGIC    - **Genie**
# MAGIC    - **Alerts**
# MAGIC    - **Query History**
# MAGIC    - **SQL Warehouses**
# MAGIC
# MAGIC 1.  **Data Engineering**  ペインには、次の項目があります:
# MAGIC       - **Job Runs**
# MAGIC       - **Data Ingestion**
# MAGIC
# MAGIC 6.  **AI/ML** の下には、次の情報があります:
# MAGIC       - **Playground**
# MAGIC       - **Agents Beta**
# MAGIC       - **Experiments**
# MAGIC       - **Features**
# MAGIC       - **Models**
# MAGIC       - **Serving**

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. ユーザー設定の検査と変更
# MAGIC
# MAGIC 1. 右上のユーザーアイコン(通常はユーザー名に関連付けられた文字)をクリックして、**Setting**を選択できます。
# MAGIC
# MAGIC 2. **Settings** には、**User settings** に5つの異なるオプションが表示されます:
# MAGIC    - **Profile**
# MAGIC    - **Preferences**
# MAGIC    - **Developer**
# MAGIC    - **Linked Accounts**
# MAGIC    - **Notifications**
# MAGIC
# MAGIC    **注** 管理者権限を持っている場合は、**Workspace admin** の追加のメニューオプションセットがあります。これらのオプションについては、このコンテンツでは説明しません。
# MAGIC
# MAGIC 3.  **Profile** をクリックすると、次のように表示されます:
# MAGIC       - 表示名
# MAGIC       - 所属するグループ
# MAGIC       - Databricksアカウントのパスワード
# MAGIC
# MAGIC 4. **Preferences** には、管理するための2つのオプションが表示されます:
# MAGIC    - **General: Language**
# MAGIC    - **Appearance: Interface Theme**
# MAGIC
# MAGIC    変更する場合は、これらのオプションをクリックできます。
# MAGIC
# MAGIC 5. **Developer** の下に、スクロールすると、次のようなさまざまなオプションが表示されます:
# MAGIC    - **Access Tokens**
# MAGIC    - **SQL Query Snippets**
# MAGIC    - **Editor Settings**
# MAGIC       - **General** 設定
# MAGIC       - **Code editor** 設定
# MAGIC       - **Experimental features** 切り替え
# MAGIC
# MAGIC    下にスクロールすると、さまざまなオプションがオンまたはオフになっているのがわかります。
# MAGIC
# MAGIC 6.  **Linked Accounts** の下に、Git統合に関する情報が表示されます。 ここでは、次のことができます:
# MAGIC       - Git アカウントをリンクする
# MAGIC       - 特定の Git プロバイダー (GitHub など) の **Personal Access Token** を選択します。
# MAGIC
# MAGIC 7. 最後に、**Notification** で、次の通知を受け取るタイミングを管理できます:
# MAGIC    - **Model Registry** イベント
# MAGIC    - **Comment email notifications**
# MAGIC    - **Account-level email communications**
# MAGIC    - **Promotional email communications**

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. クラスルーム設定を実行する
# MAGIC ### 必須 - サーバーレスコンピュートを選択します
# MAGIC このノートブックのセルを実行する前に、使用可能な サーバーレスコンピュート クラスターを選択してください。  **Serverless** はデフォルトで有効になっていることに注意してください。
# MAGIC
# MAGIC 次の手順に従って、このデモ用のコンピュート クラスターを選択します:
# MAGIC 1. このノートブックの右上に移動し、ドロップダウン メニューをクリックしてクラスターを選択します。 既定では、ノートブックは **Serverless** を使用しますが、正しいクラスターが選択されていることを確認することをお勧めします。
# MAGIC 1. 代替コンピュート クラスターが選択されている場合は、ドロップダウンを使用して **Serverless** コンピュートクラスターを選択します。

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ### 教室の設定
# MAGIC
# MAGIC デモを続行する前に、提供されているクラスルーム設定スクリプトを実行します。 このスクリプトでは、デモに必要な構成変数を定義します。

# COMMAND ----------

# MAGIC %run ../Includes/Classroom-Setup-1

# COMMAND ----------

# MAGIC %md
# MAGIC **その他の規則：**
# MAGIC
# MAGIC このデモでは、`DA` オブジェクトを参照します。 Databricks Academy が提供するこのオブジェクトには、ユーザー名、カタログ名、スキーマ名、作業ディレクトリ、データセットの場所などの変数が含まれています。 以下のコードブロックを実行して、これらの詳細を表示します:

# COMMAND ----------

print(f"Username:          {DA.username}")
print(f"Catalog Name:      {DA.catalog_name}")
print(f"Schema Name:       {DA.schema_name}")
print(f"Working Directory: {DA.paths.working_dir}")
print(f"Dataset Location:  {DA.paths.datasets}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### サンプル テーブルを作成する
# MAGIC
# MAGIC `DA` というオブジェクトを使用して `wine_quality_table` サンプルテーブルを作成しましょう。 このテーブルは、デモ全体を通して使用します。

# COMMAND ----------

DA.create_demo_table()

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## 5. ワークスペースの資産とオブジェクトのナビゲーション
# MAGIC
# MAGIC プラットフォームのワークスペース領域は、ノートブックやファイルなどのさまざまな資産を整理してアクセスするための中央ハブとして機能します。 左側のサイドバーメニューを使用して **Workspace** に移動します。

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ### ワークスペース
# MAGIC
# MAGIC ワークスペースは、資産を管理し、様々なタスクを実行する場所です。 ここでは、ワークスペース内で一般的なアクションを操作して実行する方法を紹介します:
# MAGIC
# MAGIC * **Create a Folder**:
# MAGIC    - 左側のナビゲーションバーにある **workspace** ボタンをクリックします。
# MAGIC    - 新しいフォルダを作成するフォルダを選択します。
# MAGIC    - 右クリックして **Create > Folder** を選択します。
# MAGIC    - フォルダの名前を入力し、**Create** をクリックします 
# MAGIC    - または、右上の **Create** ボタンをクリックします
# MAGIC    - **Folder** オプションを選択し、**Create** ボタンをクリックします 
# MAGIC
# MAGIC * **Import a File**:
# MAGIC    - 目的のフォルダに移動します。
# MAGIC    - 右クリックして **import** を選択します。
# MAGIC    - インポートするファイルを選択し **import** をクリックします。
# MAGIC    - または、目的のフォルダに移動し、右上隅にある **( ⋮ )** ケバブアイコンをクリックします
# MAGIC    - ドロップダウンからインポートオプションを選択します
# MAGIC    - インポートするファイルを選択し、**import** をクリックします。
# MAGIC
# MAGIC * **Export a File**:
# MAGIC    - ワークスペース内のファイルを右クリックします。
# MAGIC    - **Download As** を選択し、目的のエクスポート形式を選択します。
# MAGIC    - または、ファイルが存在するフォルダに移動します
# MAGIC    - **( ⋮ )** ケバブアイコンをクリックし、「ダウンロード形式」を選択します。
# MAGIC    - 目的のファイルタイプを選択します
# MAGIC
# MAGIC * **Navigating Folders**:
# MAGIC    - フォルダをダブルクリックして中に入ります。
# MAGIC    - 上部のブレッドクラムトレイルを使って戻ります。
# MAGIC    - または、左側のサイドバーのワークスペースをクリックして、フォルダ構造のトップに移動します。
# MAGIC
# MAGIC * **Create a notebook**:
# MAGIC    - 目的のフォルダに移動します
# MAGIC    - 右クリックして[作成]にカーソルを合わせます
# MAGIC    - ドロップダウンからノートブック オプションを選択します
# MAGIC    - または、目的のフォルダ内の **Add** ボタンをクリックします
# MAGIC    -  **Notebook** オプションを選択して、新しいノートブックを作成します
# MAGIC
# MAGIC * **Rename Folder**:
# MAGIC    - フォルダ名をポイントします
# MAGIC    - フォルダを右クリックして、**rename** を選択します
# MAGIC    - 新しい名前を入力し、**OK** を選択します
# MAGIC    - または、目的のフォルダに移動します 
# MAGIC    - 名前を変更したいフォルダ名のケバブアイコン **( ⋮ )** をクリックします。
# MAGIC    - フォルダの名前を変更し、**OK** ボタンをクリックします。
# MAGIC  
# MAGIC * **Share Folder**:
# MAGIC    - 共有するフォルダにカーソルを合わせます
# MAGIC    - 右隅にあるケバブアイコン **( ⋮ )** をクリックします
# MAGIC    - ドロップダウンから「共有(権限)」オプションをクリックします。
# MAGIC    - ドロップダウンメニューから、権限を付与するユーザーを選択できます
# MAGIC    - 選択後、追加のドロップダウンメニューが右側に表示されます。 
# MAGIC    - ユーザーに付与する編集、表示、管理、実行の権限を指定し、**Add** をクリックします。 右上隅に、権限の変更を確認するメッセージが表示されます。 
# MAGIC * **Moving files**
# MAGIC    - Databricksは、ノートブックとファイルを **workspace** 内で整理するときにドラッグアンドドロップをサポートします
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### アセットの検索
# MAGIC
# MAGIC ワークスペースでは、上部の検索バーを使用してアセットをすばやく見つけることができます。 Databricks の検索機能は  **DatabricksIQ** によって強化されており、入力時にインテリジェントで状況に応じた候補が表示されます。
# MAGIC
# MAGIC **Finding assets through the search bar:**
# MAGIC - 上部中央にある **search bar** をクリックします。
# MAGIC - **name of a known table or notebook** を入力してください (例：以前に作成した場合は`wine_quality_table`)。
# MAGIC - ドロップダウンから一致する結果を選択するか、 **Enter** を押してすべての一致を表示します。
# MAGIC - フィルターを使用して、**Notebooks**、**Dashboards**、**tables**などのアセットタイプで結果を絞り込みます。
# MAGIC
# MAGIC **Finding recent files and folders:**
# MAGIC - 左側のサイドバーで **Recents** をクリックします。
# MAGIC - 再表示するファイル、ノートブック、またはテーブルを選択します。
# MAGIC
# MAGIC > 💡 **ヒント:** 正確な名前がわからない場合は、キーワードを試してください。検索機能はあいまい検索に対応しており、関連する結果が表示されます。
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## 6. ノートブックで作業する
# MAGIC
# MAGIC それでは、Databricks Notebooksの力を探ってみましょう:
# MAGIC
# MAGIC * ノートブックをクラスターに接続します:
# MAGIC    - 左側のナビゲーションバーにある **Workspace** をクリックします。
# MAGIC    - 目的のフォルダを選択するか、新しいフォルダを作成します。
# MAGIC    - 右クリックして **Create > Notebook** を選択します。
# MAGIC    - ノートブックに名前を付け、ドロップダウンから以前に作成したクラスターを選択します。
# MAGIC    - **Confirm** をクリックします。
# MAGIC
# MAGIC * セルの作成
# MAGIC    - 既存のセルの一番下に移動します。
# MAGIC    -  **(+) Code** アイコンをクリックして、新しいセルを追加します。   
# MAGIC
# MAGIC * セルの実行:
# MAGIC    - ノートブック内のセルは、セの左上隅にある **Run** ボタンを使用するか、 **Shift + Enter** を押して実行できます。
# MAGIC
# MAGIC * すべてのセルを実行する:
# MAGIC    -  **Run all** ボタンをクリックして、ノートブック内のすべてのセルを一度に実行します。
# MAGIC
# MAGIC * Python, SQL セルを作成します:
# MAGIC    - セルの右上にある言語スイッチャーセルに移動します。
# MAGIC    - セルの言語を選択します。
# MAGIC    - または、セルの上部に **%py** または **%sql** と入力します。
# MAGIC
# MAGIC * セル出力の表示:
# MAGIC    - ノートブック はデータを視覚化するためのインタラクティブなグラフの作成をサポートします。 
# MAGIC    - Spark DataFrameのスキーマを出力の一部として表示することもできます。 
# MAGIC
# MAGIC ### 左サイドバーのアクション
# MAGIC    - 左側のサイドバーと一番上のセルの間にある **Table of contents** アイコンをクリックして、notebook の表の内容にアクセスします
# MAGIC    - フォルダアイコンをクリックして、ワークスペースの **folder** 構造にアクセスします
# MAGIC    - **Catalog** アイコンに移動して、使用可能なカタログ、スキーマ、およびその他の資産のリストを取得します。 
# MAGIC    - **Assistant**  (一般公開) に移動して、コードの提案の表示、エラーの診断などを行います。
# MAGIC
# MAGIC ### 右サイドバーのアクション 
# MAGIC    - メッセージアイコンをクリックして、既存のコードに **Comment** を追加 
# MAGIC    - **MLflow experiments** アイコンを使用して、ワークスペースのエクスペリメントを作成します。
# MAGIC    - コードのバージョン管理履歴には、 **Version history** アイコンからアクセスします。
# MAGIC    - ノートブックで使用されている変数のリストを取得するには、 **Variable** アイコン に移動します。
# MAGIC    - 自分の **Environment** も表示し、Python 環境の設定を表示します。 
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### Markdown の操作
# MAGIC
# MAGIC Markdownセルの操作:
# MAGIC - Markdown セルを使用すると、書式設定されたテキストとドキュメントをノートブックに追加できます。
# MAGIC - 新しいセルを作成し、そのタイプをMarkdownに変更し、Markdown構文を使用してテキストを入力します。
# MAGIC - または、セルの上部に **%md** と入力します
# MAGIC
# MAGIC Markdownセルの編集:
# MAGIC - このセルをダブルクリックして編集を開始します
# MAGIC - 次に、 **`Esc`** を押して編集を停止します
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### Markdown の例
# MAGIC
# MAGIC # タイトル１
# MAGIC ## タイトル２
# MAGIC ### タイトル3
# MAGIC
# MAGIC 緊急放送システムのテストです。 これはあくまでもテストです。
# MAGIC
# MAGIC これはテキストで、**bold** の単語があります。
# MAGIC
# MAGIC これはテキストで、*イタリック体の* 単語があります。
# MAGIC
# MAGIC これは順序付きリストです
# MAGIC 1. 一
# MAGIC 1. 二
# MAGIC 1. 三
# MAGIC
# MAGIC これは順序なしリストです
# MAGIC * リンゴ
# MAGIC * 桃
# MAGIC * バナナ
# MAGIC
# MAGIC リンク/埋め込み HTML: <a href="https://en.wikipedia.org/wiki/Markdown" target="_blank">Markdown - Wikipedia</a>
# MAGIC
# MAGIC 画像：
# MAGIC
# MAGIC ![Spark](../Includes/images/apache-spark.png)
# MAGIC
# MAGIC そしてもちろん、テーブル:
# MAGIC
# MAGIC | 名前   | 値 |
# MAGIC |--------|-------|
# MAGIC | Yi     | 1     |
# MAGIC | Ali    | 2     |
# MAGIC | Selina | 3     |
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### 例 1: SQL コードの実行

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM wine_quality_table;

# COMMAND ----------

# MAGIC %md
# MAGIC ### 例 2: Python コードの実行

# COMMAND ----------

print("This is a Python cell!!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 例 3: Databricks Assistant の使用
# MAGIC
# MAGIC ここでは、Databricks Assistant を使用して、整数 1 から 10 を合計するための Python コードを記述する方法を示します。 
# MAGIC
# MAGIC 1. **Copy the following prompt:** Python を使用して、1 から 10 までの整数の合計をコンピュートします。 
# MAGIC 1. このセルの下に新しいコードセルを作成し、右上のアシスタントアイコンをクリックします。 または、キーボードの **Command/Alt** + **I** を押すこともできます。 
# MAGIC 1. プロンプトを貼り付けて **Generate** をクリックします。 
# MAGIC 1. クリック **Run suggested**。 出力は `55`になります。 
# MAGIC 1. 右側にある青色の **Accept** ボタンをクリックします。
# MAGIC

# COMMAND ----------

total_sum = sum(range(1, 11))
display(total_sum)

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## 7. Unity Catalogと Catalog Explorer
# MAGIC
# MAGIC アクセス許可の管理は、データとリソースにアクセスしてアクションを実行できるユーザーを制御するために不可欠です。 Unity Catalog を使用すると、データアセットの所有者は、Catalog Explorer UI または SQL コマンドを使用して権限を管理できます。

# COMMAND ----------

# MAGIC %md
# MAGIC ### UI を使用したユーザーへのテーブル権限の付与
# MAGIC
# MAGIC 1. サイドバーの **Catalog** に移動し、テーブル( `wine_quality_table`など)が保存されているカタログとスキーマを見つけます。
# MAGIC 2. スキーマ内でテーブルをクリックして **Catalog Explorer** で詳細ページを開きます。
# MAGIC 3. **Permissions** タブに移動し、**grant** をクリックします。
# MAGIC     - 権限を割り当てるユーザーまたはグループを選択します。
# MAGIC     - 付与する権限を選択します。 たとえば、assign `SELECT` (read) 権限を割り当てます。
# MAGIC     - また、より広範なロールに **Privilege presets** を使用することもできます。
# MAGIC         - **Data Reader**: カタログ内の任意のオブジェクトを読み取ることができます。
# MAGIC         ・ **Data editor**: は、カタログ内の新しいオブジェクトの読み取り、変更、および作成を行うことができます。
# MAGIC 4.  **Grant** をクリックして変更を適用します。
# MAGIC
# MAGIC > 💡 In **Catalog Explorer** では、スキーマに関連付けられた **Volumes** や **Models** など、他の資産を管理することもできます。

# COMMAND ----------

# MAGIC %md
# MAGIC ### SQL ステートメントを使用したユーザーへのテーブル権限の付与
# MAGIC
# MAGIC また、SQL で権限を付与することもできます。 次のセルを実行します。 セルの実行後に出力を表示し、前の手順を使用してCatalog Explorer内で結果を確認することもできます。

# COMMAND ----------

# MAGIC %sql
# MAGIC GRANT SELECT ON TABLE `wine_quality_table` TO `account users`;
# MAGIC SHOW GRANTS ON TABLE `wine_quality_table`

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8. コンピュート (オプション)
# MAGIC
# MAGIC 1. 左側のサイドバーで、 **compute** をクリックします。
# MAGIC
# MAGIC 2. コンピュート ページの上部に、いくつかのタブが表示されます:
# MAGIC    - **All-Purpose Compute**
# MAGIC    - **Job Compute**
# MAGIC    - **SQL Warehouses**
# MAGIC    - **Vector Search**
# MAGIC    - **Pools**
# MAGIC    - **Apps**
# MAGIC    - **Lakebase Postgres**
# MAGIC
# MAGIC 3.  **All-Purpose Compute** タブで、右上隅にある **Create with Personal Compute** ボタンをクリックします。
# MAGIC
# MAGIC 4. コンピュートインスタンスを構成できる画面が表示されます。 使用可能な **Cluster policy** をドロップダウンから選択します。例: **Personal Compute** (使用可能な場合)。
# MAGIC
# MAGIC 5. 次のようなオプションを構成できます:
# MAGIC    - **Single-node** または **multi-node**
# MAGIC    - **Access mode** (例: **single user**、**shared**)
# MAGIC    - **Node Type**
# MAGIC    - **Instance Profile**
# MAGIC    - **Tags**
# MAGIC    - その他の高度なオプション
# MAGIC
# MAGIC 6. **Summary** セクションには、次の項目があります:
# MAGIC    -  **Unity Catalog** が有効かどうか
# MAGIC    -  **Databricks Runtime** バージョン (例: ML Runtime)
# MAGIC
# MAGIC 7. このデモでは、新しいクラスターは作成しません。 **Cancel** をクリックして画面を終了します。
# MAGIC
# MAGIC
# MAGIC
# MAGIC ### Databricks のコンピューティングとランタイムについて
# MAGIC
# MAGIC Databricksは、さまざまなタスクに対してさまざまなタイプのコンピュートを提供します:
# MAGIC
# MAGIC - **Serverless Compute for Notebooks**
# MAGIC - **Serverless Compute for Jobs**
# MAGIC - **All-Purpose Compute**
# MAGIC - **Jobs Compute**
# MAGIC - **Instance Pools**
# MAGIC - **Serverless SQL Warehouses**
# MAGIC - **Classic SQL Warehouses**
# MAGIC
# MAGIC コンピュートアクセラレーションには **CPU** または **GPU** を選択することもできます。
# MAGIC
# MAGIC
# MAGIC
# MAGIC ### Photon
# MAGIC
# MAGIC Databricksには、SQLワークロードとDataFramesのパフォーマンスを大幅に向上させ、ワークロードあたりのコストを削減するネイティブベクトル化されたクエリエンジンである **Photon** が含まれます。
# MAGIC
# MAGIC
# MAGIC
# MAGIC ### サーバレスコンピュート
# MAGIC
# MAGIC **Serverless compute** インフラストラクチャを自動的に管理し、ジョブと対話型ワークロードのスケーリングを簡単かつ迅速にします。
# MAGIC
# MAGIC
# MAGIC
# MAGIC ### Databricks Runtime
# MAGIC
# MAGIC Databricks Runtimeには、次の最適化されたバージョンが含まれます:
# MAGIC - **Apache Spark**
# MAGIC - **Delta Lake**
# MAGIC - **Popular libraries** (Java, Scala, Python, R)
# MAGIC
# MAGIC
# MAGIC
# MAGIC ### Databricks 機械学習実行環境
# MAGIC
# MAGIC ML Runtimeは以下を提供します:
# MAGIC - プリインストール **ML libraries**
# MAGIC - ビルトイン **AutoML**
# MAGIC - データサイエンスとMLタスクの最適化

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## 9. Git機能(オプション)
# MAGIC
# MAGIC Databricks Workspace を使用すると、プロジェクトを Git リポジトリに接続できます。 これにより、コードでの共同作業、変更の追跡、Databricks と Git の間での作業の同期を簡単に行うことができます。 このデモでは、Git フォルダーを作成する以外に、Repos を使用した実践的な演習は提供しません。 ただし、UI を一緒に使用する動作を確認します。 
# MAGIC
# MAGIC Repos の操作方法は次のとおりです:
# MAGIC
# MAGIC **📌 注：** Repos を使用する前に、ユーザーは Databricks Workspace レベルでリソースと操作の Git 資格情報を持っている必要があります。 このドキュメント<a href="https://docs.databricks.com/en/repos/repos-setup.html#set-up-databricks-repos" target="_blank">documentation</a>に従って **User settings** から Git 資格情報を設定します。 [Databricks はレガシー Repos よりも Git フォルダーを推奨します](https://docs.databricks.com/en/repos/what-happened-repos.html).
# MAGIC
# MAGIC * **Add a repo**:
# MAGIC    - サイドバーから **workspace** に移動します。
# MAGIC    -  **Workspace Home**で、右上の **create** ボタンをクリックします。
# MAGIC    - ドロップダウンから **Git folder** を選択します。
# MAGIC    - Git repo の URL を貼り付けます。  
# MAGIC    [https://github.com/databricks/databricks-ml-examples.git](https://github.com/databricks/databricks-ml-examples.git)
# MAGIC    -  **Create Git folder** をクリックします。
# MAGIC    -  **Workspace** に戻り、Repos をクリックすると、ユーザー名のフォルダーが作成されています。 それをクリックします。 
# MAGIC    - Git フォルダー **databricks-ml-examples** は、 **get-started-with-databricks-for-data-engineering** で始まるこのコースのフォルダーとともに作成されています。 
# MAGIC
# MAGIC * **Pull Changes**:
# MAGIC    - 複製された Git フォルダ内で、フォルダ名を右クリックします
# MAGIC    - ドロップダウンから **Git** オプションを選択します
# MAGIC    - 右上隅にある **Pull** ボタンをクリックして、リポジトリを最新の変更で更新します。
# MAGIC    
# MAGIC * **Push Changes**:
# MAGIC    - 複製されたリポジトリフォルダ内で、 **Git** ボタンをクリックします。
# MAGIC    - 変更をプッシュする **branch** を選択します。
# MAGIC    -  **Push** を選択して、ローカルの変更をリモートリポジトリに送信します。 何も変更していないため、実際にはコードをコミットできないことに注意してください。 
# MAGIC
# MAGIC * **Commit Changes**:
# MAGIC    - 複製した「Git」フォルダ内で、「Git」ボタンをクリックします。
# MAGIC    - 変更を加える場所の **branch** を選択します
# MAGIC    - コミットメッセージを入力します
# MAGIC    -  **commit** を選択して、コミットメッセージとともに変更を保存します。 このコミットはプロセスのデモンストレーションのみであるため、実行しないことに注意してください。

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## 結論
# MAGIC
# MAGIC このデモでは、ワークスペースでの作業の重要な側面について説明しました。 ワークスペースのホームページ、サイドバーの操作方法、ユーザー設定の操作方法、クラスルームのセットアップを使用したデモとラボの設定方法について説明しました。 Git が Databricks とどのように統合されているかを理解するなど、ワークスペースとナビゲーション機能を調べました。 ノートブック で作業する方法と、Unity Catalog で権限を管理する方法について説明しました。 議論すべきことはまだまだたくさんありますが、これらはData Intelligence Platformのハイライトにすぎません。