from typing import List
from ninja import NinjaAPI
from hotels.models import Hotel
from hotels.schema import HotelSchema, NotFoundSchema

api = NinjaAPI()

@api.get("/hotels", response=List[HotelSchema])

def list_hotels(request):
    return Hotel.objects.all()


@api.get("/hotels/{hotel_name}", response={200: HotelSchema, 404: NotFoundSchema})  

def list_hotel(request, hotel_name: str):
    try:
        hotel = Hotel.objects.get(hotel_name=hotel_name)
        return 200, hotel
    except Hotel.DoesNotExist as e:
        return 404, {"message": "Hotel not found"}