from airflow.sdk import dag, task
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator


@dag()
def user_processing():

    create_table = SQLExecuteQueryOperator(
        task_id = "create_table",
        conn_id="postgres",
        sql = """
            CREATE TABLE IF NOT EXISTS users (
                id INT PRIMARY KEY,
                fname VARCHAR(255),
                lname VARCHAR(255),
                email VARCHAR(255),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """
    )


user_processing()
