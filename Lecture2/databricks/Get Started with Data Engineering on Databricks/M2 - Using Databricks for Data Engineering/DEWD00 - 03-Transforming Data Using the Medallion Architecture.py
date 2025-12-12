# Databricks notebook source
# MAGIC %md
# MAGIC # メダリオン・アーキテクチャを使用したデータ変換
# MAGIC ![medallion_architecture](../Includes/images/medallion_architecture.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 必須 - クラシック コンピュートを選択します
# MAGIC
# MAGIC このノートブックのセルを実行する前に、ラボでクラシック コンピューティング クラスターを選択してください。  **Serverless** はデフォルトで有効になっていることに注意してください。
# MAGIC
# MAGIC 次の手順に従って、クラシック コンピュート クラスターを選択します。
# MAGIC
# MAGIC
# MAGIC 1. このノートブックの右上に移動し、ドロップダウン メニューをクリックしてクラスターを選択します。 デフォルトでは、ノートブックは **Serverless** を使用します。
# MAGIC
# MAGIC 2. クラスターが使用可能な場合は、それを選択し、次のセルに進みます。 クラスターが表示されない場合:
# MAGIC
# MAGIC    - ドロップダウンで **More** をクリックします。
# MAGIC
# MAGIC    -  **Attach to an existing compute resource** ウィンドウで、最初のドロップダウンを使用して一意のクラスターを選択します。
# MAGIC
# MAGIC **注意：** クラスターが終了した場合、クラスターを選択するために再起動が必要になることがあります。 手順は次のとおりです:
# MAGIC
# MAGIC 1. 左側のナビゲーションペインで **Compute** を右クリックし *Open in new tab* を選択します。
# MAGIC
# MAGIC 2. コンピューティング クラスター名の右側にある三角形のアイコンを見つけて、それをクリックします。
# MAGIC
# MAGIC 3. クラスターが起動するまで数分待ちます。
# MAGIC
# MAGIC 4. クラスターが実行されたら、上記の手順を実行してクラスターを選択します。

# COMMAND ----------

# MAGIC %md
# MAGIC ## クラスルームの設定
# MAGIC
# MAGIC 次のセルを実行して、このコースの作業環境を設定します。
# MAGIC
# MAGIC **注意：** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

# COMMAND ----------

# MAGIC %run ../Includes/Classroom-Setup-03

# COMMAND ----------

# MAGIC %md
# MAGIC ## A. 環境の構成と探索

# COMMAND ----------

# MAGIC %md
# MAGIC 1. デフォルトのカタログを **dbacademy** に設定し、スキーマを特定のスキーマに設定します。 次に、現在のカタログとスキーマをビューします。

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG dbacademy;
# MAGIC USE SCHEMA IDENTIFIER(DA.schema_name);
# MAGIC
# MAGIC SELECT current_catalog(), current_schema()

# COMMAND ----------

# MAGIC %md
# MAGIC 2. スキーマの **myfiles** ボリュームで使用可能なファイルを表示します。 ボリュームに 2 つの CSV ファイルが含まれていることを確認します **employees.csv** および **employees2.csv**。

# COMMAND ----------

spark.sql(f"LIST '/Volumes/dbacademy/{DA.schema_name}/myfiles/' ").display()

# COMMAND ----------

# MAGIC %md
# MAGIC ## B. メダリオンアーキテクチャの簡単な例
# MAGIC
# MAGIC **目的**： スケジュールに従って実行できるジョブを作成します。 このパイプラインは:
# MAGIC
# MAGIC 1. **myfiles** ボリュームからすべての CSV ファイルを取り込み、ブロンズテーブルを作成します。
# MAGIC 2. 新しい列を追加してブロンズ テーブルを準備し、シルバー テーブルを作成します。
# MAGIC 3. コンシューマー向けのゴールド集計テーブルを作成します。

# COMMAND ----------

# MAGIC %md
# MAGIC ### BRONZE
# MAGIC **目的：**  **myfiles** ボリューム内のすべての CSV ファイルを使用してテーブルを作成します。

# COMMAND ----------

