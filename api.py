from fastapi import FastAPI
from dineoncampus import building, location

app = FastAPI()
# Doc are located at http://localhost:8000/docs

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/buildings")
def get_buildings():
    return building.get_buildings()

@app.get("/locations")
def get_locations( buildingId ):
    return locations.get_locations(buildingId)


@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "message": "Fetching item"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)