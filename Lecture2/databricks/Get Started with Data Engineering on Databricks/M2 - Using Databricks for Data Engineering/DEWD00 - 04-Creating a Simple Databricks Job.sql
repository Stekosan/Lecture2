-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 単純な Databricks ジョブの作成
-- MAGIC
-- MAGIC Databricks Jobs (Lakeflow ジョブ) は、Databricks のすべての処理タスクをスケジュールおよび調整できるツールのコレクションを提供します。
-- MAGIC
-- MAGIC **目的：** 前のデモで作成したパイプラインを使用して、ジョブに 2 つのタスクを作成します。 パイプラインは、デモンストレーションのために 2 つの ノートブック に分かれています。
-- MAGIC - **DEWD00 - 04A-タスク 1 - 設定 - ブロンズ**
-- MAGIC - **DEWD00 - 04B-タスク 2 - シルバー - ゴールド**
-- MAGIC
-- MAGIC
-- MAGIC **注:** このデータエンジニアリングタスクに DLT パイプラインを使用することもできますが、DLT はこのコースの範囲外です。 DLT は、追加のタスクを含むワークフロー内でスケジュールできます。
-- MAGIC

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 必須 - クラシック コンピュートを選択します
-- MAGIC
-- MAGIC このノートブックのセルを実行する前に、ラボでクラシック コンピューティング クラスターを選択してください。  **Serverless** はデフォルトで有効になっていることに注意してください。
-- MAGIC
-- MAGIC 次の手順に従って、クラシック コンピュート クラスターを選択します:
-- MAGIC
-- MAGIC
-- MAGIC 1. このノートブックの右上に移動し、ドロップダウン メニューをクリックしてクラスターを選択します。 デフォルトでは、ノートブックは **Serverless** を使用します。
-- MAGIC
-- MAGIC 2. クラスターが使用可能な場合は、それを選択し、次のセルに進みます。 クラスターが表示されない場合:
-- MAGIC
-- MAGIC    - ドロップダウンで **More** をクリックします。
-- MAGIC
-- MAGIC    -  **Attach to an existing compute resource** ウィンドウで、最初のドロップダウンを使用して一意のクラスターを選択します。
-- MAGIC
-- MAGIC **注:** クラスターが終了した場合、クラスターを選択するために再起動が必要になることがあります。 手順は次のとおりです:
-- MAGIC
-- MAGIC 1. 左側のナビゲーションペインで **Compute** を右クリックし *Open in new tab* を選択します。
-- MAGIC
-- MAGIC 2. コンピューティング クラスター名の右側にある三角形のアイコンを見つけて、それをクリックします。
-- MAGIC
-- MAGIC 3. クラスターが起動するまで数分待ちます。
-- MAGIC
-- MAGIC 4. クラスターが実行されたら、上記の手順を実行してクラスターを選択します。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## クラスルームの設定
-- MAGIC
-- MAGIC 次のセルを実行して、このコースの作業環境を設定します。
-- MAGIC
-- MAGIC **注:** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

-- COMMAND ----------

-- MAGIC %run ../Includes/Classroom-Setup-04

-- COMMAND ----------

-- MAGIC %md
-- MAGIC
-- MAGIC ## 1. Lakeflow ジョブ構成の生成
-- MAGIC
-- MAGIC この lakeflow ジョブを構成するには、特定のユーザーに固有のパラメーターが必要です。
-- MAGIC
-- MAGIC 以下のセルを実行して、以降の手順で Lakeflow ジョブを構成するために使用する値を出力します。

-- COMMAND ----------

-- MAGIC %python
-- MAGIC DA.print_lakeflow_job_info()

-- COMMAND ----------

