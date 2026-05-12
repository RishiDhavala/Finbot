from app.db.models.audit_logs import Base

from app.db.session.pg_session import engine


print("Creating database tables...")


Base.metadata.create_all(bind=engine)


print("Database tables created.")