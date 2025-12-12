-- Databricks notebook source
-- MAGIC %md
-- MAGIC # タスク 1 - セットアップとブロンズ テーブル
-- MAGIC このノートブックは、ノートブックの指示からジョブのタスク 1 に使用されます。 **DEWD00 - 04-Creating a Simple Databricks Job**

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## クラスルームの設定
-- MAGIC
-- MAGIC 次のセルを実行して、このコースの作業環境を設定します。
-- MAGIC
-- MAGIC **注意：** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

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
-- MAGIC ### BRONZE
-- MAGIC **目的：**  **myfiles** ボリューム 内のすべての CSV ファイルを使用してテーブルを作成します。

-- COMMAND ----------

-- 空のテーブルと列を作成する
CREATE TABLE IF NOT EXISTS current_employees_bronze_job (
  ID INT,
  FirstName STRING,
  Country STRING,
  Role STRING
  );

-- COMMAND ----------

-- MAGIC %python
-- MAGIC
-- MAGIC # ブロンズの生データインジェストテーブルを作成し、行のファイル名を含めます
-- MAGIC spark.sql(f'''
-- MAGIC   COPY INTO current_employees_bronze_job
-- MAGIC   FROM '/Volumes/dbacademy/{DA.schema_name}/myfiles/'
-- MAGIC   FILEFORMAT = CSV
-- MAGIC   FORMAT_OPTIONS (
-- MAGIC     'header' = 'true', 
-- MAGIC     'inferSchema' = 'true'
-- MAGIC )
-- MAGIC ''').display()