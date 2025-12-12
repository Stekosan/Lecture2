# Databricks notebook source
# MAGIC %md
# MAGIC # Delta Lake へのデータの取り込み

# COMMAND ----------

# MAGIC %md
# MAGIC ## 必須 - クラシック コンピュートを選択します
# MAGIC
# MAGIC このノートブックのセルを実行する前に、ラボでクラシック コンピューティング クラスターを選択してください。  **Serverless** はデフォルトで有効になっていることに注意してください。
# MAGIC
# MAGIC 次の手順に従って、クラシック コンピュート クラスターを選択します:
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
# MAGIC 1. 左側のナビゲーションペインで **compute** を右クリックし  *Open in new tab* を選択します。
# MAGIC
# MAGIC 2. コンピューティング クラスター名の右側にある三角形のアイコンを見つけて、それをクリックします。
# MAGIC
# MAGIC 3. クラスターが起動するまで数分待ちます。
# MAGIC
# MAGIC 4. クラスターが実行されたら、上記の手順を実行してクラスターを選択します。

# COMMAND ----------

# MAGIC %md
# MAGIC ## 教室の設定
# MAGIC
# MAGIC 次のセルを実行して、このコースの作業環境を設定します。
# MAGIC
# MAGIC **注意：** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

# COMMAND ----------

# MAGIC %run ../Includes/Classroom-Setup-02

# COMMAND ----------

# MAGIC %md
# MAGIC ## A. 環境の構成と探索
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ####1. カタログとスキーマのセットアップ
# MAGIC デフォルトのカタログを **dbacademy** と一意のスキーマに設定します。 次に、使用可能なテーブルを表示して、スキーマに現在テーブルが存在しないことを確認します。

# COMMAND ----------

# MAGIC %md
# MAGIC ##### 1A. SQL コマンドの使用

# COMMAND ----------

# MAGIC %sql
# MAGIC -- 既定のカタログとスキーマを設定する
# MAGIC USE CATALOG dbacademy;
# MAGIC USE SCHEMA IDENTIFIER(DA.schema_name);
# MAGIC
# MAGIC -- スキーマで利用可能なテーブルを表示する
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %md
# MAGIC ##### 1B. PySpark の使用

# COMMAND ----------

# デフォルトのカタログとスキーマを設定する (Spark 3.4.0 以降が必要)
spark.catalog.setCurrentCatalog(DA.catalog_name)
spark.catalog.setCurrentDatabase(DA.schema_name)

# スキーマで利用可能なテーブルを表示する
spark.catalog.listTables(DA.schema_name)

# COMMAND ----------

# MAGIC %md
# MAGIC ####2. 使用可能なファイルの表示
# MAGIC スキーマの **myfiles** ボリュームで使用可能なファイルを表示します。 **employees.csv** ファイルのみが使用可能であることを確認します。
# MAGIC
# MAGIC **注：** ボリューム内のデータを参照する場合は、常に次の形式の Unity Catalog で指定されるパスを使用することに注意してください。 */Volumes/catalog_name/schema_name/volume_name/*.

# COMMAND ----------

spark.sql(f"LIST '/Volumes/dbacademy/{DA.schema_name}/myfiles/' ").display()

# COMMAND ----------

# MAGIC %md
# MAGIC ## B. Delta Lake 取り込みテクニック
# MAGIC **目的**: さまざまな方法を使用して、 **employees.csv**  ファイルから Delta テーブルを作成します。
# MAGIC
# MAGIC - CREATE TABLE AS(`CTAS`)
# MAGIC - UPLOAD UI (`User Interface`)
# MAGIC - COPY INTO
# MAGIC - AUTOLOADER (`Overview only`, `outside the scope of this module`)

# COMMAND ----------

