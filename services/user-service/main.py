#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
#  _____________________
#
#  uv run --package user-service fastapi dev services/user-service/main.py --port 8001


app = FastAPI()


@app.get(path="/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "user-service"}


# if __name__ == "__main__":
#     main()
