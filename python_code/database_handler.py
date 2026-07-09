# database_handler.py
import mysql.connector
import pandas as pd
from config import DB_CONFIG

def get_connection():
    """
    Establishes and returns a connection to the MySQL Database.
    """
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"]
        )
        return connection
    except Exception as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def run_stored_procedure(proc_name):
    """
    Executes a given MySQL stored procedure.
    """
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.callproc(proc_name) # calling the MySQL procedure
            conn.commit()
        except Exception as e:
            print(f"Failed to execute procedure: {e}")
        finally:
            cursor.close()
            conn.close()

def fetch_data_as_dataframe(query):
    """
    Runs a SELECT query and returns a Pandas DataFrame.
    """
    conn = get_connection()
    if conn:
        try:
            # warning hide karne ke liye
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter('ignore', UserWarning)
                df = pd.read_sql(query, conn)
            return df
        except Exception as e:
            print(f"Failed to fetch data: {e}")
            return None
        finally:
            conn.close()
    return None
