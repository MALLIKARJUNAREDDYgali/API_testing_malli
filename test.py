from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/MAlli/arjun")
def add(a:int,b:int):
          return a+b



class Subtraction(BaseModel):
        a:int
        b:int
@app.post("/subtract")
def sub(a:int,b:int):
        return a-b

@app.post("/sub")
def subtract_num(model:Subtraction):
        return sub(model.a,model.b)

print(sub(2,3))
print(add(3,7))