# MAGIC %md
# MAGIC ####1. CREATE TABLE (CTAS)
# MAGIC 1. 前のデモと同様に、CREATE TABLE AS ステートメントを使用して、 **employees.csv** ファイルからテーブルを作成します。 クエリを実行し、 **current_employees_ctas** テーブルが正常に作成されたことを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC -- デモンストレーションの目的でそれが存在する場合は、テーブルを削除します。
# MAGIC DROP TABLE IF EXISTS current_employees_ctas;
# MAGIC
# MAGIC -- CTAS を使用してテーブルを作成する
# MAGIC CREATE TABLE current_employees_ctas
# MAGIC AS
# MAGIC SELECT ID, FirstName, Country, Role 
# MAGIC FROM read_files(
# MAGIC   '/Volumes/dbacademy/' || DA.schema_name || '/myfiles/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferSchema => true
# MAGIC  );
# MAGIC
# MAGIC -- スキーマで利用可能なテーブルを表示する
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %md
# MAGIC 2. テーブル **current_employees_ctas** クエリを実行し、テーブルに 4 つの行と 4 つの列が含まれていることを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM current_employees_ctas;

# COMMAND ----------

# MAGIC %md
# MAGIC ####2. UPLOAD UI
# MAGIC データの追加 UI を使用すると、さまざまなソースから Databricks にデータを手動で読み込むことができます。

# COMMAND ----------

# MAGIC %md
# MAGIC 1. ボリュームから **employees.csv** ファイルを手動でダウンロードするには、次の手順を実行します。
# MAGIC
# MAGIC    a. のナビゲーション バーにある [カタログ] アイコンを選択します。 
# MAGIC
# MAGIC    b. カタログをクリックします **(dbacademy)**
# MAGIC
# MAGIC    c. 更新アイコンを選択して、**dbacademy** カタログ を更新します。
# MAGIC
# MAGIC    d. **dbacademy** catalog を展開します。 カタログ内には、さまざまなスキーマ (データベース) が表示されます。
# MAGIC
# MAGIC    e. スキーマを展開します。 スキーマは、最初のセルのセットアップ ノートにあります。 スキーマに **Tables** と **Volumes** が含まれていることに注意してください。
# MAGIC
# MAGIC    f. **Volumes** を展開し、次に **myfiles** を展開します。 **myfiles** ボリュームには、**employees.csv** という名前の CSV ファイルが 1 つ含まれている必要があります。 
# MAGIC
# MAGIC    g. **employees.csv** ファイルの右側にあるケバブメニューをクリックし、 **Download Volume file** を選択します。これにより、CSVファイルがブラウザのダウンロードフォルダにダウンロードされます。

# COMMAND ----------

# MAGIC %md
# MAGIC 2. 次の手順を実行して、 **employees.csv** ファイルをスキーマに手動でアップロードします。 これは、ローカルファイルをDatabricksに読み込むのを模倣:
# MAGIC
# MAGIC    a. ナビゲーションバーで、スキーマを選択します。 
# MAGIC
# MAGIC    b. スキーマの横にある省略記号 (3 つのドット) アイコンをクリックし、 **Open in Catalog Explorer** を選択します。
# MAGIC
# MAGIC    c. **Create** ドロップダウンアイコンを選択し![create_drop_down](../Includes/images/create_drop_down.png) **table** を選択します。
# MAGIC
# MAGIC    d. 以前にダウンロードした **employees.csv** をブラウザの利用可能なセクションで選択するか、**Browse** を選択してダウンロードフォルダに移動し、 **employees.csv** ファイルを選択します。

# COMMAND ----------

# MAGIC %md
# MAGIC 3. UPLOAD UI を使用して Delta テーブルを作成するには、次の手順を実行します。
# MAGIC
# MAGIC    a. UI で、テーブルが catalog **dbacademy** と一意のスキーマに作成されることを確認します。 
# MAGIC
# MAGIC    b. **table name** で、テーブルに **current_employees_ui** という名前を付けます。
# MAGIC
# MAGIC    c. 画面下部の **Create table** ボタンを選択して、テーブルを作成します。
# MAGIC
# MAGIC    d. テーブルが正常に作成されたことを確認します。 次に、Catalog Explorer ブラウザを閉じます。
# MAGIC
# MAGIC **例**
# MAGIC <br></br>
# MAGIC
# MAGIC ![create_table_ui](../Includes/images/create_table_ui.png)
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC 4. SHOW TABLES ステートメントを使用して、スキーマで使用可能なテーブルを表示します。  **current_employees_ui** テーブルが作成されたことを確認します。 
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %md
# MAGIC 5. 最後に、テーブルをクエリしてその内容を確認します。
# MAGIC
# MAGIC **メモ**: UPLOAD UI を使用してテーブルをアップロードし、名前を **current_employees_ui** にしなかった場合は、エラーが返されます。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees_ui;

