
import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext
from db_config import get_db_connection
from core.security import create_access_token

router = APIRouter(
    prefix="/api/v1",
    tags=["Authentication"]
)

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(request: LoginRequest):

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT username, password_hash, role, is_active
            FROM users
            WHERE username = %s
        """, (request.username.strip(),))

        user = cursor.fetchone()

        if user is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password"
            )

        username, password_hash, role, is_active = user

        if not is_active:
            raise HTTPException(
                status_code=403,
                detail="Account is inactive"
            )

        if not pwd_context.verify(
            request.password,
            password_hash
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password"
            )

        access_token = create_access_token(
            username=username,
            role=role
        )

        return {
            "status": "success",
            "message": "Login successful",
            "access_token": access_token,
            "token_type": "bearer",
            "username": username,
            "role": role
        }

    except HTTPException:
        raise

    except Exception:
        logging.exception(
            "Login failed due to an unexpected error"
        )
        raise HTTPException(
            status_code=500,
            detail="Authentication service error"
        )

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()
