from django.core.management.base import BaseCommand
import sqlite3
from pathlib import Path
from django.conf import settings
from hotel.models import Package, Reservation


class Command(BaseCommand):
    help = 'Seed Django tables from the legacy HotelDB.sqlite data'

    def handle(self, *args, **options):
        db_path = Path(settings.DATABASES['default']['NAME'])
        if not db_path.exists():
            self.stdout.write(self.style.ERROR('Legacy database not found'))
            return

        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        for table in ['Packages', 'Reservations']:
            cur.execute(f'SELECT name FROM sqlite_master WHERE type="table" AND name=?', (table,))
            if cur.fetchone() is None:
                self.stdout.write(self.style.WARNING(f'Table {table} not found in legacy DB'))
                continue

        packages = cur.execute('SELECT id, name, cost_per_person, description, complementary FROM Packages ORDER BY id').fetchall()
        for pkg_id, name, cost, description, complementary in packages:
            Package.objects.update_or_create(
                id=pkg_id,
                defaults={
                    'name': name,
                    'cost_per_person': cost,
                    'description': description or '',
                    'complementary': complementary or '',
                },
            )

        reservations = cur.execute('SELECT id, full_name, email, mobile, reservation_date, no_of_pax, total_cost, status FROM Reservations ORDER BY reservation_date DESC, id').fetchall()
        for row in reservations:
            Reservation.objects.update_or_create(
                id=row[0],
                defaults={
                    'full_name': row[1],
                    'email': row[2] or '',
                    'mobile': row[3] or '',
                    'reservation_date': row[4],
                    'no_of_pax': row[5],
                    'total_cost': row[6] or 0,
                    'status': row[7] or 'Pending',
                },
            )

        self.stdout.write(self.style.SUCCESS('Legacy data imported into Django models'))