# MAGIC %md
# MAGIC 1. セルを実行して、次の手順を行います:
# MAGIC
# MAGIC     - ステートメントは `DROP TABLE IF EXISTS` テーブルがすでに存在する場合、**current_employees_bronze** テーブルを削除します(デモンストレーションの目的で)。
# MAGIC     
# MAGIC     - `CREATE TABLE IF NOT EXISTS` ステートメントは、Deltaテーブル **current_employees_bronze** を作成し、それがまだ存在しない場合は、その列を定義します。
# MAGIC     
# MAGIC     -  `COPY INTO` ステートメント:
# MAGIC         - スキーマ内の  **myfiles**  ボリュームからすべての CSV ファイルを  **current_employees_bronze**  テーブルにロードします。
# MAGIC         - 最初の行をヘッダーとして使用し、CSV ファイルからスキーマを推測します。
# MAGIC     
# MAGIC     - final `SELECT` クエリは、**current_employees_bronze** テーブルのすべての行を表示します。
# MAGIC
# MAGIC
# MAGIC 結果を表示し、テーブルに **6 rows**と **4 columns** が含まれていることを確認します。
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC -- デモンストレーションの目的でそれが存在する場合は、テーブルを削除します。
# MAGIC DROP TABLE IF EXISTS current_employees_bronze;
# MAGIC
# MAGIC -- 空のテーブルと列を作成する
# MAGIC CREATE TABLE IF NOT EXISTS current_employees_bronze (
# MAGIC   ID INT,
# MAGIC   FirstName STRING,
# MAGIC   Country STRING,
# MAGIC   Role STRING
# MAGIC   );

# COMMAND ----------

## ブロンズ未加工の取り込みテーブルを作成し、行に CSV ファイル名を含めます
spark.sql(f'''
  COPY INTO current_employees_bronze
  FROM '/Volumes/dbacademy/{DA.schema_name}/myfiles/'
  FILEFORMAT = CSV
  FORMAT_OPTIONS (
    'header' = 'true', 
    'inferSchema' = 'true'
)
''').display()

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees_bronze;

# COMMAND ----------

# MAGIC %md
# MAGIC ### SILVER
# MAGIC **目的**: ブロンズ テーブルを変換し、シルバー テーブルを作成します。
# MAGIC
# MAGIC 1. **current_employees_silver** テーブルを **current_employees_bronze** テーブルから作成します。 
# MAGIC
# MAGIC     テーブルは次のようになります:
# MAGIC     - 列 **ID**, **FirstName**, **Country** を選択します。
# MAGIC     - **Role** 列を大文字に変換します。
# MAGIC     - 新しい列を 2 つ追加します。 **CurrentTimeStamp** and **CurrentDate**。

# COMMAND ----------

# MAGIC %sql
# MAGIC -- 最終的なシルバーテーブルにデータをマージするために使用する一時ビューを作成する
# MAGIC CREATE OR REPLACE TABLE current_employees_silver AS 
# MAGIC SELECT 
# MAGIC   ID,
# MAGIC   FirstName,
# MAGIC   Country,
# MAGIC   upper(Role) as Role,                 -- [ロール] 列を大文字にします
# MAGIC   current_timestamp() as CurrentTimeStamp,    -- 現在の日付と時刻を取得する
# MAGIC   date(CurrentTimeStamp) as CurrentDate       -- 日付を取得する
# MAGIC FROM current_employees_bronze;

# COMMAND ----------

# MAGIC %md
# MAGIC 2. テーブル **current_employees_silver** を表示します。 テーブルに 6 つの行と 6 つの列が含まれていることを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees_silver;

# COMMAND ----------

# MAGIC %md
# MAGIC ### GOLD
# MAGIC **目的：** シルバーテーブルを集計して、最終的なゴールドテーブルを作成します。

# COMMAND ----------

# MAGIC %md
# MAGIC 1. ロール別の従業員の総数を集計する **temp_view_total_roles** という名前の一時ビューを作成します。 次に、ビューの結果を表示します。

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW temp_view_total_roles AS 
# MAGIC SELECT
# MAGIC   Role, 
# MAGIC   count(*) as TotalEmployees
# MAGIC FROM current_employees_silver
# MAGIC GROUP BY Role;
# MAGIC
# MAGIC
# MAGIC SELECT *
# MAGIC FROM temp_view_total_roles;

# COMMAND ----------