# COMMAND ----------

# MAGIC %md
# MAGIC ####3. COPY INTO
# MAGIC **employees.csv** ファイルから [COPY INTO](https://docs.databricks.com/en/sql/language-manual/delta-copy-into.html) ステートメントを使用してテーブルを作成します。 
# MAGIC
# MAGIC `COPY INTO` ステートメントは、ファイルの場所から Delta テーブルにデータを増分読み込みします。 これは再試行可能でべき等な操作です。 ソースの場所にある既にロードされたファイルはスキップされます。 これは、ファイルがロードされてから変更されている場合でも当てはまります。

# COMMAND ----------

# MAGIC %md
# MAGIC 1. **current_employees_copyinto** という名前の空のテーブルを作成し、列のデータ型を定義します。
# MAGIC
# MAGIC **注意：** また、列のない空のテーブルを作成し、 `COPY INTO`を使用してスキーマを進化させることもできます。

# COMMAND ----------

# MAGIC %sql
# MAGIC -- デモンストレーションの目的でそれが存在する場合は、テーブルを削除します。
# MAGIC DROP TABLE IF EXISTS current_employees_copyinto;
# MAGIC
# MAGIC -- 列のデータ型を指定して空のテーブルを作成する
# MAGIC CREATE TABLE current_employees_copyinto (
# MAGIC   ID INT,
# MAGIC   FirstName STRING,
# MAGIC   Country STRING,
# MAGIC   Role STRING
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC 2. `COPY INTO` ステートメントを使用して、Unity Catalog で指定されたパスを使用して、**myfiles** ボリューム (現在は **employees.csv** ファイルのみが存在します) からすべてのファイルを読み込みます。 データが  **current_employees_copyinto** テーブルにロードされたことを確認します。
# MAGIC    
# MAGIC     次の点を確認します:
# MAGIC     - **num_affected_rows** は 4 です
# MAGIC     - **num_inserted_rows** は 4 です
# MAGIC     - **num_skipped_correct_files** は 0 です

# COMMAND ----------

spark.sql(f'''
COPY INTO current_employees_copyinto
  FROM '/Volumes/dbacademy/{DA.schema_name}/myfiles/'
  FILEFORMAT = CSV
  FORMAT_OPTIONS (
      'header' = 'true', 
      'inferSchema' = 'true'
    )
  ''').display()

# COMMAND ----------

# MAGIC %md
# MAGIC 3. **current_employees_copyinto** テーブルにクエリを実行し、4 行すべてが Delta テーブルに正しくコピーされたことを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees_copyinto;

# COMMAND ----------

# MAGIC %md
# MAGIC 4. `COPY INTO` ステートメントを再度実行し、既にロードされているボリュームからそれがデータを再追加していないことを確認します。 `COPY INTO` は再試行可能でべき等な操作です — 既に読み込まれているソースの場所にあるファイルはスキップされます。   
# MAGIC     - **num_affected_rows** は 0 です
# MAGIC     - **num_inserted_rows** は 0 です
# MAGIC     - **num_skipped_correct_files** は 0 です
# MAGIC
# MAGIC

# COMMAND ----------

spark.sql(f'''
COPY INTO current_employees_copyinto
  FROM '/Volumes/dbacademy/{DA.schema_name}/myfiles/'
  FILEFORMAT = CSV
  FORMAT_OPTIONS (
      'header' = 'true', 
      'inferSchema' = 'true'
    )
  ''').display()

# COMMAND ----------

# MAGIC %md
# MAGIC 5. 以下のスクリプトを実行して、**myfiles** ボリューム内に **employees2.csv** という名前の追加の CSV ファイルを作成します。結果を確認し、ボリューム内に元の **employees.csv** ファイルと新しい **employees2.csv** ファイルの2つの CSV ファイルが含まれていることを確認してください。

# COMMAND ----------

## ボリュームに新しい employees2.csv ファイルを作成します
DA.create_employees_csv2()

## myfiles ボリューム内のファイルを表示する
files = dbutils.fs.ls(f'/Volumes/dbacademy/{DA.schema_name}/myfiles')
display(files)

# COMMAND ----------

