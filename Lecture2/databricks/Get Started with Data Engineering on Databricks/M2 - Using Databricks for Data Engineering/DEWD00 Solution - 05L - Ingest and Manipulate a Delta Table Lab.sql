-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Delta テーブルの取り込みと操作 ラボ
-- MAGIC
-- MAGIC このノートブックでは、Delta Lake がデータlakehouseにもたらす機能の一部をハンズオンで確認します。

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
-- MAGIC    - **Attach to an existing compute resource** ウィンドウで、最初のドロップダウンを使用して一意のクラスターを選択します。
-- MAGIC
-- MAGIC **注:** クラスターが終了した場合、クラスターを選択するために再起動が必要になることがあります。 手順は次のとおりです:
-- MAGIC
-- MAGIC 1. 左側のナビゲーションペインで **compute** を右クリックし *Open in new tab* を選択します。
-- MAGIC
-- MAGIC 2. コンピューティング クラスター名の右側にある三角形のアイコンを見つけて、それをクリックします。
-- MAGIC
-- MAGIC 3. クラスターが起動するまで数分待ちます。
-- MAGIC
-- MAGIC 4. クラスターが実行されたら、上記の手順を実行してクラスターを選択します。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 教室の設定
-- MAGIC
-- MAGIC 次のセルを実行して、このコースの作業環境を設定します。
-- MAGIC
-- MAGIC **注：** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

-- COMMAND ----------

-- MAGIC %run ../Includes/Classroom-Setup-05L

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 演習の開始

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 1. 現在のカタログを **dbacademy** に設定し、スキーマを特定のスキーマに設定します。
-- MAGIC
-- MAGIC     **ヒント**:
-- MAGIC     - Catalog: `USE CATALOG`
-- MAGIC     - Schema: `IDENTIFIER(DA.schema_name) (or you can hardcode your schema name)`

-- COMMAND ----------

USE CATALOG dbacademy;
USE SCHEMA IDENTIFIER(DA.schema_name);

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 2. クエリーを実行して、現在のカタログとスキーマを表示します。 結果にモジュールのカタログ (**dbacademy**) と特定のスキーマが表示されていることを確認します。

-- COMMAND ----------

SELECT current_catalog(), current_schema()

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 3. スキーマで使用可能なボリュームを表示し、 **taxi_files** ボリュームがリストされていることを確認します。

-- COMMAND ----------

