"""HashiCorp Vault client for secrets management."""

import os
from typing import Any, Dict, Optional

import hvac
from dotenv import load_dotenv


class VaultClient:
    """Vault client for reading secrets across all projects."""

    def __init__(self):
        """Initialize Vault client with environment configuration."""
        load_dotenv()
        
        self.vault_addr = os.getenv("VAULT_ADDR", "http://127.0.0.1:8200")
        self.vault_token = os.getenv("VAULT_TOKEN")
        
        if not self.vault_token:
            raise ValueError("VAULT_TOKEN not found in environment")
        
        self.client = hvac.Client(url=self.vault_addr, token=self.vault_token)
        
        if not self.client.is_authenticated():
            raise ConnectionError("Failed to authenticate with Vault")

    def read_secret(self, path: str, key: Optional[str] = None) -> Any:
        """
        Read a secret from Vault.
        
        Args:
            path: Secret path (e.g., 'secret/postgres/wwe')
            key: Specific key to retrieve (optional, returns all if None)
            
        Returns:
            Secret value or dict of all secrets at path
        """
        try:
            response = self.client.secrets.kv.v2.read_secret_version(path=path)
            data = response["data"]["data"]
            
            if key:
                return data.get(key)
            return data
            
        except Exception as e:
            raise RuntimeError(f"Failed to read secret from {path}: {e}")

    def write_secret(self, path: str, secrets: Dict[str, Any]) -> None:
        """
        Write a secret to Vault.
        
        Args:
            path: Secret path (e.g., 'secret/postgres/wwe')
            secrets: Dictionary of key-value pairs to store
        """
        try:
            self.client.secrets.kv.v2.create_or_update_secret(
                path=path,
                secret=secrets
            )
        except Exception as e:
            raise RuntimeError(f"Failed to write secret to {path}: {e}")

    def list_secrets(self, path: str) -> list:
        """
        List secrets at a given path.
        
        Args:
            path: Path to list secrets from
            
        Returns:
            List of secret names
        """
        try:
            response = self.client.secrets.kv.v2.list_secrets(path=path)
            return response["data"]["keys"]
        except Exception as e:
            raise RuntimeError(f"Failed to list secrets at {path}: {e}")
