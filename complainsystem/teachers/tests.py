# from django.test import TestCase
# from django.urls import reverse

# from .models import Complaints


# class ComplaintFormViewTests(TestCase):
#     def test_get_renders_complaint_form(self):
#         response = self.client.get(reverse('create_complaint'))
#         self.assertEqual(response.status_code, 200)
#         self.assertContains(response, 'name="complaint_name"')
#         self.assertContains(response, 'name="location"')

#     def test_post_valid_complaint_saves_record(self):
#         response = self.client.post(
#             reverse('create_complaint'),
#             {
#                 'complaint_name': 'Alice',
#                 'contact': '9876543210',
#                 'title': 'Broken Projector',
#                 'description': 'Projector in Room 101 does not turn on.',
#                 'category': 'Equipment',
#                 'location': 'Room 101',
#             },
#         )
#         self.assertEqual(response.status_code, 200)
#         self.assertContains(response, 'Complaint filed successfully!')
#         self.assertEqual(Complaints.objects.count(), 1)
#         complaint = Complaints.objects.first()
#         assert complaint is not None
#         self.assertEqual(complaint.priority, 'Normal')
#         self.assertEqual(complaint.status, 'Pending')
#         self.assertIsInstance(str(complaint), str)

#     def test_post_invalid_complaint_rerenders_with_errors(self):
#         response = self.client.post(reverse('create_complaint'), {})
#         self.assertEqual(response.status_code, 200)
#         self.assertEqual(Complaints.objects.count(), 0)
#         self.assertContains(response, 'This field is required.')
