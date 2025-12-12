# Databricks notebook source
# MAGIC %md
# MAGIC # Delta テーブルの作成と操作 
# MAGIC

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
# MAGIC **注：** クラスターが終了した場合、クラスターを選択するために再起動が必要になることがあります。 手順は次のとおりです:
# MAGIC
# MAGIC 1. 左側のナビゲーションペインで **compute** を右クリックし *Open in new tab* を選択します。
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
# MAGIC **注記：** オブジェクト `DA` は Databricks Academy コースでのみ使用され、これらのコース以外では使用できません。 それは、コースの実行に必要な情報を動的に参照します。

# COMMAND ----------

# MAGIC %run ../Includes/Classroom-Setup-01

# COMMAND ----------

# MAGIC %md
# MAGIC ## A. カタログを探索する
# MAGIC
# MAGIC **The Unity Catalog object model**
# MAGIC
# MAGIC Unity Catalog では、すべてのメタデータがmetastoreに登録されます。 Unity Catalog metastore内のデータベース オブジェクトの階層は 3 つのレベルに分割され、テーブル、ビュー、ボリューム、モデル、および関数を参照するときに 3 つのレベルの名前空間 (catalog.schema.table など) として表されます。
# MAGIC
# MAGIC ![unity_catalog_object_model](../Includes/images/unity_catalog_object_model.png)
# MAGIC
# MAGIC
# MAGIC 詳細については、[Unity Catalogとは何ですか?](https://docs.databricks.com/en/data-governance/unity-catalog/index.html)

# COMMAND ----------

# MAGIC %md
# MAGIC ####1. カタログとスキーマの表示
# MAGIC コースカタログ **dbacademy** およびスキーマを手動で表示するには、次の手順を実行します:
# MAGIC
# MAGIC - 左側のナビゲーションバーにあるカタログアイコン ![catalog_icon](../Includes/images/catalog_icon.png) を選択します。 
# MAGIC
# MAGIC - カタログ名 (**dbacademy**) が表示されます。
# MAGIC
# MAGIC - **dbacademy** catalog を展開します。 カタログ内には、さまざまなスキーマ (データベース) が表示されます。
# MAGIC
# MAGIC - 特定のスキーマを見つけます ( **labuser** で始まる)。 スキーマは、クラスルーム設定ノートの最初のセルにあります。
# MAGIC
# MAGIC - スキーマを展開します。 スキーマには  **myfiles** という名前のボリュームのみが含まれていることに注意してください。
# MAGIC
# MAGIC - ボリュームを拡張します。 ボリュームには、 **employees.csv** という名前の 1 つの CSV ファイルが含まれている必要があります。

# COMMAND ----------

# MAGIC %md
# MAGIC ####2. カタログとスキーマのデフォルト化
# MAGIC セルを実行して、現在のカタログを **dbacademy** に設定し、現在のスキーマを特定のスキーマに設定します。 この構成により、クエリで 2 レベルの命名規則 (catalog.schema) を使用する必要がなくなります。 SELECT ステートメントは、現在のカタログとスキーマの名前を表示します。 
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT DA.schema_name -- 一意のスキーマを指す事前作成済みの SQL 変数

# COMMAND ----------

# MAGIC %md
# MAGIC デフォルトのカタログとスキーマを `USE CATALOG` および `USE SCHEMA` ステートメントを使用して変更しましょう。 これにより、お客様の **labuser** schema (つまり、 catalog.schema.object) のオブジェクトに 3 つのレベルの名前を指定する必要がなくなります。
# MAGIC
# MAGIC   - `USE CATALOG` – 現在のカタログを設定します。
# MAGIC
# MAGIC   - `USE SCHEMA` – 現在のスキーマを設定します。
# MAGIC
# MAGIC     **注:** 動的スキーマ名は SQL 変数 `DA.schema_name` に文字列として格納されているため、`IDENTIFIER` 句を使用して変数内の定数文字列をスキーマ名として解釈する必要があります。`IDENTIFIER` 句は、定数文字列を次のいずれかとして解釈できます。
# MAGIC     - リレーション (テーブルまたはビュー) の名前
# MAGIC     - 関数名
# MAGIC     - 列名
# MAGIC     - フィールド名
# MAGIC     - スキーマ名
# MAGIC     - カタログ名
# MAGIC
# MAGIC     [IDENTIFIER句のドキュメント](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-names-identifier-clause?language=SQL)
# MAGIC
# MAGIC 次のセルを実行して、既定のカタログとスキーマを設定および表示します。 デフォルトのカタログが **dbacademy** で、スキーマが **labuser** (クラスルーム設定スクリプトで作成された `DA.schema_name` 変数を使用)であることを確認します。
# MAGIC
# MAGIC **注：** または、 `IDENTIFIER` 句を使用せずにスキーマ名を追加することもできます。
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG dbacademy;
# MAGIC USE SCHEMA IDENTIFIER(DA.schema_name);
# MAGIC
# MAGIC SELECT current_catalog(), current_schema()

