from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
  return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
  return {"item_id": item_id, "q": q}


@app.get("/about")
def get_about():
  return {
      "прізвище_ім'я": "Ярема Яна",
      "група": "КІПЗз-23-1",
      "предметна_область": (
          "Система управління проєктами та командною роботою TaskFlow UA"
      ),
  }
