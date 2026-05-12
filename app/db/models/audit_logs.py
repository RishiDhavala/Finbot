from sqlalchemy import (

    Column,
    String,
    JSON,
    DateTime,
    Text
)

from sqlalchemy.dialects.postgresql import UUID

from sqlalchemy.ext.declarative import (
    declarative_base
)

import uuid

from datetime import datetime


Base = declarative_base()


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    conversation_id = Column(String)

    node_name = Column(String)

    user_query = Column(Text)

    input_state = Column(JSON)

    output_state = Column(JSON)

    status = Column(String)

    error = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )