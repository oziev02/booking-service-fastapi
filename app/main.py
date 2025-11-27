from fastapi import FastAPI, Query, Depends
from typing import Optional
from datetime import date
from pydantic import BaseModel

app = FastAPI()

# Выносим в отдельный класс то,
# что клиент присылает в запросе (фильтры поиска: локация, даты, звёзды, SPA).
# Поля с "Optional" клиент может не заполнять!
class HotelsSearchArgs:
    def __init__(
        self,
        location: str,
        date_from: date,
        date_to: date,
        has_spa: Optional[bool] = None,
        stars: Optional[int] = Query(None, ge=1, le=5)
    ):
        self.location = location
        self.date_from = date_from
        self.date_to = date_to
        self.has_spa = has_spa
        self.stars = stars

# Модель для валидации. Пока нигде не участвует.
class SHotel(BaseModel):
    address: str
    name: str
    stars: int

# Описываем get-запрос
@app.get("/hotels")
def get_hotels(
    search_args: HotelsSearchArgs = Depends()
):
    return search_args

# SBooking - это Pydantic-модель входных данных, то есть JSON-тело для POST-запроса.
# Так как она стоит в аргументе функции, FastAPI понимает:
# клиент должен прислать JSON, соответствующий SBooking.
class SBooking(BaseModel):
    room_id: int
    date_from: date
    date_to: date

@app.post("/bookings")
def add_booking(booking: SBooking):
    pass