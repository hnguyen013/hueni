from django.db import models


class Era(models.Model):
    """Một giai đoạn/thời kỳ trong dòng thời gian, chứa nhiều Lesson bên trong."""

    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    year_label = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Era'
        verbose_name_plural = 'Eras'

    def __str__(self):
        return self.name


class Lesson(models.Model):
    """Một bài học thuộc về một Era, hiển thị trong dòng thời gian và trang chi tiết."""

    era = models.ForeignKey(Era, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    year_label = models.CharField(max_length=100, blank=True)
    summary = models.TextField(blank=True)
    body = models.TextField(blank=True)
    # Upload file (sẽ mất trên Render free) HOẶC dán URL ảnh ngoài (bền vững).
    cover_image = models.ImageField(
        upload_to='lessons/covers/', blank=True, null=True,
        help_text='Upload ảnh bìa (sẽ mất khi redeploy trên free tier). Ưu tiên dùng Cover image url bên dưới.',
    )
    cover_image_url = models.URLField(
        blank=True,
        help_text='URL ảnh bìa công khai (Imgur, Cloudinary, Drive public...). Ưu tiên hơn file upload.',
    )
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Lesson'
        verbose_name_plural = 'Lessons'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return f'/bai-hoc/{self.slug}/'

    @property
    def cover_image_src(self):
        """URL ảnh bìa: ưu tiên cover_image_url, fallback file upload."""
        if self.cover_image_url:
            return self.cover_image_url
        if self.cover_image:
            try:
                return self.cover_image.url
            except ValueError:
                return ''
        return ''

    @property
    def interactive_worksheet_url(self):
        from django.urls import reverse
        from django.utils.text import slugify
        title_key = slugify(self.title.replace('đ', 'd').replace('Đ', 'D'))
        if 'song-co-li-tuong' in title_key or 'song-co-ly-tuong' in title_key:
            return reverse('timeline:ideal_worksheet')
        if 'truyen-thong-dan-toc' in slugify(self.title.replace('đ', 'd').replace('Đ', 'D')):
            return reverse('timeline:national_worksheet')
        if 'bao-ton-di-san-van-hoa' in slugify(self.title.replace('đ', 'd').replace('Đ', 'D')):
            return reverse('timeline:heritage_worksheet')
        if 'truyen-thong-gia-dinh' in slugify(self.title.replace('đ', 'd').replace('Đ', 'D')):
            return reverse('timeline:family_worksheet')
        return ''

    @property
    def interactive_worksheet_grade(self):
        if 'song-co-li-tuong' in self.interactive_worksheet_url:
            return 'GDCD 9'
        if 'truyen-thong-dan-toc' in self.interactive_worksheet_url:
            return 'GDCD 8'
        return 'GDCD 7' if 'bao-ton-di-san' in self.interactive_worksheet_url else 'GDCD 6'

    @property
    def interactive_worksheet_description(self):
        if self.interactive_worksheet_grade == 'GDCD 9':
            return '7 nhiệm vụ tìm hiểu lí tưởng sống: chọn đáp án, đúng/sai, lập bản đồ mục tiêu và viết thông điệp tuổi trẻ.'
        if self.interactive_worksheet_grade == 'GDCD 8':
            return '7 nhiệm vụ tìm hiểu truyền thống dân tộc: kéo–thả, chọn đáp án, viết thông điệp và cam kết hành động.'
        if self.interactive_worksheet_grade == 'GDCD 7':
            return '9 nhiệm vụ khám phá di sản văn hóa và phần tự đánh giá. Chọn, ghép và kiểm tra đáp án ngay trên web.'
        return '7 nhiệm vụ khám phá truyền thống gia đình, dòng họ. Chọn, điền và kiểm tra đáp án ngay trên web.'
