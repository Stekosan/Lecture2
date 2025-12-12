-- Databricks notebook source
-- MAGIC %md
-- MAGIC # タスク 2 - シルバー - ゴールド テーブル
-- MAGIC このノートブックは、ノートブックの指示からのジョブのタスク 2 に使用されます。 **DEWD00 - 04-Creating a Simple Databricks Job**

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## クラスルームの設定
-- MAGIC
-- MAGIC 次のセルを実行して、このコースの作業環境を設定します。
-- MAGIC
-- MAGIC **注：** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

-- COMMAND ----------

-- MAGIC %run ../Includes/Classroom-Setup-04

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 環境の構成

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 1. デフォルトのカタログを **getstarted** に設定し、スキーマを特定のスキーマに設定します。 次に、使用可能なテーブルを表示して、スキーマに現在テーブルが存在しないことを確認します。

-- COMMAND ----------

-- MAGIC %python
-- MAGIC # カタログとスキーマを設定する
-- MAGIC spark.sql(f'USE CATALOG {DA.catalog_name}')
-- MAGIC spark.sql(f'USE SCHEMA {DA.schema_name}')

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### 銀
-- MAGIC **目的**: ブロンズ テーブルを変換し、シルバー テーブルを作成します。
-- MAGIC
-- MAGIC 1. **current_employees_silver_job** テーブルから **current_employees_bronze_job** という名前のテーブルを作成します。 
-- MAGIC
-- MAGIC     テーブルは次のようになります:
-- MAGIC     - 列 **ID**, **FirstName**, **Country** を選択します。
-- MAGIC     - **Role** 列を大文字に変換します。
-- MAGIC     - 新しい列を 2 つ追加します: **CurrentTimeStamp** and **CurrentDate**。

-- COMMAND ----------

-- 最終的なシルバーテーブルにデータをマージするために使用する一時ビューを作成する
CREATE OR REPLACE TABLE current_employees_silver_job AS 
SELECT 
  ID,
  FirstName,
  Country,
  upper(Role) as Role,                 -- [ロール] 列を大文字にします
  current_timestamp() as CurrentTimeStamp,    -- 現在の日付と時刻を取得する
  date(CurrentTimeStamp) as CurrentDate       -- 日付を取得する
FROM current_employees_bronze_job;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### GOLD
-- MAGIC **目的：** シルバーテーブルを集計して、最終的なゴールドテーブルを作成します。

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 1. ロール別の従業員の総数を集計する **temp_view_total_roles_job** という名前の一時ビューを作成します。 次に、ビューの結果を表示します。

-- COMMAND ----------

CREATE OR REPLACE TEMP VIEW temp_view_total_roles_job AS 
SELECT
  Role, 
  count(*) as TotalEmployees
FROM current_employees_silver_job
GROUP BY Role;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 2. 指定した列を持つ **total_roles_gold_job** という名前の最終的なゴールドテーブルを作成します。

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS total_roles_gold_job (
  Role STRING,
  TotalEmployees INT
);

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 3. 集計された一時ビュー **temp_view_total_roles_job** のすべての行を **total_roles_gold_job** テーブルに挿入し、テーブル内の既存のデータを上書きします。 これにより、テーブル内のデータが上書きされますが、既存のスキーマとテーブルの定義とプロパティは保持されます。
-- MAGIC
-- MAGIC     次の点を確認します:
-- MAGIC     - **num_affected_rows** is *4*
-- MAGIC     - **num_inserted_rows** is *4*

-- COMMAND ----------

INSERT OVERWRITE TABLE total_roles_gold_job
SELECT * 
FROM temp_view_total_roles_job;