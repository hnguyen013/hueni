from django.urls import path

from . import views

app_name = "timeline"

urlpatterns = [
    path("phieu-hoc-tap/song-co-li-tuong/", views.IdealWorksheetView.as_view(), name="ideal_worksheet"),
    path("phieu-hoc-tap/truyen-thong-dan-toc/", views.NationalWorksheetView.as_view(), name="national_worksheet"),
    path("phieu-hoc-tap/bao-ton-di-san-van-hoa/", views.HeritageWorksheetView.as_view(), name="heritage_worksheet"),
    path("phieu-hoc-tap/truyen-thong-gia-dinh/", views.FamilyWorksheetView.as_view(), name="family_worksheet"),
    path("", views.TimelineHomeView.as_view(), name="home"),
    path("bai-hoc/<slug:slug>/", views.LessonDetailView.as_view(), name="lesson_detail"),
]