SHOW VOLUMES;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 4. ボリューム内のファイルを一覧表示し **taxi_files**  **name**  列をチェックして、ボリュームに保存されているファイルの種類を確認します。 アンダースコア (_) で始まるその他のファイルはすべて無視してください。
-- MAGIC
-- MAGIC **ヒント**: ボリュームにアクセスするには、次のパス形式を使用します: */Volumes/catalog_name/schema_name/volume_name/*.

-- COMMAND ----------

-- MAGIC %python
-- MAGIC spark.sql(f"LIST '/Volumes/{DA.catalog_name}/{DA.schema_name}/taxi_files'").display()

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 5. ボリューム パスを直接クエリし、適切なファイル形式を使用してファイル内のデータをプレビューします。 ボリュームへのパスの周囲にバッククォートを必ず使用してください。
-- MAGIC
-- MAGIC **ヒント**: SELECT * FROM \<file-format\>. \`\<path-to-volume-taxi_files\>\`

-- COMMAND ----------

-- MAGIC %python
-- MAGIC spark.sql(f'''SELECT *
-- MAGIC FROM csv.`/Volumes/{DA.catalog_name}/{DA.schema_name}/taxi_files`
-- MAGIC LIMIT 10
-- MAGIC ''').display()

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 6. スキーマに次の列を含む **taxitrips_bronze** というテーブルを作成します:
-- MAGIC | フィールド名 | フィールドの種類 |
-- MAGIC | --- | --- |
-- MAGIC | tpep_pickup_datetime | TIMESTAMP |
-- MAGIC | tpep_dropoff_datetime | TIMESTAMP |
-- MAGIC | trip_distance | DOUBLE |
-- MAGIC | fare_amount | DOUBLE |
-- MAGIC | pickup_zip | INT |
-- MAGIC | dropoff_zip | INT |
-- MAGIC
-- MAGIC **注：** DROP TABLE ステートメントは、エラーを回避するためにそれが既に存在する場合、テーブルを削除します。

-- COMMAND ----------

DROP TABLE IF EXISTS taxitrips_bronze;

CREATE TABLE IF NOT EXISTS taxitrips_bronze (
  tpep_pickup_datetime TIMESTAMP,
  tpep_dropoff_datetime TIMESTAMP,
  trip_distance DOUBLE,
  fare_amount DOUBLE,
  pickup_zip INT,
  dropoff_zip INT
);

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 7. [COPY INTO](https://docs.databricks.com/en/sql/language-manual/delta-copy-into.html) ステートメントを使用して、**taxi_files** ボリュームから **taxitrips_bronze** テーブルにファイルを移入します。 次のオプションを含めます:
-- MAGIC     - FROM `path-to-tax_files`
-- MAGIC     - FILEFORMAT = '\<file-format\>'
-- MAGIC     - FORMAT_OPTIONS
-- MAGIC       - 'header' = 'true'
-- MAGIC       - 'inferSchema' = 'true'
-- MAGIC
-- MAGIC     21,932 行が挿入されたことを確認します。

-- COMMAND ----------

-- MAGIC %python
-- MAGIC spark.sql(f'''COPY INTO taxitrips_bronze
-- MAGIC   FROM '/Volumes/{DA.catalog_name}/{DA.schema_name}/taxi_files'
-- MAGIC   FILEFORMAT = CSV
-- MAGIC   FORMAT_OPTIONS ('header' = 'true', 'inferSchema' = 'true')
-- MAGIC   ''').display()

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 8. テーブル **taxitrips_bronze** 行数をカウントします。 テーブルに 21,932 行あることを確認します。

-- COMMAND ----------

SELECT count(*) as totalrows
FROM taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 9. テーブル **taxitrips_bronze** 履歴を表示します。 バージョン 0 とバージョン 1 が使用可能であることを確認します。

-- COMMAND ----------

DESCRIBE HISTORY taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 10. 次のスクリプトを実行して、 **trip_distance** が *1* 未満のすべての行を削除します。 *5,387* 行が削除されたことを確認します。

-- COMMAND ----------

DELETE FROM taxitrips_bronze
  WHERE trip_distance < 1;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 11. テーブル **taxitrips_bronze** 履歴を表示します。  **operation** 列を表示します。  *DELETE* 操作が発生したバージョンを表示します。

-- COMMAND ----------

DESCRIBE HISTORY taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 12. クエリを実行して、**taxitrips_bronze** テーブルの現在のバージョンの行の合計数をカウントします。 現在のテーブルに *16,545* 行が含まれていることを確認します。
-- MAGIC
-- MAGIC **ヒント：** デフォルトでは、最新バージョンが使用されます。

-- COMMAND ----------

SELECT count(*) AS totalrows
FROM taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 13. テーブルの元のバージョンをクエリして、最初に作成されたときの行数をカウントします。 元のテーブルに  *21,932* 行が含まれていることを確認します。
-- MAGIC
-- MAGIC **ヒント：** FROM \<table> VERSION AS OF \<n>

-- COMMAND ----------

SELECT count(*) AS totalrows
FROM taxitrips_bronze VERSION AS OF 1;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **挑戦**
-- MAGIC
-- MAGIC
-- MAGIC 14. おっと！ 間違いを犯し、以前の行を削除するつもりはありませんでした。 [RESTORE](https://docs.databricks.com/en/sql/language-manual/delta-restore.html) ステートメントを使用して、Delta テーブルを *DELETE* 操作前の元の状態に復元します。

-- COMMAND ----------

RESTORE TABLE taxitrips_bronze TO VERSION AS OF 1;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 15.  **taxitrips_bronze** テーブルの履歴を表示します。 最新バージョンに **operation** *RESTORE* が含まれていることを確認します。

-- COMMAND ----------

DESCRIBE HISTORY taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 16. 現在の **taxitrips_bronze** テーブルの行の合計数をカウントします。 最新バージョンのテーブルに *21,932* 行 が含まれていることを確認します。

-- COMMAND ----------

SELECT count(*) as totalrows
FROM taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 17. **taxitrips_bronze** テーブルをドロップします。

-- COMMAND ----------

DROP TABLE IF EXISTS taxitrips_bronze;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### 概要
-- MAGIC このラボを完了すると、次の作業に慣れているはずです:
-- MAGIC * 標準の Delta Lake テーブル作成およびデータ操作コマンドの完了
-- MAGIC * テーブル履歴を含むテーブルメタデータの確認
-- MAGIC * スナップショットのクエリーとロールバックのために Delta Lake バージョン管理を活用