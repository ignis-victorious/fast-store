#
#  Import LIBRARIES
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Sequence

#  Import FILES
from db import engine, get_session
from fastapi import Depends, FastAPI
from models.models import User, UserPublic
from sqlmodel import Session, SQLModel, select

#  _____________________
#
#  uv run --package user-service fastapi dev services/user-service/main.py --port 8001


# Define the Lifespan function
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    In Python type hinting, an AsyncGenerator takes two main arguments: AsyncGenerator[YieldType, SendType].
    - None (YieldType): Your yield statement doesn't actually "send" an object to FastAPI (it just signals that startup is done), so it yields None.
    - None (SendType): FastAPI doesn't send any data back into your lifespan function while it's running.
    """
    # --- STARTUP LOGIC ---
    # This creates all tables defined in your SQLModel classes
    SQLModel.metadata.create_all(bind=engine)  # SQLModel.metadata.create_all(bind= engine)
    print("🚀 Database tables created!")

    yield  # The app runs while it "yields" here

    # --- SHUTDOWN LOGIC ---
    # (Optional: Close connections or clean up tasks)
    print("🛑 Shutting down...")


# Pass the lifespan to the FastAPI instance
app = FastAPI(lifespan=lifespan)

# {"password": "elle!","id": 0,"name": "elle","email": "elle@elle.com"}
# {"password": "emme!","id": 1,"name": "emme","email": "emme@emme.com"}
# {"password": "esse!","id": 2,"name": "esse","email": "esse@esse.com"}


@app.post(path="/users/", response_model=UserPublic)
def create_user(user: User, session: Session = Depends(dependency=get_session)) -> User:
    session.add(instance=user)
    session.commit()
    session.refresh(instance=user)
    return user


@app.get(path="/users/")
def read_users(session: Session = Depends(dependency=get_session)) -> Sequence[User]:
    users: Sequence[User] = session.exec(statement=select(User)).all()
    return users
    # While a Sequence behaves like a list (you can loop over it, index it, etc.), Python's type checker (like Pyrefly or Mypy) is being strict and saying, "Hey, a Sequence might be read-only, but you promised to return a mutable list!"


# app = FastAPI()


# @app.get(path="/health")
# def health_check() -> dict[str, str]:
#     return {"status": "ok", "service": "user-service"}


#
#  Import LIBRARIES
#  Import FILES
#  _____________________
#


# if __name__ == "__main__":
#     main()
