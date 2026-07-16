# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "3081d5cd-08a7-4e03-b152-e464e7e0e7a2",
# META       "default_lakehouse_name": "lakehouse700",
# META       "default_lakehouse_workspace_id": "c82cd519-c5e9-446a-acc5-b79496e78f30",
# META       "known_lakehouses": [
# META         {
# META           "id": "3081d5cd-08a7-4e03-b152-e464e7e0e7a2"
# META         }
# META       ]
# META     },
# META     "environment": {}
# META   }
# META }

# CELL ********************

df = spark.read.format("csv").option("header","true").load("Files/file/sales.csv")
# df now is a Spark DataFrame containing CSV data from "Files/file/sales.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
