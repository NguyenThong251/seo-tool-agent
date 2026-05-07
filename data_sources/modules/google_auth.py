"""
Google authentication helpers for GA4 and GSC integrations.

Supports two auth modes:
- service_account (default)
- oauth (desktop app flow with cached token)
"""

import os
from typing import List

from google.auth.transport.requests import Request
from google.oauth2 import service_account
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow


def resolve_google_credentials(
    scopes: List[str],
    service_account_path: str = "",
    auth_mode: str = "",
    oauth_client_secrets_path: str = "",
    oauth_token_path: str = "",
):
    """
    Resolve Google credentials for API clients.

    Auth mode priority:
    1) Explicit auth_mode argument
    2) GOOGLE_AUTH_MODE env var
    3) Fallback to service_account
    """
    mode = (auth_mode or os.getenv("GOOGLE_AUTH_MODE", "service_account")).strip().lower()

    if mode == "oauth":
        client_secrets = oauth_client_secrets_path or os.getenv(
            "GOOGLE_OAUTH_CLIENT_SECRETS", "./credentials/oauth-client.json"
        )
        token_path = oauth_token_path or os.getenv(
            "GOOGLE_OAUTH_TOKEN_PATH", "./credentials/oauth-token.json"
        )

        if not client_secrets or not os.path.exists(client_secrets):
            raise ValueError(
                f"OAuth client secrets file not found: {client_secrets}. "
                "Set GOOGLE_OAUTH_CLIENT_SECRETS to your OAuth client JSON path."
            )

        creds = None
        if token_path and os.path.exists(token_path):
            creds = Credentials.from_authorized_user_file(token_path, scopes=scopes)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(client_secrets, scopes)
                try:
                    # Use a fixed localhost redirect to simplify OAuth client setup
                    # in Google Cloud Console for web-client credentials.
                    creds = flow.run_local_server(host="localhost", port=8080)
                except Exception as e:
                    msg = str(e)
                    if "redirect_uri_mismatch" in msg:
                        raise ValueError(
                            "Google OAuth redirect URI mismatch. "
                            "Add these Authorized redirect URIs in Google Cloud OAuth client: "
                            "http://localhost:8080/ and http://127.0.0.1:8080/ ."
                        ) from e
                    raise

            if token_path:
                token_dir = os.path.dirname(token_path)
                if token_dir and not os.path.exists(token_dir):
                    os.makedirs(token_dir, exist_ok=True)
                with open(token_path, "w", encoding="utf-8") as token_file:
                    token_file.write(creds.to_json())

        return creds

    if mode == "service_account":
        if not service_account_path or not os.path.exists(service_account_path):
            raise ValueError(f"Credentials file not found: {service_account_path}")

        return service_account.Credentials.from_service_account_file(
            service_account_path,
            scopes=scopes,
        )

    raise ValueError(
        f"Unsupported GOOGLE_AUTH_MODE='{mode}'. Use 'service_account' or 'oauth'."
    )