# COMMAND ----------

# MAGIC %md
# MAGIC ####3. スキーマの記述 
# MAGIC [DESCRIBE SCHEMA EXTENDED](https://docs.databricks.com/en/sql/language-manual/sql-ref-syntax-aux-describe-schema.html) ステートメントを使用して、スキーマのメタデータとプロパティを表示します。

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE SCHEMA EXTENDED IDENTIFIER(DA.schema_name)

# COMMAND ----------

# MAGIC %md
# MAGIC ####4. テーブルを表示する
# MAGIC [SHOW TABLES](https://docs.databricks.com/en/sql/language-manual/sql-ref-syntax-aux-show-tables.html) ステートメントを使用して、スキーマで使用可能なテーブルを表示します。 現在、スキーマで使用可能なテーブルがないことがわかります。

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %md
# MAGIC ####5. ボリュームを表示
# MAGIC [SHOW VOLUMES](https://docs.databricks.com/en/sql/language-manual/sql-ref-syntax-aux-show-volumes.html) ステートメントを使用して、スキーマで使用可能なすべてのボリュームを一覧表示します。注目してください。使用可能なボリュームが1つ **myfiles** であることに。
# MAGIC
# MAGIC
# MAGIC **メモ**: ボリュームは、クラウドオブジェクトストレージの場所にあるストレージの論理ボリュームを表す Unity Catalog オブジェクトです。 ボリュームは、ファイルへのアクセス、保存、管理、および整理のための機能を提供します。 テーブルは表形式のデータセットに対するガバナンスを提供しますが、ボリュームは表形式以外のデータセットに対するガバナンスを追加します。 
# MAGIC
# MAGIC ボリュームを使用して、構造化データ、半構造化データ、非構造化データなど、任意の形式のファイルを格納およびアクセスできます。
# MAGIC
# MAGIC [Unity Catalogボリュームとは何ですか?](https://docs.databricks.com/en/volumes/index.html)

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW VOLUMES;

# COMMAND ----------

# MAGIC %md
# MAGIC ####6. ボリューム内のファイル/データの一覧表示
# MAGIC LIST ステートメントを使用して、 **myfiles** ボリューム内のすべてのファイルをリストします。 ボリュームには  **employees.csv** ファイルしかありません。 それには、現在の従業員に関する情報が含まれています。 
# MAGIC
# MAGIC ボリューム内のデータを操作する場合は、Unity Catalog で指定されるパスを使用しますが、これは常に次の形式です。 `/Volumes/catalog_name/schema_name/volume_name/`.
# MAGIC
# MAGIC Unity Catalog ボリュームで管理されているディレクトリとデータファイルの探索の詳細については、[ストレージの探索とデータファイルの検索](https://docs.databricks.com/en/discover/files.html)  ドキュメントを参照してください。
# MAGIC

# COMMAND ----------

spark.sql(f"LIST '/Volumes/dbacademy/{DA.schema_name}/myfiles'").display()

# COMMAND ----------

# MAGIC %md
# MAGIC ## B. CSV ファイルから Delta テーブルを作成する
# MAGIC
# MAGIC 既定では、Databricks に保存されたすべてのテーブルは Delta テーブルです。 Apache Spark DataFrames と SQL のどちらを使用していても、デフォルト設定でlakehouseにデータを保存するだけで、Delta Lake のすべてのメリットを享受できます。

# COMMAND ----------