# MAGIC %md
# MAGIC 2. 最終的なゴールドテーブル **total_roles_gold** を指定した列で作成します。

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS total_roles_gold (
# MAGIC   Role STRING,
# MAGIC   TotalEmployees INT
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC 3. 集計された一時ビュー **temp_view_total_rows** のすべての行を **total_roles_gold** テーブルに挿入し、テーブル内の既存のデータを上書きします。 これにより、テーブル内のデータが上書きされますが、既存のスキーマとテーブルの定義とプロパティは保持されます。
# MAGIC
# MAGIC     次の点を確認します:
# MAGIC     - **num_affected_rows** は *4* です。
# MAGIC     - **num_inserted_rows** は *4* です。

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT OVERWRITE TABLE total_roles_gold
# MAGIC SELECT * 
# MAGIC FROM temp_view_total_roles;

# COMMAND ----------

# MAGIC %md
# MAGIC 4. **total_roles_gold** テーブルにクエリーを実行して、ロール別の従業員の総数を表示します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM total_roles_gold;

# COMMAND ----------

# MAGIC %md
# MAGIC 5.  **total_roles_gold** テーブルの履歴を表示します。

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY total_roles_gold;

# COMMAND ----------

# MAGIC %md
# MAGIC ## C. データガバナンスとセキュリティ
# MAGIC **目標：** **total_roles_gold** テーブルのリネージを表示し、その権限を設定する方法を学習します。

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. スキーマを **Catalog Explorer**で開くには、次の手順を実行します。
# MAGIC
# MAGIC -  左側のナビゲーション バーにある [カタログ] アイコン ![catalog_icon](../Includes/images/catalog_icon.png) を選択します。 
# MAGIC
# MAGIC -  検索バーにモジュールのカタログ名を入力します (**dbacademy**)。
# MAGIC
# MAGIC -  更新アイコンを選択して ![refresh_icon](../Includes/images/refresh_icon.png)**dbacademy** カタログ 更新します。
# MAGIC
# MAGIC -  **dbacademy** カタログ を展開します。 カタログ内には、さまざまなスキーマ (データベース) が表示されます。
# MAGIC
# MAGIC -  スキーマを見つけて選択します。 スキーマは、最初のセルのセットアップ ノートにあります。 
# MAGIC
# MAGIC -  スキーマの右側にあるオプションアイコン  ![options_icon](../Includes/images/options_icon.png) をクリックし **Open in Catalog Explorer** を選択します。
# MAGIC
# MAGIC -  デモで作成した 4 つのテーブルは、次のようになります。 **current_employees_bronze**、 **current_employees_silver**、 **total_roles_gold** および **wine_quality_table** がスキーマの **Catalog Explorer** に表示されます。
# MAGIC   - **current_employees_bronze**
# MAGIC   - **current_employees_silver**
# MAGIC   - **total_roles_gold**
# MAGIC   - **wine_quality_table**
# MAGIC
# MAGIC -  **Catalog Explorer** で**total_roles_gold** テーブルを選択します。
# MAGIC
# MAGIC **Catalog Explorer** タブを開いたままにしておきます。

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. Catalog Explorer で **total_roles_gold** テーブルの権限、履歴、系列、およびインサイトを表示するには、以下を実行します:
# MAGIC
# MAGIC a.  **permissions**。 
# MAGIC
# MAGIC    -  **permissions** タブを選択します。 これにより、テーブルに対するすべての権限が表示されます。 現在、テーブルには権限が設定されていません。
# MAGIC
# MAGIC    -  **Grant** を選択します。 これにより、複数のプリンシパルを追加し、それらに権限を割り当てることができます。 ユーザーは、テーブルのカタログとスキーマにアクセスできる必要があります。
# MAGIC    
# MAGIC    -  **cancel** を選択します。 
# MAGIC
# MAGIC b. **history**
# MAGIC
# MAGIC    -  **history** タブを選択します。 これにより、テーブルの履歴が表示されます。 現在 **total_roles_gold** テーブルには 2 つのバージョンがあります。
# MAGIC
# MAGIC c. **lineage**
# MAGIC
# MAGIC    -  **lineage** タブを選択します。 これにより、テーブルのリネージが表示されます。 **current_employees_silver** テーブルが表示されることを確認します。
# MAGIC
# MAGIC    - **See lineage graph** ボタン ![see_lineage_graph_button](../Includes/images/see_lineage_graph_button.png)を選択します。 これにより、テーブルのリネージが視覚的に表示されます。 ![plus_button](../Includes/images/plus_button.png) アイコンを選択すると追加情報が表示されます。
# MAGIC
# MAGIC    - リネージグラフを閉じます。
# MAGIC
# MAGIC d. **Insights**
# MAGIC
# MAGIC    -  **Insights** タブを選択します。  **Catalog Explorer** の 知見タブを使用して、Unity Catalog に登録されているテーブルの最も頻繁な最近のクエリとユーザーを表示できます。 知見タブでは、過去 30 日間の頻繁なクエリとユーザー アクセスに関するレポートが表示されます。
# MAGIC    
# MAGIC e. **Catalog Explorer** ブラウザタブを閉じます。

# COMMAND ----------

# MAGIC %md
# MAGIC ##D. クリーンアップ
# MAGIC 1. ビューとテーブルを削除します。

# COMMAND ----------

# MAGIC %sql
# MAGIC -- テーブルを削除します。
# MAGIC DROP TABLE IF EXISTS current_employees_bronze;
# MAGIC DROP TABLE IF EXISTS current_employees_silver;
# MAGIC DROP TABLE IF EXISTS total_roles_gold;