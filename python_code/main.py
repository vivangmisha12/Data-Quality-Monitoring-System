# main.py
# Purpose: Orchestrates the entire Data Quality Pipeline with Logging and Automation

from database_handler import run_stored_procedure, fetch_data_as_dataframe
import os
import logging


# --- Setup Logging (Phase 8) ---
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log_file_path = os.path.join(base_dir, 'pipeline.log')

logging.basicConfig(
    filename=log_file_path,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def export_to_excel(df, file_name):
    """
    Exports a Pandas DataFrame to an Excel file with a specific folder path.
    """
    excel_path = os.path.join(base_dir, 'excel', file_name)
    
    try:
        # Saving DataFrame to Excel without the index column
        df.to_excel(excel_path, index=False, engine='openpyxl')
        logging.info(f"Success: Report saved to -> {excel_path}")
    except Exception as e:
        logging.error(f"Failed to save Excel file: {e}")


def run_pipeline():
    logging.info("--- Starting Data Quality Pipeline ---")
    
    # Step 1: Trigger the PL/SQL Stored Procedure inside Oracle
    logging.info("[Step 1] Running Database Validations...")
    run_stored_procedure("run_dq_checks")
    
    # Step 2: Read the 'error_log' table back into Python (Pandas)
    logging.info("[Step 2] Fetching Error Log from Database...")
    query = "SELECT * FROM error_log ORDER BY log_date DESC"
    error_df = fetch_data_as_dataframe(query)
    
    # Step 3: Excel Automation (Generate Report)
    if error_df is not None and not error_df.empty:
        logging.warning(f"Attention: Found {len(error_df)} bad records!")
        logging.info("[Step 3] Generating Excel Report...")
        export_to_excel(error_df, 'Data_Quality_Report.xlsx')
    else:
        logging.info("Great News! No bad data found. Data is 100% clean.")
        
    logging.info("--- Pipeline Finished ---\n")


if __name__ == "__main__":
    # 1. Agar direct 1 baar chalana hai (Testing)
    print("Pipeline is starting. Check pipeline.log for details...")
    run_pipeline()
    print("Pipeline finished.")

    # 2. Phase 9: Daily Automation (Scheduler)
    # Niche likha code is script ko roz raat 12 baje automatic run karega.
    # Abhi isko comment mein rakha hai. Agar use karna ho toh '#' hata dena.
    
    """
    schedule.every().day.at("00:00").do(run_pipeline)
    
    print("Scheduler activated. Script will run daily at midnight.")
    while True:
        schedule.run_pending()
        time.sleep(60) # Wait 1 minute and check again
    """
