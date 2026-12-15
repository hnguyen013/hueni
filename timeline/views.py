from django.db.models import Prefetch
from django.views.generic import DetailView, ListView, TemplateView

from .models import Era, Lesson


class TimelineHomeView(ListView):
    """
    Trang chủ / Hành trình — render templates/timeline/timeline_home.html.
    Template lặp `{% for era in eras %}` -> `{% for lesson in era.lessons.all %}`,
    nên context_object_name phải là 'eras', và lessons prefetch phải được lọc
    is_published=True ngay trong Prefetch để era.lessons.all() trong template
    trả về đúng danh sách đã lọc (không phải toàn bộ lessons).
    """

    model = Era
    template_name = "timeline/timeline_home.html"
    context_object_name = "eras"

    def get_queryset(self):
        return Era.objects.prefetch_related(
            Prefetch(
                "lessons",
                queryset=Lesson.objects.filter(is_published=True),
            )
        )


class LessonDetailView(DetailView):
    """
    Trang chi tiết bài học — render templates/timeline/lesson_detail.html.
    Template cần 1 object tên 'lesson' với:
      - lesson.era (select_related, dùng cho breadcrumb)
      - lesson.video (select_related, OneToOne ngược — Django hỗ trợ
        select_related trên reverse OneToOneField)
      - lesson.worksheets.all
      - lesson.quizzes.all -> .questions.all -> .choices.all
      - lesson.maps.all -> .markers.all
      - lesson.galleries.all -> .images.all
    Toàn bộ được nạp trong 1 query trọn gói (select_related + prefetch_related)
    để tránh N+1 khi template lặp qua từng section.
    """

    model = Lesson
    template_name = "timeline/lesson_detail.html"
    context_object_name = "lesson"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return (
            Lesson.objects.filter(is_published=True)
            .select_related("era", "video")
            .prefetch_related(
                "worksheets",
                "quizzes__questions__choices",
                "maps__markers",
                "galleries__images",
            )
        )


class FamilyWorksheetView(TemplateView):
    template_name = 'timeline/family_worksheet.html'

    def get_context_data(self, **kwargs):
        from .worksheet_content import TASKS
        context = super().get_context_data(**kwargs)
        context.update(tasks=TASKS, worksheet_title='Tự hào về truyền thống gia đình, dòng họ',
                       worksheet_grade='Giáo dục công dân 6 · Bài 1',
                       worksheet_intro='Khám phá truyền thống gia đình, dòng họ qua những dấu ấn tuổi thơ và học tập của Chủ tịch Hồ Chí Minh tại Huế.',
                       worksheet_instructions='Hoàn thành 7 nhiệm vụ.', graded_count=13,
                       storage_key='hueni-family-worksheet-v1', family=True,
                       worksheet_card_title='Phiếu học tập tương tác · GDCD 6')
        return context


class HeritageWorksheetView(TemplateView):
    template_name = 'timeline/family_worksheet.html'

    def get_context_data(self, **kwargs):
        from .heritage_worksheet_content import TASKS
        context = super().get_context_data(**kwargs)
        context.update(tasks=TASKS, worksheet_title='Bảo tồn di sản văn hóa',
                       worksheet_grade='Giáo dục công dân 7 · Bài 5',
                       worksheet_intro='Dấu chân tuổi thơ Chủ tịch Hồ Chí Minh tại xứ Huế.',
                       worksheet_instructions='Hoàn thành 9 nhiệm vụ và phần tự đánh giá.',
                       graded_count=sum(1 for t in TASKS for f in t['fields'] if 'correct' in f or 'answers' in f),
                       storage_key='hueni-heritage-worksheet-v1', family=False,
                       worksheet_footer='Hiểu di sản – Trân trọng di sản – Chung tay bảo tồn di sản.')
        return context


class NationalWorksheetView(TemplateView):
    template_name = 'timeline/family_worksheet.html'

    def get_context_data(self, **kwargs):
        from .national_worksheet_content import TASKS, PLACES
        context = super().get_context_data(**kwargs)
        context.update(tasks=TASKS, worksheet_title='Tự hào về truyền thống dân tộc Việt Nam',
                       worksheet_grade='Giáo dục công dân 8 · Bài 1',
                       worksheet_intro='Theo dấu chân Bác – Khám phá truyền thống dân tộc qua di sản Hồ Chí Minh ở Huế.',
                       worksheet_instructions='Hoàn thành 7 nhiệm vụ.',
                       graded_count=17, storage_key='hueni-national-worksheet-v1',
                       national=True, matching_places=PLACES,
                       worksheet_footer='Hiểu truyền thống → Trân trọng truyền thống → Tự hào → Tiếp nối → Lan tỏa. Theo dấu chân Bác – Gìn giữ truyền thống – Vững bước tương lai.')
        return context


class IdealWorksheetView(TemplateView):
    template_name = 'timeline/family_worksheet.html'

    def get_context_data(self, **kwargs):
        from .ideal_worksheet_content import TASKS
        context = super().get_context_data(**kwargs)
        context.update(tasks=TASKS, worksheet_title='Sống có lí tưởng',
                       worksheet_grade='Giáo dục công dân 9 · Bài 1',
                       worksheet_intro='Hành trình hình thành lí tưởng sống của Chủ tịch Hồ Chí Minh qua những dấu ấn tại Huế.',
                       worksheet_instructions='Hoàn thành 7 nhiệm vụ.',
                       graded_count=6, storage_key='hueni-ideal-worksheet-v1',
                       worksheet_footer='Xác định mục tiêu – Kiên trì rèn luyện – Sống có trách nhiệm – Sẵn sàng cống hiến.')
        return context
