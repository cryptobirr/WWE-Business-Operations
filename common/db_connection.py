"""Database connection utilities with Vault integration."""

import os
from typing import Any, Dict, Optional

import psycopg2
from dotenv import load_dotenv

from .vault_client import VaultClient


class DatabaseConnection:
    """PostgreSQL database connection with Vault secret management."""

    def __init__(self, db_name: str = "wwe"):
        """
        Initialize database connection.
        
        Args:
            db_name: Database identifier for Vault secret path
        """
        load_dotenv()
        
        # Try Vault first, fall back to environment variables
        try:
            vault = VaultClient()
            secrets = vault.read_secret(f"secret/postgres/{db_name}")
            self.config = {
                "host": secrets["host"],
                "port": int(secrets["port"]),
                "database": secrets["database"],
                "user": secrets["username"],
                "password": secrets["password"],
            }
        except Exception:
            # Fallback to environment variables
            self.config = {
                "host": os.getenv("DB_HOST", "localhost"),
                "port": int(os.getenv("DB_PORT", "5432")),
                "database": os.getenv("DB_NAME", db_name),
                "user": os.getenv("DB_USER", "postgres"),
                "password": os.getenv("DB_PASSWORD", ""),
            }
        
        self.connection = None

    def connect(self):
        """Establish database connection."""
        if self.connection is None or self.connection.closed:
            self.connection = psycopg2.connect(**self.config)
        return self.connection

    def disconnect(self):
        """Close database connection."""
        if self.connection and not self.connection.closed:
            self.connection.close()

    def execute_query(self, query: str, params: Optional[tuple] = None) -> list:
        """
        Execute a SELECT query and return results.
        
        Args:
            query: SQL SELECT query
            params: Query parameters (optional)
            
        Returns:
            List of result rows
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        try:
            cursor.execute(query, params)
            results = cursor.fetchall()
            return results
        finally:
            cursor.close()

    def execute_update(self, query: str, params: Optional[tuple] = None) -> int:
        """
        Execute an INSERT/UPDATE/DELETE query.
        
        Args:
            query: SQL query
            params: Query parameters (optional)
            
        Returns:
            Number of affected rows
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        try:
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