# MAGIC %md
# MAGIC 1. **employees.csv** SQLを使用してファイルを直接クエリし、ファイルを表示します。 クエリは、ヘッダーをデータの最初の行として CSV ファイルのビューを返すことに注意してください。
# MAGIC
# MAGIC **注**: この構文は Spark SQL に固有であり、最初に明示的にテーブルに読み込まなくても、ファイルを直接読み取ることができます。 ファイル形式を指定し、ファイルパスを **backticks** で囲みます。 この方法は、さまざまなファイルタイプで機能します。
# MAGIC
# MAGIC *SELECT * FROM \<file_format>.\`/path/to/file`;*

# COMMAND ----------

spark.sql(f'''
SELECT *
FROM csv.`/Volumes/dbacademy/{DA.schema_name}/myfiles/` 
''').display()

# COMMAND ----------

# MAGIC %md
# MAGIC 2. *text* ファイル形式を使用して、ファイルを列内の文字列として表示できます。 これにより、ファイルの内容を表示できます。 最初の行には列名が含まれ、フィールドはコンマで区切られています。

# COMMAND ----------

spark.sql(f'''
SELECT * 
FROM text.`/Volumes/dbacademy/{DA.schema_name}/myfiles/`
''').display()

# COMMAND ----------

# MAGIC %md
# MAGIC 3. SQL を使用すると、[read_files](https://docs.databricks.com/en/sql/language-manual/functions/read_files.html) テーブル値関数を使用して CSV ファイルを表形式に読み取り、特定のオプションを適用してファイルの読み取り方法を変更できます。 
# MAGIC
# MAGIC     クエリーを実行し、結果に有効な列名を持つ 4人の従業員が表示されていることを確認します。
# MAGIC
# MAGIC **メモ**: 復旧されたデータ列は、スキーマと一致しないデータを復旧するためにデフォルトで提供されます。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM read_files(
# MAGIC   '/Volumes/dbacademy/' || DA.schema_name || '/myfiles/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferSchema => true
# MAGIC   )

# COMMAND ----------

# MAGIC %md
# MAGIC 4. 上記のクエリを使用して、CREATE TABLE AS (CTAS) ステートメントを実行し、Lakehouse 内の **current_employees** という名前の Delta テーブルを **employees.csv** ファイルから作成します。このテーブルは、あなたのスキーマ内に作成されます。
# MAGIC
# MAGIC **注：** CREATE TABLE ステートメントは、既定で Delta テーブルを作成します。

# COMMAND ----------

# MAGIC %sql
# MAGIC -- デモンストレーションの目的でそれが既に存在する場合は、テーブルを削除します。
# MAGIC DROP TABLE IF EXISTS current_employees;
# MAGIC
# MAGIC -- CSV ファイルを使用して Delta テーブルを作成する
# MAGIC
# MAGIC CREATE TABLE current_employees AS
# MAGIC SELECT 
# MAGIC   ID, 
# MAGIC   FirstName, 
# MAGIC   Country, 
# MAGIC   Role 
# MAGIC FROM read_files(
# MAGIC   '/Volumes/dbacademy/' || DA.schema_name || '/myfiles/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferSchema => true
# MAGIC   );
# MAGIC
# MAGIC
# MAGIC -- テーブルを表示
# MAGIC SELECT *
# MAGIC FROM current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC 5. スキーマ内のテーブルを手動で表示するには、次の手順を実行します:
# MAGIC
# MAGIC    a. 左側のナビゲーション バーにある カタログ アイコン ![catalog_icon](../Includes/images/catalog_icon.png) を選択します。 
# MAGIC
# MAGIC    b. カタログ名 **dbacademy** を検索します。
# MAGIC
# MAGIC    c. ![refresh_icon](../Includes/images/refresh_icon.png) 更新アイコンを選択してカタログを更新します。
# MAGIC
# MAGIC    d. **dbacademy** カタログ を展開します。 カタログ内には、さまざまなスキーマ (データベース) が表示されます。
# MAGIC
# MAGIC    e. スキーマを見つけます。 スキーマは、クラスルーム設定ノートの最初のセルにあります。 
# MAGIC
# MAGIC    f. スキーマを展開します。 スキーマには **Volumes** および **Tables** が含まれていることに注意してください。
# MAGIC
# MAGIC    g. **Tables** を展開します。 **current_employees** Delta テーブルが使用可能であることを確認します。

# COMMAND ----------

# MAGIC %md
# MAGIC (オプション)Python を使用して CSV ファイルから Delta テーブルを作成するには、次のコードを使用できます:

# COMMAND ----------


