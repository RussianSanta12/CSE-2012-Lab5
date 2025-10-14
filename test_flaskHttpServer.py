import unittest
import json
from flaskHttpServer import app

class FlaskHttpServerTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        # Add a subscriber for delete tests
        self.app.post('/add-subscriber',
            data=json.dumps({'name': 'Alice', 'URI': 'http://good.site.com'}),
            content_type='application/json')

    def test_delete_existing_subscriber(self):
        response = self.app.post('/delete-subscriber',
            data=json.dumps({'name': 'Alice'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'deleted successfully', response.data)

    def test_delete_nonexistent_subscriber(self):
        response = self.app.post('/delete-subscriber',
            data=json.dumps({'name': 'Bob'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertIn(b'not found', response.data)

    def test_delete_missing_name(self):
        response = self.app.post('/delete-subscriber',
            data=json.dumps({}),
            content_type='application/json')
        # Should return 404 or 400 depending on implementation
        self.assertTrue(response.status_code in [400, 404])

    def test_update_subject_valid(self):
        response = self.app.post('/update-subject',
            data=json.dumps({'subject': 'New Weather Alert'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Subject updated to: New Weather Alert', response.data)

    def test_update_subject_missing(self):
        response = self.app.post('/update-subject',
            data=json.dumps({}),
            content_type='application/json')
        # Should return 200 or 400 depending on implementation
        self.assertTrue(response.status_code in [200, 400])

if __name__ == '__main__':
    unittest.main()
