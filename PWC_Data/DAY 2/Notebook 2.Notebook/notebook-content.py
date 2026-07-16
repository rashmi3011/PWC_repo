# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "5d5f9934-b6dd-46df-b228-51da360782da",
# META       "default_lakehouse_name": "LAKEHOUSE_DAY2",
# META       "default_lakehouse_workspace_id": "c82cd519-c5e9-446a-acc5-b79496e78f30",
# META       "known_lakehouses": [
# META         {
# META           "id": "5d5f9934-b6dd-46df-b228-51da360782da"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

df = spark.read.format("csv").option("header","true").load("Files/products.csv")
# df now is a Spark DataFrame containing CSV data from "Files/products.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.write.format("delta").saveAsTable("dbo.products_table")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# ATTENTION: AI-generated code can include errors or operations you didn't intend. Review the code in this cell carefully before running it.

df = spark.read.format("csv").option("header", "true").load("Files/products.csv")

# Option 1: register as temporary view then create table from it
df.createOrReplaceTempView("products_tmp")

spark.sql("""
CREATE TABLE IF NOT EXISTS dbo.products_external
USING DELTA
AS
SELECT * FROM products_tmp
""")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC UPDATE dbo.products_table
# MAGIC SET ListPrice = ListPrice * 0.9
# MAGIC WHERE Category = 'Mountain Bikes';

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DESCRIBE HISTORY dbo.products_table;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT
# MAGIC     o.ProductName,
# MAGIC     o.ListPrice AS OriginalPrice,
# MAGIC     u.ListPrice AS UpdatedPrice
# MAGIC FROM dbo.products_table VERSION AS OF 0 o
# MAGIC JOIN dbo.products_table u ON o.ProductID = u.ProductID
# MAGIC WHERE o.Category = 'Mountain Bikes'
# MAGIC ORDER BY o.ProductName;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# ATTENTION: AI-generated code can include errors or operations you didn't intend. Review the code in this cell carefully before running it.

# 1) Read products.csv from Lakehouse Files
csv_path = "Files/products.csv"   # default lakehouse Files area
df = (
    spark.read
         .format("csv")
         .option("header", "true")
         .option("inferSchema", "true")
         .load(csv_path)
)

# 2) Write as Delta into Files (external location, not Tables/)
delta_path = "Files/delta/products_external"   # you can choose any folder under Files
df.write.format("delta").mode("overwrite").save(delta_path)

# 3) Register an external Delta table using that Files path
spark.sql(f"""
CREATE TABLE IF NOT EXISTS dbo.products_external
USING DELTA
LOCATION '{delta_path}'
""")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
