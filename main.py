from fastapi import FastAPI

app = FastAPI()

@app.get("/", tags=["Home"])
def home():
    return {"message": "Hello"}

@app.post("/predict", tags=["Movies"])
def update_movie(movie: dict):
    movies = [
        {"id": 3, "name": "Inception"},
        {"id": 4, "name": "Interstellar"},
        {"id": 5, "name": "Dunkirk"}
    ]

    for m in movies:
        if m["id"] == movie["id"]:
            m.update(movie)
            return {"message": "Prediction made", "movie": m}

    
    return {"message": "Movie not found"}

@app.put("/movies/{movie_id}", tags=["Movies"])
def get_movie(movie_id: int):
    movies = [
        {"id": 5, "name": "Greenland"}
    ]

    for m in movies:
        if m["id"] == movie_id:
            return {"movie": m}

    return {"message": "Movie not found"}

@app.delete("/movies/{movie_id}", tags=["Movies"])
def delete_movie(movie_id: int):
    movies = [
        {"id": 5, "name": "Greenland"}
    ]

    for m in movies:
        if m["id"] == movie_id:
            movies.remove(m)
            return {"message": "Movie deleted"}
    return {"message": "Movie not found"}

