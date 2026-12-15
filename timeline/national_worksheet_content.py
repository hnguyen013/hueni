"""Grade 8 worksheet adapted from the supplied Word file; personal reflections are ungraded."""
from .worksheet_content import field


def essay(id, label, hint, **kwargs):
    return field(id, label, 'essay', hint=hint, **kwargs)


PLACES = ['Nhà lưu niệm Chủ tịch Hồ Chí Minh ở Dương Nỗ', 'Trường Quốc Học Huế', 'Bảo tàng Hồ Chí Minh tại Huế']
VALUES = [('Yêu quê hương', 0), ('Nhân ái', 0), ('Giản dị', 0), ('Hiếu học', 1), ('Ý chí vượt khó', 1), ('Khát vọng cống hiến', 1), ('Lòng yêu nước', 2), ('Đoàn kết', 2), ('Kiên cường', 2), ('Trách nhiệm', 2)]
BEHAVIORS = [
 ('Tìm hiểu về những địa điểm gắn với Chủ tịch Hồ Chí Minh ở Huế', 0, 'Tìm hiểu di sản giúp em hiểu và trân trọng lịch sử, truyền thống.'),
 ('Giới thiệu với bạn bè về những giá trị tốt đẹp của dân tộc', 0, 'Chia sẻ thông tin đúng giúp lan tỏa những giá trị tốt đẹp.'),
 ('Cho rằng truyền thống dân tộc là chuyện của quá khứ', 1, 'Truyền thống còn có ý nghĩa trong cuộc sống hiện tại và cần được tiếp nối.'),
 ('Chăm chỉ học tập, rèn luyện để trở thành người có ích', 0, 'Học tập và rèn luyện là hành động cụ thể để phát huy truyền thống.'),
 ('Có hành vi thiếu tôn trọng tại các di tích lịch sử', 1, 'Cần giữ thái độ tôn trọng, tuân thủ nội quy và bảo vệ di tích.'),
 ('Chia sẻ những hình ảnh, câu chuyện đẹp về di sản Hồ Chí Minh', 0, 'Chia sẻ có trách nhiệm góp phần lan tỏa sự trân trọng di sản.'),
 ('Chủ động tham gia các hoạt động tìm hiểu lịch sử, văn hóa địa phương', 0, 'Tham gia hoạt động phù hợp giúp em hiểu hơn về truyền thống quê hương.'),
]
TASKS = [
 dict(title='Khởi động – Dấu chân Bác ở Huế', intro='Quan sát hình ảnh, video về di sản Hồ Chí Minh ở Huế và lựa chọn những từ khóa liên quan đến truyền thống dân tộc Việt Nam. Đây là hoạt động khám phá, không chấm điểm.', fields=[
  field('keywords', 'Những từ khóa em nhận ra', 'multi', options=['Yêu nước', 'Hiếu học', 'Nhân ái', 'Đoàn kết', 'Cần cù lao động', 'Ý chí vượt khó', 'Yêu quê hương', 'Tôn sư trọng đạo', 'Khát vọng cống hiến']),
  essay('prominent', 'Từ khóa nào nổi bật nhất qua hành trình của Chủ tịch Hồ Chí Minh ở Huế? Vì sao?', 'Chọn từ khóa em thấy nổi bật, nêu chi tiết trong tư liệu và giải thích. Có thể có nhiều cách trả lời hợp lý.')]),
 dict(title='Khám phá di sản – Nhận diện truyền thống', intro='Sau khi xem video “Theo dấu chân Bác – Hành trình khám phá di sản Hồ Chí Minh ở thành phố Huế”, ghi lại dấu ấn và giá trị em nhận ra.', fields=[
  *[f for i, place in enumerate(PLACES) for f in [
   essay('place_'+str(i)+'_detail', place + ': Dấu ấn/chi tiết em ấn tượng', 'Nêu một chi tiết cụ thể em quan sát được trong video về địa điểm này.'),
   essay('place_'+str(i)+'_value', place + ': Truyền thống, giá trị được thể hiện', 'Liên hệ chi tiết quan sát với một giá trị phù hợp; giải thích bằng lời của em.')]],
  essay('connections', 'Qua ba địa điểm, em nhận thấy những truyền thống tốt đẹp nào của dân tộc Việt Nam?', 'Có thể liên hệ lòng yêu nước, nhân ái, hiếu học, đoàn kết, ý chí vượt khó hoặc trách nhiệm. Dẫn một chi tiết từ video.'),
  essay('meaning', 'Những truyền thống đó có ý nghĩa thế nào đối với mỗi người và đất nước?', 'Liên hệ động lực rèn luyện, bản sắc dân tộc và sự gắn kết, phát triển của đất nước.')]),
 dict(title='Giải mã giá trị truyền thống', matching=True, intro='Kéo mỗi thẻ vào địa điểm tương ứng, hoặc dùng ô chọn trên thẻ. Cách ghép dưới đây theo sơ đồ trong phiếu; một giá trị có thể được thể hiện ở nhiều nơi trong thực tế.', fields=[
  *[field('match_'+str(i), value, 'match', options=PLACES, correct=[place], explanation='Theo sơ đồ trong phiếu: ' + value + ' → ' + PLACES[place] + '.') for i, (value, place) in enumerate(VALUES)],
  essay('common', 'Điểm chung của những giá trị trên là gì?', 'Đó là các giá trị tốt đẹp, góp phần làm nên truyền thống dân tộc và cần được trân trọng, tiếp nối.')]),
 dict(title='Em có tự hào?', intro='Chọn “Nên làm” hoặc “Không nên làm” cho từng hành vi.', fields=[
  *[field('behavior_'+str(i), label, 'select', options=['👍 Nên làm', '👎 Không nên làm'], correct=[answer], explanation=explanation) for i,(label,answer,explanation) in enumerate(BEHAVIORS)],
  essay('behavior_reason', 'Giải thích một lựa chọn của em.', 'Nêu hành vi em chọn, lý do và liên hệ với việc gìn giữ, phát huy truyền thống.')]),
 dict(title='Xử lí tình huống', intro='Sau khi xem video về di sản Hồ Chí Minh ở Huế, Minh nói: “Những địa điểm này chỉ có giá trị đối với người nghiên cứu lịch sử. Học sinh chúng mình không cần quan tâm nhiều.”', fields=[
  essay('advice', 'Nếu là bạn của Minh, em sẽ nói gì?', 'Trao đổi nhẹ nhàng: di sản giúp cả học sinh hiểu lịch sử, học các giá trị tốt đẹp và có động lực rèn luyện. Dẫn một ví dụ từ video.'),
  essay('student_actions', 'Học sinh có thể làm gì để thể hiện lòng tự hào về truyền thống dân tộc?', 'Đề xuất việc phù hợp như học tập, tìm hiểu lịch sử, giữ gìn di tích, giới thiệu thông tin đúng và tôn trọng văn hóa.')]),
 dict(title='Thử thách “Đại sứ truyền thống”', intro='Một người bạn ở tỉnh khác hỏi: “Tại sao những địa điểm gắn với Chủ tịch Hồ Chí Minh ở Huế lại có ý nghĩa đối với thế hệ trẻ ngày nay?” Hãy viết thông điệp 30–50 từ để trả lời.', fields=[
  essay('ambassador', 'Thông điệp của em (30–50 từ)', 'Nêu ít nhất một địa điểm, chỉ ra truyền thống được thể hiện, bày tỏ niềm tự hào và đề xuất thông điệp/hành động tiếp nối. Bộ đếm hỗ trợ độ dài, không tự chấm chất lượng nội dung.', min_words=30, max_words=50),
  field('rubric', 'Tự đối chiếu 4 tiêu chí: đánh dấu những tiêu chí bài viết của em đã đáp ứng', 'multi', required_count=4, options=['Nêu ít nhất một địa điểm/di sản Hồ Chí Minh ở Huế.', 'Chỉ ra một hoặc nhiều truyền thống dân tộc được thể hiện.', 'Thể hiện niềm tự hào, sự trân trọng.', 'Có thông điệp hoặc hành động giữ gìn và phát huy truyền thống dân tộc.'])]),
 dict(title='Cam kết hành động', intro='“Tự hào không chỉ bằng lời nói.” Chọn đúng 3 việc em có thể thực hiện ngay.', fields=[
  field('commitment', 'Ba việc em cam kết thực hiện', 'commit', options=['Chủ động tìm hiểu lịch sử và truyền thống quê hương.', 'Chăm chỉ học tập.', 'Giới thiệu những giá trị tốt đẹp của dân tộc tới bạn bè.', 'Giữ gìn các di tích lịch sử, văn hóa.', 'Tham gia hoạt động đền ơn đáp nghĩa.', 'Có thái độ tôn trọng sự đa dạng văn hóa.', 'Phê phán những hành vi làm tổn hại đến truyền thống dân tộc.', 'Việc khác (điền bên dưới).']),
  essay('other_action', 'Việc khác em cam kết', 'Nêu một việc cụ thể em có thể thực hiện.', show_when={'field': 'commitment', 'value': '7'}),
  essay('first_action', 'Điều em muốn thực hiện trước tiên: Tôi sẽ…', 'Nêu hành động cụ thể và thời điểm bắt đầu nếu có thể.'),
  essay('first_reason', 'Bởi vì…', 'Giải thích vì sao em chọn hành động đó và ý nghĩa của nó.')]),
]