#
# CSV ファイルを読み取り、Spark DataFrame を作成します。
#
sdf = (spark
       .read
       .format("csv")
       .option('header', 'true')
       .option('inferSchema','true')
       .load(f'/Volumes/dbacademy/{DA.schema_name}/myfiles/')
    )


#
# Spark DataFrame から Delta テーブルを作成する。
#

(sdf
 .write
 .mode("overwrite")
 .format("delta")
 .saveAsTable(f"dbacademy.{DA.schema_name}.current_employees_py")
)

# COMMAND ----------

# MAGIC %md
# MAGIC Python を使用して Delta テーブルを読み取ります。

# COMMAND ----------

(spark
 .read
 .table(f"dbacademy.{DA.schema_name}.current_employees_py")
 .display()
)

# COMMAND ----------

# MAGIC %md
# MAGIC 6. スキーマ内のテーブルを Python を使用して表示します。 **current_employees** および **current_employees_py** という名前のテーブルが表示されます。
# MAGIC

# COMMAND ----------

spark.catalog.listTables(f"dbacademy.{DA.schema_name}")

# COMMAND ----------

# MAGIC %md
# MAGIC 7. **current_employees** テーブルをクエリしてデータを表示します。 それに 4 行のデータと現在の従業員のリストが含まれていることを確認します。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC 8. DESCRIBE DETAIL ステートメントを使用して、 **current_employees** テーブルに関する詳細情報を表示します。 結果を表示します。 
# MAGIC
# MAGIC     次の点に注意してください:
# MAGIC     -  **format** 列は、 **current_employees** テーブルが Delta テーブルとして作成されたことを示します。
# MAGIC     -  **location** 列には、AWS のテーブルのクラウドの場所が次の形式で表示されます:
# MAGIC         - *s3://\<bucket-name>/\<metastore id>/tables/\<table id>* 
# MAGIC
# MAGIC **注記：** 
# MAGIC     - DESCRIBE DETAIL ステートメントの結果には、Delta テーブルに関する追加情報が含まれます。 詳細については、[詳細スキーマドキュメント](https://docs.databricks.com/en/delta/table-details.html#detail-schema)を参照してください。
# MAGIC     - Unity Catalog によって管理されるデータに対するパスのしくみの詳細については、[Unity Catalog によって管理されるデータのパスのしくみ」を参照してください](https://docs.databricks.com/en/data-governance/unity-catalog/paths.html) ドキュメント）

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE DETAIL current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC 9. [DESCRIBE EXTENDED](https://docs.databricks.com/en/sql/language-manual/sql-ref-syntax-aux-describe-table.html) ステートメントを使用して、Delta テーブルの指定した列と追加のメタデータに関する詳細情報を表示します。
# MAGIC
# MAGIC     次の点に注意してください:
# MAGIC     - 結果の上部には、テーブルの列メタデータが表示されます。
# MAGIC     - **col_name** 列を下にスクロールして、 *タイプ* 値を見つけます。 **data_type** は *管理* を指定していますことに注意してください。 これは、Databricks がテーブルのライフサイクルとファイル レイアウトを管理することを示します。 マネージド テーブルは、既定のテーブル作成方法です。
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE EXTENDED current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC 10. テーブルに対して [DESCRIBE HISTORY](https://docs.databricks.com/en/sql/language-manual/delta-describe-history.html) ステートメントを実行して Delta **current_employees** テーブル履歴を取得します。
# MAGIC
# MAGIC     次の点に注意してください。
# MAGIC     -  **version** 列は、テーブルがバージョン 0 であることを示します。
# MAGIC     -  **timestamp** 列には、テーブルがいつ作成されたかが表示されます。
# MAGIC     -  **operation** 列には、実行された操作が表示されます。
# MAGIC     -  **operationsMetrics** 列には、ファイル数、出力行数、出力バイト数に関する情報が表示されます。

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC ## C. Delta テーブルのレコードを挿入、更新、および削除する

# COMMAND ----------

# MAGIC %md
# MAGIC 1. 現在のテーブル **current_employees** を表示します。 
# MAGIC
# MAGIC     Delta テーブルで次の点に注意してください:
# MAGIC     - 4列、4行あります
# MAGIC     - **ID** values, *1111*, *2222*, *3333*, *4444* がテーブル内にある
# MAGIC     - **role**  **ID**, *1111* は *マネージャー*

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC 2. **current_employees** Delta テーブルに対して次の操作を実行します。
# MAGIC
# MAGIC    a. *Alex* と *Sanjay* という名前の2人の新入社員を挿入します。 
# MAGIC
# MAGIC    b. 従業員の **role** を **ID** *1111* から *Senior Manager* に変更してください。
# MAGIC
# MAGIC    c. **ID** *3333* の従業員のレコードを削除します。

# COMMAND ----------

# MAGIC %sql
# MAGIC -- 1. テーブルに 2 人の従業員を挿入する
# MAGIC INSERT INTO current_employees 
# MAGIC VALUES
# MAGIC     (5555, 'Alex','USA', 'Instructor'),
# MAGIC     (6666, 'Sanjay','India', 'Instructor');
# MAGIC
# MAGIC -- 2. テーブル内のレコードを更新する
# MAGIC UPDATE current_employees
# MAGIC   SET Role = 'Senior Manager'
# MAGIC   WHERE ID = 1111;
# MAGIC
# MAGIC -- 3. テーブル内のレコードを削除する
# MAGIC DELETE FROM current_employees
# MAGIC   WHERE ID = 3333;

# COMMAND ----------

# MAGIC %md
# MAGIC 3.  **current_employees** テーブル内のデータを表示します。 テーブルが元のバージョンから変更されていることに注意してください。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM current_employees
# MAGIC ORDER BY ID;

# COMMAND ----------

# MAGIC %md
# MAGIC 4. Delta Lake テーブルを変更する各操作では、新しいテーブル バージョンが作成されます。 テーブルの履歴を表示します。
# MAGIC
# MAGIC     次の点に注意してください:
# MAGIC     - テーブルにはバージョン 0 から 4 があります。 
# MAGIC     - **Version 0** は、作成された元のテーブルです。
# MAGIC     - **Version 1**  には、2 人の新しい従業員を挿入した WRITE 操作が含まれています。
# MAGIC     - **Version 2**  には、ジョブ・ロールを変更した UPDATE 操作が含まれています。
# MAGIC     - **Version 3** には、従業員を削除した DELETE 操作が含まれています。
# MAGIC     - **Version 4**には、テーブルに対するOPTIMIZE操作が含まれています。予測最適化は、Databricks上のDelta Lakeにおける機能で、Deltaテーブルを自動的に最適化します（オプション機能）。 詳細については、[Delta Lake 向けの予測最適化](https://docs.databricks.com/en/optimizations/predictive-optimization.html) のドキュメントをご確認ください。
# MAGIC
# MAGIC **注：** `OPTIMIZE` の操作は順序が異なる場合があります。

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY current_employees;

# COMMAND ----------

# MAGIC %md
# MAGIC ## D. タイム トラベルを使用して以前のバージョンの Delta テーブルを読み取る
# MAGIC 履歴情報を使用して、操作を監査したり、テーブルをロールバックしたり、タイムトラベルを使用して特定の時点でテーブルをクエリしたりできます。

# COMMAND ----------

# MAGIC %md
# MAGIC 1.  **current_employees** テーブルの現在のバージョンを表示します。 既定では、最新バージョンのテーブルが使用されます。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM current_employees
# MAGIC ORDER BY ID;

# COMMAND ----------

# MAGIC %md
# MAGIC 2. タイムトラベルを使用して、DELETE 操作の前にテーブルを表示します。 レコードが削除される前の結果には、6 人の従業員が表示されます。
# MAGIC
# MAGIC **メモ**: タイム トラベルは、Delta Lake トランザクション ログの機能を利用して、テーブルに存在しないデータにアクセスします。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM current_employees VERSION AS OF 2
# MAGIC ORDER BY ID;
# MAGIC
# MAGIC -- 代替構文
# MAGIC -- SELECT *
# MAGIC -- FROM current_employees@v2
# MAGIC -- ORDER BY ID;

# COMMAND ----------

# MAGIC %md
# MAGIC 3. バージョン 0 を使用して元のテーブルを表示します。元の 4 人の従業員が表示されます。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM current_employees VERSION AS OF 0
# MAGIC ORDER BY ID;

# COMMAND ----------

# MAGIC %md
# MAGIC ## E. テーブルを削除する
# MAGIC 1. このデモで作成した Delta テーブルを削除します。

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP TABLE IF EXISTS current_employees;
# MAGIC DROP TABLE IF EXISTS current_employees_py;