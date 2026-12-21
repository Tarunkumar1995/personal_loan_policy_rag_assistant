
from sqlalchemy import select, delete

from database.connection import SessionLocal
from database.models import ChatMessage


def add_messages(session_id: str, role: str, content: str):

    if not session_id or not session_id.strip():
        raise ValueError("Session ID cannot be empty")

    if role not in {"user", "assistant"}:
        raise ValueError("Role must be user or assistant")

    if not content or not content.strip():
        raise ValueError("Message content cannot be empty")

    with SessionLocal() as db:
        try:
            message = ChatMessage(
                session_id=session_id,
                role=role,
                content=content
            )

            db.add(message)
            db.commit()
            db.refresh(message)

            return message.id

        except Exception:
            db.rollback()
            raise


def get_messages(session_id: str, last_n: int = 6):

    if not session_id or not session_id.strip():
        raise ValueError("Session ID cannot be empty")

    if last_n <= 0:
        raise ValueError("last_n must be greater than zero")

    with SessionLocal() as db:

        rows = db.scalars(
            select(ChatMessage)
            .where(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.id.desc())
            .limit(last_n)
        ).all()

        rows.reverse()

        return [
            {
                "role": row.role,
                "content": row.content
            }
            for row in rows
        ]


def delete_messages(session_id: str):

    with SessionLocal() as db:
        try:
            result = db.execute(
                delete(ChatMessage).where(
                    ChatMessage.session_id == session_id
                )
            )

            db.commit()

            return result.rowcount

        except Exception:
            db.rollback()
            raise
