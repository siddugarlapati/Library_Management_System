from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Book, UserProfile

class LibraryViewsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.reader = get_user_model().objects.create_user(username="synthetic_reader")
        cls.staff = get_user_model().objects.create_user(username="synthetic_staff", is_staff=True)
        book = Book.objects.create(title="Synthetic book", author="Test author", isbn="1234567890123")
        profile = UserProfile.objects.create(user=cls.reader)
        profile.borrowed_books.add(book)

    def test_catalogue_home_and_books(self):
        for name in ("home", "book_list"):
            response = self.client.get(reverse(name))
            self.assertContains(response, "Synthetic book")
            self.assertNotContains(response, "synthetic_reader")

    def test_anonymous_profiles_redirect(self):
        response = self.client.get(reverse("user_profile"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

    def test_nonstaff_profiles_redirect(self):
        self.client.force_login(self.reader)
        response = self.client.get(reverse("user_profile"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

    def test_staff_profiles_access(self):
        self.client.force_login(self.staff)
        response = self.client.get(reverse("user_profile"))
        self.assertContains(response, "synthetic_reader")
        self.assertContains(response, "Borrowed Books: 1")
