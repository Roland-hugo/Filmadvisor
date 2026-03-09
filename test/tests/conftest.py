import pytest
import os
from contextlib import contextmanager
from typing import Generator, Iterator, cast, Any
from pydantic import BaseModel
from sqlalchemy import URL, insert, delete, Table, Engine, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


LOCAL_POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
LOCAL_POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "password")
LOCAL_POSTGRES_HOST = os.getenv("DATABASE_HOST", "comicsworld-postgres")
LOCAL_POSTGRES_DB = os.getenv("POSTGRES_DB", "comicsworld")
LOCAL_POSTGRES_PORT = os.getenv("DATABASE_PORT", "5432")


# standardized pytest config function
def pytest_sessionstart(session: pytest.Session) -> None:
    """Predefined pytest function to configure custom env variables before starting the tests."""

    # Preparing a pytest session with env variables required by pydantic settings class
    os.environ["POSTGRES_DB"] = LOCAL_POSTGRES_DB
    os.environ["POSTGRES_USER"] = LOCAL_POSTGRES_USER
    os.environ["POSTGRES_PASSWORD"] = LOCAL_POSTGRES_PASSWORD
    os.environ["DATABASE_HOST"] = LOCAL_POSTGRES_HOST
    os.environ["DATABASE_PORT"] = LOCAL_POSTGRES_PORT


@pytest.fixture(name="local_engine")
def get_local_postgres_engine() -> Engine:
    local_database_url = URL.create(
        "postgresql+psycopg",
        username=LOCAL_POSTGRES_USER,
        password=LOCAL_POSTGRES_PASSWORD,
        host=LOCAL_POSTGRES_HOST,
        database=LOCAL_POSTGRES_DB,
        port=int(LOCAL_POSTGRES_PORT),
    )

    return create_engine(local_database_url)


@pytest.fixture(scope="function", name="local_session")
def get_local_postgres_session() -> Session:
    local_database_url = URL.create(
        "postgresql+psycopg",
        username=LOCAL_POSTGRES_USER,
        password=LOCAL_POSTGRES_PASSWORD,
        host=LOCAL_POSTGRES_HOST,
        database=LOCAL_POSTGRES_DB,
        port=int(LOCAL_POSTGRES_PORT),
    )

    local_database_engine: Engine = create_engine(
        url=local_database_url,
    )

    session = sessionmaker(
        autocommit=False,
        autoflush=False,
        expire_on_commit=True,
        bind=local_database_engine,
    )

    return session()


@pytest.fixture(scope="function")
def setup_test_table() -> Generator:
    """Provides a customizable fixture to insert data for test a table."""

    @contextmanager
    def _prepare_local_table(
        engine: Engine,
        dao: DeclarativeBase,
        data: list[BaseModel] | list[dict[str, Any]],
    ) -> Iterator[None]:
        # must override mypy here to avoid fake positive type error
        # in SQLAlchemy stubs, __table__ is too large typed as FromClause...
        table = cast(Table, dao.__table__)
        # improve fixture to exclude autoincrement / identity always columns handled by the database
        insertable_columns = [
            c.name
            for c in table.columns
            if not (
                c.autoincrement is True
                or (c.identity is not None and c.identity.always)
            )
        ]

        if all([isinstance(c, BaseModel) for c in data]):
            # mypy doesn't understand that if all is True then each obj in list is BaseModel instance
            dict_data = [
                {
                    col: value
                    for col, value in d.model_dump(exclude_none=True).items()  # type: ignore
                    if col in insertable_columns
                }
                for d in data
            ]
        elif all([isinstance(c, dict) for c in data]):
            # mypy doesn't understand that if all is True then each obj in list is a dict instance
            dict_data = [
                {
                    col: value
                    for col, value in d.items()  # type: ignore
                    if col in insertable_columns and value is not None
                }
                for d in data
            ]  # type: ignore
        else:
            raise TypeError("expected list of dict or BaseModel of dict")

        with engine.connect() as conn:
            conn.execute(delete(table))

            if len(dict_data) != 0:
                # security to handle list of objects with different structure
                # in order to avoid CompileError: INSERT has different column sets
                for row in dict_data:
                    conn.execute(insert(table).values(**row))
                conn.commit()

        try:
            yield

        # teardown to be executed after test execution
        finally:
            with engine.connect() as conn:
                conn.execute(delete(table))
                conn.commit()

    yield _prepare_local_table
