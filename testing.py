from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "Malli", "Age": 30},
    2: {"name": "Arjun", "Age": 25},
    3: {"name": "reddy", "Age": 20}
}

class User(BaseModel):
    name: str
    Age: int


#update the data
@app.put("/user_db/data/malli/update/{user_id}")
def user_update(user_id: int, user_data: User):
    if user_id in user_db:
        user_db[user_id] = user_data.dict()
        print(user_db)
        return {"message": "user updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "user not found"}


@app.delete("/user/malli/del/{user_id}")
def delete_user(user_id :int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message":"user deleted sucessfully"}
        
    else:
        {"meaasge":"not found"}

