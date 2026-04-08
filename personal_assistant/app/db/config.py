import psycopg2
import os



# ./alloydb-proxy \
# "projects/ebasq-266415/locations/us-central1/clusters/my-alloydb-cluster/instances/my-primary-inst" \
# --port=5432
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "104.154.150.149"),
        port="5432",
        dbname="postgres",
        user="postgres",
        password="admin"
    )
i=get_connection()
print(i)