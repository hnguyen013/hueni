"""Content adapted from the supplied GDCD 6 worksheet. Open answers are not graded."""
def field(id, label, kind='text', **kwargs):
    return dict(id=id, label=label, kind=kind, **kwargs)

VALUES = ['Hiếu học', 'Cần cù lao động', 'Yêu thương, trách nhiệm với gia đình', 'Nếp sống đạo đức, nhân nghĩa']
TASKS = [
 dict(title='Khởi động – Nhận diện truyền thống', intro='Sau khi xem phần mở đầu của video bài học, chọn những truyền thống được gợi ra từ câu chuyện gia đình Chủ tịch Hồ Chí Minh tại Huế.', fields=[
  field('traditions', 'Chọn tất cả truyền thống tốt đẹp', 'multi', options=['Hiếu học','Cần cù lao động','Yêu thương, đùm bọc','Hiếu thảo','Giữ gìn nếp sống tốt đẹp','Thờ ơ với gia đình'], correct=[0,1,2,3,4], explanation='Hiếu học, cần cù, yêu thương, hiếu thảo và giữ gìn nếp sống tốt đẹp là những truyền thống đáng trân trọng. Thờ ơ với gia đình không phải truyền thống tốt đẹp.'),
  field('impression','Truyền thống nào để lại ấn tượng nhất? Vì sao?', 'essay', hint='Nêu một truyền thống, dẫn một chi tiết từ tư liệu và giải thích cảm nhận của em.')]),
 dict(title='Theo dấu chân Bác – Khám phá truyền thống', intro='Đọc chi tiết ở từng địa điểm và chọn hoặc điền giá trị phù hợp.', fields=[
  field('mai','112 Mai Thúc Loan: Cụ Nguyễn Sinh Sắc chuyên tâm học tập; bà Hoàng Thị Loan quay tơ, dệt vải, chăm lo gia đình; các con được dạy làm việc nhà.', 'multi', options=VALUES, correct=[0,1,2], explanation='Các chi tiết gợi truyền thống hiếu học, cần cù lao động và trách nhiệm, yêu thương gia đình.'),
  field('duong','Dương Nỗ: Nguyễn Sinh Cung theo cha học chữ; những bài học đầu tiên về chữ “Nhân”, chữ “Nghĩa”.', 'multi', options=VALUES, correct=[0,3], explanation='Học chữ thể hiện hiếu học; chữ Nhân, chữ Nghĩa gợi nếp sống đạo đức, nhân nghĩa.'),
  field('dongba','Trường Tiểu học Pháp – Việt Đông Ba: Nguyễn Sinh Cung ham học, học tốt và được thi vượt cấp. Điền tên truyền thống.', answers=['hiếu học','truyền thống hiếu học','ham học','chăm học','chăm chỉ học tập'], explanation='Đó là truyền thống hiếu học.'),
  field('quochoc','Trường Quốc Học Huế: Tiếp tục học tập, tiếp cận tri thức mới và trưởng thành về nhận thức. Điền tên truyền thống.', answers=['hiếu học','truyền thống hiếu học','ham học','chăm học','chăm chỉ học tập','tinh thần hiếu học'], explanation='Tiếp tục học tập và tiếp cận tri thức mới thể hiện tinh thần hiếu học.'),
  field('influence','Gia đình ảnh hưởng thế nào đến thói quen học tập, lao động và cách ứng xử của Nguyễn Sinh Cung?', 'essay', hint='Liên hệ tấm gương học tập của cha, sự cần cù của mẹ và cách gia đình dạy con làm việc, yêu thương nhau.'),
  field('why','Vì sao mỗi người cần biết và tự hào về truyền thống tốt đẹp của gia đình, dòng họ?', 'essay', hint='Có thể nêu: hiểu cội nguồn, có động lực rèn luyện, giữ gìn và phát huy những giá trị tốt đẹp.')]),
 dict(title='Ghép đúng – Hiểu sâu', intro='Chọn truyền thống hoặc giá trị phù hợp với mỗi chi tiết.', fields=[
  field('match1','Cụ Nguyễn Sinh Sắc chuyên tâm học tập; trực tiếp dạy chữ cho các con.', 'select',options=VALUES,correct=[0],explanation='Chi tiết thể hiện truyền thống hiếu học.'),
  field('match2','Bà Hoàng Thị Loan quay tơ, dệt vải, chăm lo gia đình.', 'select',options=VALUES,correct=[1],explanation='Chi tiết thể hiện sự cần cù lao động.'),
  field('match3','Các con được dạy làm việc nhà, yêu thương và đùm bọc nhau.', 'select',options=VALUES,correct=[2],explanation='Chi tiết thể hiện yêu thương và trách nhiệm với gia đình.'),
  field('match4','Bài học chữ “Nhân”, chữ “Nghĩa” ở Dương Nỗ.', 'select',options=VALUES,correct=[3],explanation='Nhân, Nghĩa gợi nếp sống đạo đức, nhân nghĩa.')]),
 dict(title='Em đồng tình hay không?', intro='Chọn một ý kiến cho từng nhận định rồi giải thích một lựa chọn của em.', fields=[
  field('agree1','Chỉ những gia đình nổi tiếng mới có truyền thống đáng tự hào.', 'select', options=['Đồng tình','Không đồng tình'],correct=[1],explanation='Mỗi gia đình đều có thể có truyền thống tốt đẹp, không phụ thuộc sự nổi tiếng.'),
  field('agree2','Chăm chỉ học tập là một cách tiếp nối truyền thống hiếu học của gia đình.', 'select',options=['Đồng tình','Không đồng tình'],correct=[0],explanation='Chăm chỉ học tập là hành động cụ thể phát huy truyền thống hiếu học.'),
  field('agree3','Tìm hiểu câu chuyện của ông bà, cha mẹ giúp em hiểu hơn về truyền thống gia đình.', 'select',options=['Đồng tình','Không đồng tình'],correct=[0],explanation='Những câu chuyện giúp em hiểu cội nguồn và các giá trị của gia đình.'),
  field('agree4','Giữ gìn truyền thống có nghĩa là phải làm mọi việc giống hệt thế hệ trước.', 'select',options=['Đồng tình','Không đồng tình'],correct=[1],explanation='Cần giữ giá trị tốt đẹp và vận dụng sáng tạo, phù hợp với cuộc sống hiện tại.'),
  field('agree_reason','Giải thích một lựa chọn của em.', 'essay',hint='Nêu nhận định em chọn và dùng một ví dụ cụ thể để giải thích.')]),
 dict(title='Xử lí tình huống', intro='Gia đình Minh có truyền thống hiếu học. Gần đây Minh cho rằng: “Thời nay chỉ cần biết sử dụng công nghệ, không cần cố gắng học tập như ông bà, cha mẹ trước đây.”', fields=[
  field('advice','Nếu là bạn của Minh, em sẽ khuyên bạn như thế nào?', 'essay',hint='Công nghệ là công cụ hỗ trợ, không thay thế việc học. Minh cần chăm chỉ học tập, biết chọn lọc thông tin và dùng công nghệ để phát huy truyền thống hiếu học. Em có thể đề xuất một việc làm cụ thể để giúp bạn.')]),
 dict(title='Cây truyền thống gia đình em', intro='Hoàn thành ba nhánh. Câu chuyện của mỗi gia đình đều đáng được lắng nghe.', fields=[
  field('tree_tradition','Truyền thống tốt đẹp của gia đình/dòng họ em', 'essay',hint='Ví dụ: hiếu học, cần cù, nhân ái, nghề truyền thống…'),
  field('tree_person','Người đã truyền cảm hứng cho em', 'essay',hint='Nêu một người và điều em học được từ người đó.'),
  field('tree_action','Việc em sẽ làm để giữ gìn và phát huy truyền thống', 'essay',hint='Nêu một việc cụ thể, phù hợp với khả năng của em.')]),
 dict(title='Cam kết hành động', intro='Chọn đúng 3 việc em có thể thực hiện. Đây là cam kết cá nhân, không tính vào điểm kiến thức.', fields=[
  field('commitment','Ba việc em cam kết thực hiện', 'commit',options=['Hỏi ông bà, cha mẹ về truyền thống gia đình, dòng họ.','Chăm chỉ học tập và rèn luyện.','Giúp đỡ, yêu thương các thành viên trong gia đình.','Trân trọng nghề nghiệp và những giá trị tốt đẹp của gia đình.','Giới thiệu một truyền thống tốt đẹp của gia đình với bạn bè.','Phê phán những hành vi làm ảnh hưởng xấu đến truyền thống gia đình, dòng họ.'])]),
]
