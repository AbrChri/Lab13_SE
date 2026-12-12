from pathlib import Path
import mysql.connector

class DBConnect:
    @staticmethod
    def get_connection():
        # Configurare le credenziali nel file connector.cnf
        config = Path(__file__).with_name("connector.cnf")
        if not config.exists():
            raise FileNotFoundError(f"Configurare {config}")
        return mysql.connector.connect(option_files=str(config))
