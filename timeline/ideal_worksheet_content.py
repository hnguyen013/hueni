"""Grade 9 worksheet adapted from the supplied Word file; reflections are ungraded."""
from .worksheet_content import field


def essay(id, label, hint, **kwargs):
    return field(id, label, 'essay', hint=hint, **kwargs)


TASKS = [
 dict(title='Khởi động – Lí tưởng là gì?', intro='Xem phần mở đầu video và chọn những từ khóa gắn với “sống có lí tưởng”.', fields=[
  field('ideal_keywords', 'Chọn tất cả từ khóa phù hợp', 'multi', options=['Mục tiêu cao đẹp', 'Có kế hoạch', 'Nỗ lực, rèn luyện', 'Cống hiến', 'Sống tùy hứng', 'Trách nhiệm với cộng đồng'], correct=[0,1,2,3,5], explanation='Sống có lí tưởng gắn với mục tiêu cao đẹp, kế hoạch, nỗ lực và trách nhiệm, cống hiến. Sống tùy hứng không thể hiện sự theo đuổi mục tiêu bền vững.'),
  essay('ideal_difference', 'Lí tưởng sống khác với một mong muốn nhất thời ở điểm nào?', 'Liên hệ mục tiêu có ý nghĩa lâu dài, định hướng hành động, sự kiên trì và trách nhiệm. Mong muốn nhất thời có thể thay đổi nhanh và chưa gắn với kế hoạch thực hiện.')]),
 dict(title='Theo dấu chân Bác – Hành trình hình thành lí tưởng', intro='Hoàn thành bảng dựa trên video, sau đó mô tả quá trình bằng 3–4 từ khóa. Những ô này là tự luận, có thể có nhiều cách diễn đạt phù hợp.', fields=[
  essay('mai_values', 'Nhà lưu niệm tại Mai Thúc Loan: Gia đình, truyền thống hiếu học; chứng kiến cuộc sống cơ cực của nhân dân → Giá trị góp phần hình thành lí tưởng?', 'Liên hệ truyền thống hiếu học, lòng nhân ái và sự quan tâm đến cuộc sống nhân dân; đối chiếu chi tiết trong video.'),
  essay('duong_values', 'Dương Nỗ: Gần gũi đời sống nhân dân, thiên nhiên và sinh hoạt cộng đồng → Giá trị góp phần hình thành lí tưởng?', 'Có thể liên hệ tình yêu quê hương, sự gắn bó với nhân dân và cộng đồng.'),
  essay('school_values', 'Trường Quốc Học Huế: Tiếp thu tri thức; chứng kiến bất công; tham gia phong trào chống thuế năm 1908 → Giá trị góp phần hình thành lí tưởng?', 'Dựa vào tư liệu trong phiếu và video, liên hệ tinh thần học hỏi, nhận thức về bất công, lòng yêu nước và trách nhiệm.'),
  essay('museum_values', 'Bảo tàng Hồ Chí Minh: Nhìn lại hành trình từ Nguyễn Sinh Cung đến Nguyễn Tất Thành → Giá trị góp phần hình thành lí tưởng?', 'Liên hệ quá trình tích lũy nhận thức, trải nghiệm và khát vọng cống hiến qua hành trình được giới thiệu.'),
  essay('journey_1', 'Từ khóa 1 →', 'Chọn một từ/cụm từ ngắn mô tả điểm đầu của quá trình, ví dụ: học hỏi.'),
  essay('journey_2', 'Từ khóa 2 →', 'Nêu bước tiếp theo theo cách em hiểu, ví dụ: trải nghiệm.'),
  essay('journey_3', 'Từ khóa 3 →', 'Liên hệ sự trưởng thành trong nhận thức, ví dụ: thấu hiểu.'),
  essay('journey_4', 'Từ khóa 4 (không bắt buộc)', 'Có thể bổ sung một từ khóa về mục tiêu, trách nhiệm hoặc cống hiến.', optional=True)]),
 dict(title='Giải mã ý nghĩa của lí tưởng sống', intro='Chọn Đúng hoặc Sai cho từng nhận định và giải thích một lựa chọn.', fields=[
  field('true_1', 'Lí tưởng sống có thể được hình thành qua học tập và trải nghiệm thực tế.', 'select', options=['Đúng', 'Sai'], correct=[0], explanation='Học tập và trải nghiệm giúp hình thành nhận thức, giá trị và mục tiêu sống.'),
  field('true_2', 'Chỉ người trưởng thành mới cần xác định lí tưởng sống.', 'select', options=['Đúng', 'Sai'], correct=[1], explanation='Học sinh có thể từng bước xác định mục tiêu tốt đẹp, phù hợp với lứa tuổi và rèn luyện để hướng tới mục tiêu đó.'),
  field('true_3', 'Lí tưởng sống giúp con người xác định mục tiêu và có động lực phấn đấu.', 'select', options=['Đúng', 'Sai'], correct=[0], explanation='Lí tưởng định hướng mục tiêu và tạo động lực cho sự phấn đấu, rèn luyện.'),
  field('true_4', 'Có lí tưởng nghĩa là chỉ cần có ước mơ lớn, không cần kế hoạch hành động.', 'select', options=['Đúng', 'Sai'], correct=[1], explanation='Cần biến mục tiêu thành kế hoạch và hành động cụ thể, kiên trì thực hiện.'),
  essay('true_reason', 'Giải thích một lựa chọn của em.', 'Nêu nhận định em chọn, giải thích bằng lời của em và đưa ra một ví dụ phù hợp.')]),
 dict(title='Từ nhận thức đến hành động', intro='Một bạn cho rằng: “Học sinh lớp 9 còn nhỏ, chưa cần nghĩ đến lí tưởng sống; cứ học qua ngày là được.”', fields=[
  essay('talk', 'Em sẽ trao đổi với bạn như thế nào?', 'Trao đổi tôn trọng: học sinh có thể bắt đầu từ mục tiêu học tập, rèn luyện và việc làm có ích. Đề xuất một kế hoạch nhỏ, phù hợp với khả năng thay vì chỉ học qua ngày.')]),
 dict(title='Lí tưởng của thanh niên Việt Nam hôm nay', intro='Chọn tất cả những việc làm phù hợp.', fields=[
  field('youth_actions', 'Những việc làm thể hiện lí tưởng sống tích cực', 'multi', options=['Tích cực học tập, lao động và rèn luyện.', 'Chủ động tham gia hoạt động vì cộng đồng.', 'Rèn luyện sức khỏe và năng lực bản thân.', 'Sống thờ ơ với các vấn đề chung.', 'Có trách nhiệm với gia đình, cộng đồng và đất nước.', 'Xác định mục tiêu học tập phù hợp với khả năng và định hướng tương lai.'], correct=[0,1,2,4,5], explanation='Học tập, rèn luyện, tham gia cộng đồng, sống có trách nhiệm và xác định mục tiêu phù hợp đều là việc làm tích cực. Thờ ơ với các vấn đề chung không phù hợp.')]),
 dict(title='Bản đồ lí tưởng của tôi', ideal_map=True, intro='Xác định mục tiêu có ý nghĩa và những bước em có thể thực hiện. Bản đồ cập nhật theo nội dung em điền, không chấm đúng/sai tự động.', fields=[
  essay('goal', 'Mục tiêu em muốn hướng tới', 'Nêu một mục tiêu tốt đẹp, cụ thể và phù hợp với khả năng của em.'),
  essay('goal_why', 'Vì sao mục tiêu đó có ý nghĩa?', 'Liên hệ lợi ích đối với bản thân và những người xung quanh.'),
  essay('step_1', 'Việc em sẽ làm 1', 'Chọn một hành động cụ thể để bắt đầu.'),
  essay('step_2', 'Việc em sẽ làm 2', 'Nêu một việc giúp em rèn luyện hoặc phát triển năng lực.'),
  essay('step_3', 'Việc em sẽ làm 3', 'Có thể nêu cách duy trì hoặc kiểm tra tiến độ.'),
  essay('difficulty', 'Khó khăn có thể gặp', 'Dự đoán trở ngại thực tế, ví dụ thời gian, kiến thức, kỹ năng hoặc thói quen.'),
  essay('solution', 'Cách em sẽ vượt qua', 'Nêu cách điều chỉnh kế hoạch, tìm hỗ trợ và kiên trì thực hiện.')]),
 dict(title='Thông điệp tuổi trẻ', intro='Viết thông điệp 20–30 từ về lí tưởng sống của học sinh hôm nay.', fields=[
  essay('youth_message', 'Thông điệp của em (20–30 từ)', 'Thể hiện mục tiêu, nỗ lực rèn luyện, trách nhiệm hoặc tinh thần cống hiến. Bộ đếm hỗ trợ độ dài, không tự chấm chất lượng thông điệp.', min_words=20, max_words=30)]),
]
