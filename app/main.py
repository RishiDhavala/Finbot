import logging

from fastapi import FastAPI

from sqlalchemy import text

from app.db.session.pg_session import engine

from app.api.routes.chat import (
    router as chat_router
)

from app.db.models.audit_logs import Base

from app.db.session.pg_session import engine


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="Financial AI Platform"
)


@app.on_event("startup")
async def startup():

    logger.info(
        "Starting Financial AI Platform..."
    )

    try:

        with engine.connect() as conn:

            conn.execute(
                text("SELECT 1")
            )

        logger.info("Creating database tables...")
        Base.metadata.create_all(bind=engine)

        logger.info(
            "Database connected successfully."
        )

    except Exception as e:

        logger.error(
            f"Database connection failed: {e}"
        )

        raise


@app.on_event("shutdown")
async def shutdown():

    engine.dispose()

    logger.info(
        "Database connections closed."
    )


app.include_router(chat_router)