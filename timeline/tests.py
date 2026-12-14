from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from .models import Lesson
from .worksheet_content import TASKS


class FamilyWorksheetTests(SimpleTestCase):
    @override_settings(DEBUG=True)
    def test_page_has_all_tasks_and_controls(self):
        response = self.client.get(reverse('timeline:family_worksheet'))
        self.assertEqual(response.status_code, 200)
        for number in range(1, 8):
            self.assertContains(response, f'id="task-{number}"')
        self.assertContains(response, 'worksheet-result')
        self.assertContains(response, 'family_worksheet.js')
        self.assertContains(response, 'worksheet-content')
        self.assertNotContains(response, 'csrfmiddlewaretoken')

    def test_answer_key_has_thirteen_consistent_questions(self):
        graded = [f for t in TASKS for f in t['fields'] if 'correct' in f or 'answers' in f]
        self.assertEqual(len(TASKS), 7)
        self.assertEqual(len(graded), 13)
        ids = [f['id'] for t in TASKS for f in t['fields']]
        self.assertEqual(len(ids), len(set(ids)))
        for field in graded:
            self.assertTrue(field['explanation'])
            if 'correct' in field:
                self.assertTrue(field['correct'])
                self.assertTrue(all(0 <= i < len(field['options']) for i in field['correct']))

    def test_link_only_on_matching_lesson(self):
        lesson = Lesson(title='Tự hào về truyền thống gia đình, dòng họ')
        self.assertEqual(lesson.interactive_worksheet_url, reverse('timeline:family_worksheet'))
        self.assertEqual(Lesson(title='Bảo tồn di sản văn hóa').interactive_worksheet_url, '')
