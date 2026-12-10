from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import DATA_DIR, Settings

DATA_DIR.mkdir(exist_ok=True)
engine = create_engine(Settings().database_url)


def get_session() -> Iterator[Session]:
    """Abre uma conversa com o banco e fecha no final."""
    with Session(engine) as session:
        yield session
