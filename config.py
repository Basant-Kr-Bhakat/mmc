from pymongo import MongoClient

client = MongoClient("mongodb+srv://basantkrbhakat6_db_user:5B5WvRKx8GqgOKpy@mmc-cluster.03bmlly.mongodb.net/?retryWrites=true&w=majority&appName=mmc-Cluster")
db = client["mmc_attendance"]

rooms = db["rooms"]
users = db["users"]
attendance_655 = db["attendance_655"]
print("Config loaded successfully")
