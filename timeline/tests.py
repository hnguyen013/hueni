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
        self.assertEqual(Lesson(title='Bảo tồn di sản văn hóa').interactive_worksheet_url, reverse('timeline:heritage_worksheet'))


class HeritageWorksheetTests(SimpleTestCase):
    @override_settings(DEBUG=True)
    def test_nine_tasks_and_self_assessment(self):
        response = self.client.get(reverse('timeline:heritage_worksheet'))
        self.assertEqual(response.status_code, 200)
        for number in range(1, 11):
            self.assertContains(response, f'id="task-{number}"')
        self.assertContains(response, 'Tự đánh giá')
        self.assertContains(response, 'hueni-heritage-worksheet-v1')
        self.assertNotContains(response, 'id="commitment-card"')
        self.assertNotContains(response, 'data-tree=')
        self.assertContains(response, 'theo 9 câu')
        self.assertContains(response, '0/10 phần')

    @override_settings(DEBUG=True)
    def test_family_keeps_its_own_storage_and_features(self):
        response = self.client.get(reverse('timeline:family_worksheet'))
        self.assertContains(response, 'hueni-family-worksheet-v1')
        self.assertContains(response, 'id="commitment-card"')
        self.assertContains(response, 'data-tree=')
        self.assertContains(response, '0/7 phần')

    def test_heritage_key_and_self_assessment(self):
        from .heritage_worksheet_content import TASKS as heritage
        self.assertEqual(len(heritage), 10)
        fields = [f for t in heritage for f in t['fields']]
        self.assertEqual(len(fields), len({f['id'] for f in fields}))
        graded = [f for f in fields if 'correct' in f or 'answers' in f]
        self.assertEqual(len(graded), 9)
        for field in graded:
            self.assertTrue(field['explanation'])
            self.assertTrue(all(0 <= i < len(field['options']) for i in field['correct']))
        matching = heritage[4]['fields']
        self.assertEqual([f['correct'] for f in matching], [[1], [2], [0], [3]])
        self.assertEqual(len(heritage[-1]['fields']), 5)
        self.assertTrue(all('correct' not in f for f in heritage[-1]['fields']))
        self.assertEqual(Lesson(title='Bảo vệ môi trường').interactive_worksheet_url, '')
