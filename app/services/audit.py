from app.db.session.pg_session import (
    SessionLocal
)

from app.db.models.audit_logs import AuditLog


def create_audit_log(

    conversation_id: str,

    node_name: str,

    user_query: str,

    input_state: dict,

    output_state: dict,

    status: str = "success",

    error: str = None
):

    db = SessionLocal()

    try:

        log = AuditLog(

            conversation_id=conversation_id,

            node_name=node_name,

            user_query=user_query,

            input_state=input_state,

            output_state=output_state,

            status=status,

            error=error
        )

        db.add(log)

        db.commit()

    finally:

        db.close()