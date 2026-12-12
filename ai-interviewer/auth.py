"""Local account storage and password authentication."""

import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st


DB_PATH = Path(__file__).resolve().parent / "accounts.db"
EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
PBKDF2_ITERATIONS = 200_000


# Open the account database and create the table when needed.
def connect_database():
    connection = sqlite3.connect(DB_PATH, timeout=10)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash BLOB NOT NULL,
            password_salt BLOB NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    return connection


# Normalize and validate account details before storage.
def validate_account(name, email, password):
    name = " ".join(str(name or "").split())
    email = str(email or "").strip().lower()
    password = str(password or "")

    if len(name) < 2 or len(name) > 80:
        raise ValueError("Please enter your full name.")
    if not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Please enter a valid email address.")
    if len(password) < 8:
        raise ValueError("Your password must contain at least 8 characters.")

    return name, email, password


# Hash a password with a fresh random salt.
def hash_password(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return password_hash, salt


# Create an account and return the public account details.
def create_account(name, email, password):
    name, email, password = validate_account(name, email, password)
    password_hash, password_salt = hash_password(password)

    try:
        with closing(connect_database()) as connection:
            cursor = connection.execute(
                """
                INSERT INTO accounts (name, email, password_hash, password_salt)
                VALUES (?, ?, ?, ?)
                """,
                (name, email, password_hash, password_salt),
            )
            account_id = cursor.lastrowid
            connection.commit()
    except sqlite3.IntegrityError as error:
        raise ValueError("An account with this email already exists.") from error

    return {"id": account_id, "name": name, "email": email}


# Verify a password against the stored hash.
def verify_password(password, password_hash, password_salt):
    candidate = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        password_salt,
        PBKDF2_ITERATIONS,
    )
    return hmac.compare_digest(candidate, password_hash)


# Authenticate an email and password, returning public account details.
def authenticate(email, password):
    email = str(email or "").strip().lower()
    password = str(password or "")
    with closing(connect_database()) as connection:
        row = connection.execute(
            """
            SELECT id, name, email, password_hash, password_salt
            FROM accounts
            WHERE email = ?
            """,
            (email,),
        ).fetchone()

    if row is None:
        return None
    if not verify_password(password, row[3], row[4]):
        return None

    return {"id": row[0], "name": row[1], "email": row[2]}


# Return whether this browser session has authenticated.
def is_authenticated():
    account = st.session_state.get("auth_user")
    return isinstance(account, dict) and bool(account.get("email"))
