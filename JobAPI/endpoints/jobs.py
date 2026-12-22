import uvicorn
from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.get("/")
async def root():
    return {"message": "Hello, World", "code": "400 Yay"}

# GET responses

# POST responses
# Step 1 - user submits a job, accept a request and return a response
@app.get("/users/{user_id}")
def get_user(user_id:int, is_active: bool = True):
    return {"user_id": user_id,"activity":is_active }

# PATCH responses


def main():
    print("success?")
    
    

if __name__ == "__main__":
    uvicorn.run(app, host='0.0.0.0', port = 8000) 