-- MAGIC %md
-- MAGIC
-- MAGIC ## 2. ノートブックタスクを使用したジョブの構成
-- MAGIC
-- MAGIC ジョブ UI を使用して複数のタスクを含むワークロードをオーケストレーションする場合、常に 1 つのタスクを含むジョブを作成することから始め、必要に応じてさらに追加できます。
-- MAGIC
-- MAGIC 上記の ノートブック (**DEWD00 - 04A-タスク 1 - 設定 - ブロンズ** および  **DEWD00 - 04B-タスク 2 - シルバー - ゴールド**) を使用して 2 つのタスクを持つ Lakeflow ジョブを作成するには、以下を実行します。
-- MAGIC
-- MAGIC 1. サイドバーの **Jobs & Pipelines** ボタンを右クリックし、新しいタブでリンクを開きます。 このようにして、必要に応じてこれらの手順を参照できます。
-- MAGIC
-- MAGIC 2. **Jobs & Pipelines** タブが表示されていることを確認します。
-- MAGIC
-- MAGIC 3. 右側で **Create -> Job**を選択します。
-- MAGIC
-- MAGIC 4. 画面の左上に、上記の **Job name** を入力して、Lakeflow ジョブの名前を追加します。
-- MAGIC
-- MAGIC 5. Lakeflow ジョブとタスクを以下のように構成します。 この手順では、上記のセル出力で指定された値が必要になります。
-- MAGIC 6. **注**：続行する前に、LakeflowジョブUIがオフになっていることを確認してください。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC
-- MAGIC ### タスク 1 の作成
-- MAGIC | 設定 | 指示 |
-- MAGIC |--|--|
-- MAGIC | タスク名 | Enter **Setup-Bronze** |
-- MAGIC | 種類 |  **notebook** を選択します。 ドロップダウンリストで、スケジュールできるさまざまなタイプの Lakeflow ジョブに注意してください |
-- MAGIC | ソース | 選択 **workspace** |
-- MAGIC | パス | ナビゲータを使用して、 **DEWD00 - 04A-LakeFlow Task 1 - Setup - Bronze** ノートブックを指定します。 上記のパスを使用して、ノートブックを見つけやすくします。 |
-- MAGIC | コンピュート | ドロップダウン メニューの  **Existing All Purpose Compute** で、クラスターを選択します |
-- MAGIC | 作成 |  **create task** ボタンを選択してタスクを作成します |
-- MAGIC
-- MAGIC **注意**:  All-Purpose クラスターを選択すると、 All-Purpose コンピューティングとしてどのように課金されるかについて警告が表示される場合があります。 運用ジョブは、より低い料金で請求されるため、ワークロードに適したサイズの新しいジョブ クラスターに対して常にスケジュールする必要があります。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### タスク 2 の作成
-- MAGIC | 設定 | 指示 |
-- MAGIC |--|--|
-- MAGIC | 新しいタスク | ジョブ内で **Add task** を選択します。 次に、 **Notebook** を選択します。|
-- MAGIC | タスク名 | 入力します **Silver-Gold** |
-- MAGIC | 種類 |  **Notebook**を選択します。 ドロップダウンリストで、スケジュールできるさまざまなタイプの Lakeflow ジョブに注意してください |
-- MAGIC | ソース | **Workspace** を選択 |
-- MAGIC | パス | ナビゲーターを使用して、 **DEWD00 - 04B-LakeFlow Task 2 - Silver - Gold** ノートブックを指定します。 上記のパスを使用して、ノートブックを見つけやすくします。 |
-- MAGIC | コンピュート | ドロップダウン メニューの  **Existing All Purpose Compute** で、クラスターを選択します |
-- MAGIC | 作成 |  **Create task** ボタンを選択してタスクを作成します |
-- MAGIC
-- MAGIC **メモ**: All-Purpose クラスターを選択すると、All-Purpose コンピューティングとしてどのように課金されるかについて警告が表示される場合があります。 運用ジョブは、より低い料金で請求されるため、ワークロードに適したサイズの新しいジョブ クラスターに対して常にスケジュールする必要があります。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC
-- MAGIC
-- MAGIC ## 3. スケジュール オプションを探る
-- MAGIC スケジュール オプションを調べるには、次のステップを実行します。
-- MAGIC
-- MAGIC 1. ジョブ UI の右側で、**Schedules & Triggers** セクション を見つけます。
-- MAGIC
-- MAGIC 2.  **Add trigger** ボタンを選択して、スケジュール オプションを確認します。
-- MAGIC
-- MAGIC 3.  **trigger type**を **none (manual**) から **Scheduled** に変更すると、cronスケジューリングUIが表示されます。
-- MAGIC
-- MAGIC       - このUIには、LakeFlowジョブの時系列のスケジューリングを設定するための広範なオプションが用意されています。 UIで設定した内容はcron構文で出力でき、UIが必要な場合にカスタム設定が利用できない場合は編集できます。
-- MAGIC    
-- MAGIC 4.  **cancel** を選択して、ジョブの詳細に戻ります。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 4. ジョブの実行
-- MAGIC **run now** を、**Job details** の上で選択してジョブを実行します。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 5. ジョブ実行の確認
-- MAGIC
-- MAGIC ジョブ実行を確認するには、次のようにします:
-- MAGIC
-- MAGIC 1. ジョブの詳細 ページで、画面の左上にある **runs** タブを選択します (現在は **tasks** タブが表示されているはずです)
-- MAGIC
-- MAGIC 2. あなたのジョブを見つけてください。
-- MAGIC
-- MAGIC 3. **start time** 列の下にあるタイムスタンプフィールドをクリックして、出力の詳細を開きます。
-- MAGIC
-- MAGIC     - **ジョブがまだ実行中の場合**、右側のパネルに **status** of **`Pending`** または **`Running`** ノートブックのアクティブ状態が表示されます。
-- MAGIC
-- MAGIC     - ジョブが完了し **た場合は**、ノートブックの完全な実行が **status** **`Succeeded`** または **`Failed`** と共に右側のパネルに表示されます。