# MAGIC %md
# MAGIC 6. 新しい **employees2.csv** ファイルを直接クエリします。 CSV ファイルに 2 行のみ存在することを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 
# MAGIC   ID, 
# MAGIC   FirstName, 
# MAGIC   Country, 
# MAGIC   Role 
# MAGIC FROM read_files(
# MAGIC   '/Volumes/dbacademy/' || DA.schema_name || '/myfiles/employees2.csv',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferSchema => true
# MAGIC  );

# COMMAND ----------

# MAGIC %md
# MAGIC 7. ボリュームのパスを使用して `COPY INTO` ステートメントを再度実行します。 新しい **employees2.csv** ファイルの 2 行だけが **current_employees_copyinto** テーブルに追加されることに注意してください。
# MAGIC
# MAGIC     - **num_affected_rows** は 2 です
# MAGIC     - **num_inserted_rows** は 2 です
# MAGIC     - **num_skipped_correct_files** は 0 です

# COMMAND ----------

spark.sql(f'''
COPY INTO current_employees_copyinto
  FROM '/Volumes/{DA.catalog_name}/{DA.schema_name}/myfiles/'
  FILEFORMAT = CSV
  FORMAT_OPTIONS (
      'header' = 'true', 
      'inferSchema' = 'true'
    )
  ''').display()

# COMMAND ----------

# MAGIC %md
# MAGIC 8. updated **current_employees_copyinto** テーブルを表示し、それに追加された新しいデータを含む 6 行が含まれていることを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees_copyinto;

# COMMAND ----------

# MAGIC %md
# MAGIC 9. テーブルの履歴を表示します。 3 つのバージョンがあることに注意してください。
# MAGIC     - **Version 0** は、CREATE TABLE ステートメントによって作成される最初の空のテーブルです。
# MAGIC     - **Version 1** は、 `COPY INTO` ファイルを Delta テーブルにロードした最初の **employees.csv** ステートメントです。
# MAGIC     - **Version 2** は、新しい `COPY INTO` ファイルを Delta テーブルにのみロードした2番目の **employees2.csv** ステートメントです。

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY current_employees_copyinto;

# COMMAND ----------

# MAGIC %md
# MAGIC ####4. AUTO LOADER
# MAGIC
# MAGIC **注： Auto Loader is outside the scope of this course.**
# MAGIC
# MAGIC Auto Loader 追加の設定なしで、クラウドストレージに到着した新しいデータファイルを段階的かつ効率的に処理します。
# MAGIC
# MAGIC ![autoloader](../Includes/images/autoloader.png)
# MAGIC
# MAGIC Auto Loaderを使用する主な利点は次のとおりです:
# MAGIC - ファイルの状態管理なし: ソースは、新しいファイルがクラウドストレージに到達すると、段階的に処理します。 どのファイルが到着したかに関する状態情報を管理する必要はありません。
# MAGIC - スケーラブル： ソースは、ディレクトリ内のすべてのファイルを一覧表示することなく、クラウドサービスとRocksDBを活用することで、到着した新しいファイルを効率的に追跡します。 このアプローチは、ディレクトリ内に何百万ものファイルがある場合でもスケーラブルです。
# MAGIC - 使いやすい: ソースは、ファイルの増分処理に必要な通知およびメッセージ キュー サービスを自動的に設定します。 お客様側でのセットアップは必要ありません。
# MAGIC
# MAGIC ドキュメントを確認する
# MAGIC [Auto Loaderとは](https://docs.databricks.com/en/ingestion/auto-loader/index.html) 詳細については、こちらをご覧ください。

# COMMAND ----------

# MAGIC %md
# MAGIC ## C. クリーンアップ
# MAGIC 1. デモンストレーションテーブルを削除します。

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP TABLE IF EXISTS current_employees_ctas;
# MAGIC DROP TABLE IF EXISTS current_employees_ui;
# MAGIC DROP TABLE IF EXISTS current_employees_copyinto;
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %md
# MAGIC 2. **employees2.csv** ファイルを削除します。

# COMMAND ----------

## myfiles ボリュームから employees2.csv を削除
dbutils.fs.rm(f"/Volumes/{DA.catalog_name}/{DA.schema_name}/myfiles/employees2.csv")