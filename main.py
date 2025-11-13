from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Country API", version="1.0", description="A simple API for managing countries.")

# DTO
class CountryDto(BaseModel):
    name: str

# In-memory list of countries
countries: List[str] = ["USA", "Canada", "Japan"]

# GET all countries
@app.get("/countries", response_model=List[str])
def get_countries():
    return countries

# GET a specific country
@app.get("/countries/{id}", response_model=str)
def get_country(id: int):
    if id < 0 or id >= len(countries):
        raise HTTPException(status_code=404, detail="Country not found")
    return countries[id]

# POST a new country
@app.post("/countries", response_model=str, status_code=201)
def add_country(country: CountryDto):
    countries.append(country.name)
    return country.name

# PUT update a country
@app.put("/countries/{id}", response_model=str)
def update_country(id: int, country: CountryDto):
    if id < 0 or id >= len(countries):
        raise HTTPException(status_code=404, detail="Country not found")
    countries[id] = country.name
    return country.name

# PATCH partial update (same as PUT here)
@app.patch("/countries/{id}", response_model=str)
def patch_country(id: int, country: CountryDto):
    if id < 0 or id >= len(countries):
        raise HTTPException(status_code=404, detail="Country not found")
    countries[id] = country.name
    return country.name

# DELETE a country
@app.delete("/countries/{id}", status_code=204)
def delete_country(id: int):
    if id < 0 or id >= len(countries):
        raise HTTPException(status_code=404, detail="Country not found")
    countries.pop(id)
    return
