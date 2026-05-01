from ninja import Schema

class HotelSchema(Schema):
    hotel_name : str
    harga : int
    rating : float
    lokasi : str
    review : str


class NotFoundSchema(Schema):
    message: str