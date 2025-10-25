


import csv
from django.core.management.base import BaseCommand, CommandError
from .csv_db.models import Product

class Command(BaseCommand):
    #help = 'Displays a hello message and the current time'

    #def handle(self, *args, **kwargs):
    #    time = timezone.now().strftime('%X')
    #    self.stdout.write(f"Hello, Worldorld! The current time is: {time}")
    help = "Import products from a large CSV file efficiently."

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            default='large_dataset.csv',
            help='Path to the CSV file to import',
        )


    def handle(self, *args, **options):
        file_path = options['file']

        try:
            with open(file_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                products_to_create = []

                for row_number, row in enumerate(reader, start=1):
                    name = row.get('name')
                    category = row.get('category')
                    price = row.get('price')
                    stock = row.get('stock')


                    products_to_create.append(Product(
                            name=name,
                            category=category,
                            price=price,
                            stock=stock))






