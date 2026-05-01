import json
from django.core.management.base import BaseCommand
from hotels.models import Hotel

class Command(BaseCommand):
    help = 'Ingest data hotel dari file JSON'

    def handle(self, *args, **kwargs):
        path = 'hotels.json'

        try:
            with open(path, 'r') as file:
                data = json.load(file)
                
                hotel_list = []
                for item in data:
                    # Optional: Cek apakah hotel sudah ada agar tidak duplikat
                    if not Hotel.objects.filter(hotel_name=item['hotel_name']).exists():
                        hotel = Hotel(
                            hotel_name=item['hotel_name'],
                            harga=item['harga'],
                            rating=item['rating'],
                            lokasi=item['lokasi'],
                            review=item['review']
                        )
                        hotel_list.append(hotel)
                
                if hotel_list:
                    Hotel.objects.bulk_create(hotel_list)
                    self.stdout.write(self.style.SUCCESS(f'Berhasil menambahkan {len(hotel_list)} hotel baru!'))
                else:
                    self.stdout.write(self.style.WARNING('Tidak ada data baru yang ditambahkan (mungkin sudah ada di database).'))
                
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'File {path} tidak ditemukan di root project!'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Terjadi kesalahan: {e}'))