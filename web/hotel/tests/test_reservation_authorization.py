from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from hotel.models import Reservation


class ReservationAuthorizationTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.customer = user_model.objects.create_user('customer', password='safe-test-password')
        self.other_customer = user_model.objects.create_user('other', password='safe-test-password')
        self.staff = user_model.objects.create_user('staff', password='safe-test-password', is_staff=True)
        self.owned_reservation = Reservation.objects.create(
            id='R9001', owner=self.customer, full_name='Customer Guest',
            reservation_date=date.today(), no_of_pax=2,
        )
        self.other_reservation = Reservation.objects.create(
            id='R9002', owner=self.other_customer, full_name='Other Guest',
            reservation_date=date.today(), no_of_pax=2,
        )

    def test_customer_lists_only_owned_reservations(self):
        self.client.force_login(self.customer)
        response = self.client.get(reverse('hotel:reservation_list'))
        self.assertContains(response, self.owned_reservation.id)
        self.assertNotContains(response, self.other_reservation.id)

    def test_customer_cannot_edit_or_cancel_another_customers_reservation(self):
        self.client.force_login(self.customer)
        self.assertEqual(
            self.client.get(reverse('hotel:reservation_edit', args=[self.other_reservation.id])).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(reverse('hotel:reservation_cancel', args=[self.other_reservation.id])).status_code,
            404,
        )
        self.other_reservation.refresh_from_db()
        self.assertEqual(self.other_reservation.status, 'Pending')

    def test_staff_can_view_and_manage_all_reservations(self):
        self.client.force_login(self.staff)
        response = self.client.get(reverse('hotel:reservation_list'))
        self.assertContains(response, self.owned_reservation.id)
        self.assertContains(response, self.other_reservation.id)
        response = self.client.post(reverse('hotel:reservation_cancel', args=[self.other_reservation.id]))
        self.assertEqual(response.status_code, 302)
        self.other_reservation.refresh_from_db()
        self.assertEqual(self.other_reservation.status, 'Cancelled')

    def test_cancellation_rejects_get_requests(self):
        self.client.force_login(self.customer)
        response = self.client.get(reverse('hotel:reservation_cancel', args=[self.owned_reservation.id]))
        self.assertEqual(response.status_code, 405)
        self.owned_reservation.refresh_from_db()
        self.assertEqual(self.owned_reservation.status, 'Pending')
