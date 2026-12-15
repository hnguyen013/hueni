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


class NationalWorksheetTests(SimpleTestCase):
    @override_settings(DEBUG=True)
    def test_page_has_seven_tasks_matching_and_word_count(self):
        response = self.client.get(reverse('timeline:national_worksheet'))
        self.assertEqual(response.status_code, 200)
        for number in range(1, 8):
            self.assertContains(response, f'id="task-{number}"')
        self.assertContains(response, 'Giáo dục công dân 8')
        self.assertContains(response, 'theo 17 câu')
        self.assertContains(response, 'hueni-national-worksheet-v1')
        self.assertContains(response, 'data-match-zone=', count=3)
        self.assertContains(response, 'data-kind="match"', count=10)
        self.assertContains(response, 'data-word-count="ambassador"')
        self.assertContains(response, 'data-show-field="commitment"')
        self.assertContains(response, 'id="commitment-card"')
        self.assertNotContains(response, 'data-tree=')
        self.assertNotContains(response, 'Hiểu di sản – Trân trọng di sản')

    def test_content_matches_word_worksheet(self):
        from .national_worksheet_content import TASKS as national
        self.assertEqual(len(national), 7)
        fields = [f for t in national for f in t['fields']]
        self.assertEqual(len(fields), len({f['id'] for f in fields}))
        graded = [f for f in fields if 'correct' in f or 'answers' in f]
        self.assertEqual(len(graded), 17)
        matches = [f for f in national[2]['fields'] if f['kind'] == 'match']
        self.assertEqual([f['correct'] for f in matches], [[0]] * 3 + [[1]] * 3 + [[2]] * 4)
        for field in graded:
            self.assertTrue(field['explanation'])
            self.assertTrue(all(0 <= i < len(field['options']) for i in field['correct']))
        self.assertNotIn('correct', national[0]['fields'][0])
        self.assertEqual(national[5]['fields'][0]['min_words'], 30)
        self.assertEqual(national[5]['fields'][0]['max_words'], 50)
        self.assertEqual(national[6]['fields'][1]['show_when'], {'field':'commitment', 'value':'7'})

    def test_grade8_link_and_card(self):
        lesson = Lesson(title='Tự hào về truyền thống dân tộc Việt Nam')
        self.assertEqual(lesson.interactive_worksheet_url, reverse('timeline:national_worksheet'))
        self.assertEqual(lesson.interactive_worksheet_grade, 'GDCD 8')
        self.assertIn('7 nhiệm vụ', lesson.interactive_worksheet_description)


class IdealWorksheetTests(SimpleTestCase):
    @override_settings(DEBUG=True)
    def test_page_contains_seven_tasks_and_live_map(self):
        response = self.client.get(reverse('timeline:ideal_worksheet'))
        self.assertEqual(response.status_code, 200)
        for number in range(1, 8):
            self.assertContains(response, f'id="task-{number}"')
        self.assertContains(response, 'Giáo dục công dân 9')
        self.assertContains(response, 'theo 6 câu')
        self.assertContains(response, 'hueni-ideal-worksheet-v1')
        self.assertContains(response, 'data-ideal=', count=7)
        self.assertContains(response, 'data-word-count="youth_message"')
        self.assertNotContains(response, 'id="commitment-card"')
        self.assertNotContains(response, 'data-tree=')
        self.assertNotContains(response, 'data-match-zone=')

    def test_content_and_answer_key(self):
        from .ideal_worksheet_content import TASKS as ideal
        self.assertEqual(len(ideal), 7)
        fields = [f for t in ideal for f in t['fields']]
        self.assertEqual(len(fields), len({f['id'] for f in fields}))
        graded = [f for f in fields if 'correct' in f or 'answers' in f]
        self.assertEqual(len(graded), 6)
        for field in graded:
            self.assertTrue(field['explanation'])
            self.assertTrue(all(0 <= i < len(field['options']) for i in field['correct']))
        self.assertEqual([f['correct'] for f in ideal[2]['fields'] if 'correct' in f], [[0],[1],[0],[1]])
        self.assertEqual(ideal[1]['fields'][-1]['id'], 'journey_4')
        self.assertTrue(ideal[1]['fields'][-1]['optional'])
        self.assertEqual(ideal[6]['fields'][0]['min_words'], 20)
        self.assertEqual(ideal[6]['fields'][0]['max_words'], 30)
        self.assertTrue(ideal[5]['ideal_map'])
        self.assertFalse(any('correct' in f for f in ideal[5]['fields']))

    def test_link_supports_li_and_ly_spelling(self):
        for title in ['Sống có lí tưởng', 'Sống có lý tưởng']:
            lesson = Lesson(title=title)
            self.assertEqual(lesson.interactive_worksheet_url, reverse('timeline:ideal_worksheet'))
            self.assertEqual(lesson.interactive_worksheet_grade, 'GDCD 9')
            self.assertIn('7 nhiệm vụ', lesson.interactive_worksheet_description)
