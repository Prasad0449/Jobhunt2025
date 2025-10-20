# Databricks notebook source
# MAGIC %run /Workspace/Users/archana.azurede@gmail.com/utility

# COMMAND ----------

jdbcHostname = hostname
jdbcPort = 1433
jdbcDatabase = dbname

username = uname
password = pwd

# JDBC URL
jdbcUrl = f"jdbc:sqlserver://{jdbcHostname}:{jdbcPort};database={jdbcDatabase};user={username};password={password};encrypt=true;trustServerCertificate=false;hostNameInCertificate=*.database.windows.net;loginTimeout=30;"


# COMMAND ----------

df = spark.read.format("jdbc") \
    .option("url", jdbcUrl) \
    .option("dbtable", "Employees") \
    .option("driver", "com.microsoft.sqlserver.jdbc.SQLServerDriver") \
    .load()

df.display()

# COMMAND ----------

def sql_to_df(query):
    # Define credentials directly or load them securely
    jdbcHostname = hostname        # e.g., "myserver.database.windows.net"
    jdbcDatabase = dbname              # e.g., "MarcelDB"
    jdbcPort = 1433
    jdbcUsername = uname               # e.g., "sqladmin"
    jdbcPassword = pwd               # e.g., "YourStrongPassword!"

    # Construct the JDBC URL with username/password
    jdbc_url = f"jdbc:sqlserver://{jdbcHostname}:{jdbcPort};database={jdbcDatabase}"

    # Connection properties
    connectionProperties = {
        "user": jdbcUsername,
        "password": jdbcPassword,
        "driver": "com.microsoft.sqlserver.jdbc.SQLServerDriver"
    }

    # Read the data using SQL query
    df = (spark.read
          .jdbc(url=jdbc_url, table=query, properties=connectionProperties))
    
    return df

# ✅ Calling the function with subquery (you need to alias it)
df22 = sql_to_df("(SELECT FirstName, LastName FROM Employees) AS query")
display(df22)
