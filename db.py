import oracledb  

# 🔐 CHANGE THESE TO YOUR REAL INFO FROM SQL DEVELOPER
DB_USER = "COMP214_F25_ers_58"          # e.g. JL_12345
DB_PASSWORD = "password" # your Oracle password
DB_HOST = "199.212.26.208"   # e.g. oracle.centennialcollege.ca
DB_PORT = 1521               # usually 1521
DB_SERVICE = "SQLD"  # e.g. SQLD

def get_connection():
    """
    Creates and returns a connection to the Oracle DB
    using the thin mode of oracledb (no client install needed).
    """
    dsn = f"{DB_HOST}:{DB_PORT}/{DB_SERVICE}"
    return oracledb.connect(
        user=DB_USER,
        password=DB_PASSWORD,
        dsn=dsn
    )
