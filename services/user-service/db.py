#
#  Import LIBRARIES
from typing import Generator

from sqlmodel import Session, create_engine

#  Import FILES
#  _____________________
#


#  Setup Engine Setup Lifespan function
engine = create_engine(url="sqlite:///database.db", connect_args={"check_same_thread": False})


def get_session() -> Generator[Session, None, None]:
    with Session(bind=engine) as session:
        yield session
