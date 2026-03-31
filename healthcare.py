from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Healthcare Analysis").getOrCreate()

df = spark.read.csv("hdfs://localhost:9000/healthcare/raw_data/patients.csv", header=True)

print("=== DATA ===")
df.show()

print("=== DISEASE COUNT ===")
df.groupBy("disease").count().show()

spark.stop()
