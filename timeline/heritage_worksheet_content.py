"""Grade 7 worksheet adapted from the supplied Word file; open answers are ungraded."""
from .worksheet_content import field

def essay(id, label, hint):
    return field(id, label, 'essay', hint=hint)

def select(id, label, options, answer, explanation):
    return field(id, label, 'select', options=options, correct=[answer], explanation=explanation)

TASKS = [
 dict(title='Khởi động – Em có nhận ra di sản?', intro='Quan sát hình ảnh, tư liệu trên trang bài học và trả lời.', fields=[
  essay('recognize','Những địa điểm, hiện vật hoặc không gian văn hóa nào có thể được xem là di sản văn hóa?', 'Có thể nêu di tích, hiện vật, không gian văn hóa được giới thiệu trong bài. Giải thích giá trị lịch sử hoặc văn hóa của ví dụ em chọn.'),
  essay('preserve_why','Vì sao những di sản đó cần được gìn giữ?', 'Liên hệ việc lưu giữ lịch sử, bản sắc văn hóa và giáo dục thế hệ sau.')]),
 dict(title='Khám phá khái niệm di sản văn hóa', intro='Hoàn thành sơ đồ bằng cách chọn nhóm từ phù hợp. Sau đó nêu ví dụ của em.', fields=[
  select('tangible','Di sản văn hóa vật thể là những…', ['sản phẩm vật chất có giá trị lịch sử, văn hóa, khoa học','giá trị tinh thần được lưu truyền qua các thế hệ'],0,'Vật thể là sản phẩm vật chất, ví dụ di tích lịch sử – văn hóa, danh lam thắng cảnh, hiện vật, cổ vật, bảo vật quốc gia.'),
  select('intangible','Di sản văn hóa phi vật thể là những…', ['sản phẩm vật chất có giá trị lịch sử, văn hóa, khoa học','giá trị tinh thần được lưu truyền qua các thế hệ'],1,'Phi vật thể gồm các giá trị tinh thần như tiếng nói, chữ viết, phong tục, tập quán, lễ hội, nghệ thuật và tri thức dân gian.'),
  essay('examples','Nêu một ví dụ vật thể và một ví dụ phi vật thể.', 'Ví dụ: một ngôi nhà di tích là vật thể; một loại hình nghệ thuật dân gian là phi vật thể.')]),
 dict(title='Khám phá di sản Hồ Chí Minh ở Huế', intro='Xem video “Chạm vào di sản: Dấu chân tuổi thơ Bác Hồ tại xứ Huế”. Chú ý không gian, hiện vật, thời gian và câu chuyện lịch sử.', fields=[
  essay('mai','112 Mai Thúc Loan: Điều em tìm hiểu được', 'Theo tư liệu trong phiếu, gia đình Bác Hồ sinh sống ở đây từ năm 1895 đến 1901. Nêu thêm câu chuyện hoặc chi tiết em nhớ từ video.'),
  essay('loom','Khung cửi: Điều em tìm hiểu được', 'Hiện vật gắn với câu chuyện gia đình, lao động và những giá trị được gìn giữ. Đối chiếu chi tiết với video.'),
  essay('wood','Bộ phản gỗ: Điều em tìm hiểu được', 'Liên hệ không gian sinh hoạt, câu chuyện gia đình, lòng hiếu thảo và truyền thống hiếu học theo tư liệu.'),
  essay('duong','Dương Nỗ: Điều em tìm hiểu được', 'Theo phiếu, Nguyễn Sinh Cung sống và học những chữ Hán đầu tiên ở Dương Nỗ trong khoảng 1898–1900.'),
  essay('river','Bến nước sông Phổ Lợi: Điều em tìm hiểu được', 'Chú ý mối liên hệ với không gian sống và văn hóa cộng đồng làng xã.'),
  essay('village','Đình làng, am bà: Điều em tìm hiểu được', 'Nêu vai trò của những địa điểm này trong không gian văn hóa Dương Nỗ theo video.')]),
 dict(title='Di sản không chỉ là một ngôi nhà', intro='112 Mai Thúc Loan: Ngôi nhà rường → Khung cửi, bộ phản gỗ → Câu chuyện gia đình → Tình cảm gia đình, lòng hiếu thảo, truyền thống hiếu học. Dương Nỗ: Ngôi nhà mái tranh, bến nước sông Phổ Lợi, am bà, đình làng → Không gian văn hóa.', fields=[
  essay('space_values','Giá trị nào được lưu giữ trong không gian văn hóa Dương Nỗ?', 'Có thể đề cập ký ức tuổi thơ, truyền thống hiếu học, đời sống và sự gắn kết của cộng đồng làng xã.'),
  select('space','Bảo tồn Dương Nỗ có nghĩa là gì?', ['Chỉ giữ một ngôi nhà và bỏ qua không gian xung quanh','Bảo vệ ngôi nhà cùng không gian văn hóa gắn với cộng đồng làng xã'],1,'Di sản bao gồm không gian văn hóa, các địa điểm, câu chuyện và sự gắn kết với cộng đồng, không chỉ riêng ngôi nhà.')]),
 dict(title='Vì sao phải bảo tồn di sản?', intro='Nối mỗi giá trị ở cột A với ý phù hợp ở cột B bằng cách chọn đáp án.', fields=[
  select('history','1. Giá trị lịch sử',['a. Góp phần giáo dục thế hệ trẻ','b. Giúp chúng ta hiểu về quá khứ','c. Góp phần giữ gìn bản sắc dân tộc','d. Góp phần quảng bá hình ảnh quê hương, đất nước'],1,'1 → b: Di sản giúp chúng ta hiểu về quá khứ.'),
  select('culture','2. Giá trị văn hóa',['a. Góp phần giáo dục thế hệ trẻ','b. Giúp chúng ta hiểu về quá khứ','c. Góp phần giữ gìn bản sắc dân tộc','d. Góp phần quảng bá hình ảnh quê hương, đất nước'],2,'2 → c: Di sản góp phần giữ gìn bản sắc dân tộc.'),
  select('education','3. Giá trị giáo dục',['a. Góp phần giáo dục thế hệ trẻ','b. Giúp chúng ta hiểu về quá khứ','c. Góp phần giữ gìn bản sắc dân tộc','d. Góp phần quảng bá hình ảnh quê hương, đất nước'],0,'3 → a: Di sản góp phần giáo dục thế hệ trẻ.'),
  select('tourism','4. Giá trị du lịch',['a. Góp phần giáo dục thế hệ trẻ','b. Giúp chúng ta hiểu về quá khứ','c. Góp phần giữ gìn bản sắc dân tộc','d. Góp phần quảng bá hình ảnh quê hương, đất nước'],3,'4 → d: Di sản góp phần quảng bá hình ảnh quê hương, đất nước.')]),
 dict(title='Quyền và nghĩa vụ', intro='Dựa vào nội dung bài học để trả lời. Trao đổi phần này với thầy cô; đây là câu hỏi tự luận, không chấm tự động.', fields=[
  essay('rights','Tổ chức, cá nhân có quyền gì?', 'Đối chiếu phần quyền trong bài học; có thể thảo luận việc tham quan, tìm hiểu, nghiên cứu và trân trọng giá trị di sản theo quy định.'),
  essay('duties','Tổ chức, cá nhân có nghĩa vụ gì?', 'Liên hệ trách nhiệm bảo vệ di sản, tuân thủ nội quy, không xâm hại và thông báo cho người có trách nhiệm khi phát hiện nguy cơ.'),
  essay('responsibility','Vì sao cần quy định trách nhiệm bảo vệ di sản?', 'Giải thích cách trách nhiệm chung giúp ngăn ngừa tổn hại, giữ gìn giá trị và truyền lại di sản cho thế hệ sau.')]),
 dict(title='Học sinh có thể làm gì?', intro='Chọn tất cả những hành động góp phần bảo tồn di sản.', fields=[
  field('actions','Những việc làm góp phần bảo tồn di sản', 'multi', options=['Tìm hiểu lịch sử của di sản.','Giữ gìn vệ sinh tại khu di tích.','Tuân thủ quy định khi tham quan.','Giới thiệu giá trị của di sản cho bạn bè.','Viết, vẽ lên tường di tích để lưu niệm.','Tự ý lấy hiện vật tại di tích.','Nhắc nhở bạn bè khi thấy hành vi làm ảnh hưởng đến di sản.'], correct=[0,1,2,3,6], explanation='Tìm hiểu, giữ vệ sinh, tuân thủ nội quy, giới thiệu và nhắc nhở bạn bè đều góp phần bảo tồn. Viết vẽ lên di tích hoặc tự ý lấy hiện vật gây tổn hại di sản.'),
  essay('practical','Chọn một hành động thiết thực nhất và giải thích.', 'Nêu một hành động phù hợp với khả năng của em, lý do và cách em sẽ thực hiện.')]),
 dict(title='Tình huống', intro='Trong chuyến tham quan di sản Hồ Chí Minh ở Huế, một bạn muốn sờ vào và di chuyển một hiện vật để chụp ảnh.', fields=[
  select('touch','a. Em có đồng ý với hành động của bạn không?', ['Có','Không'],1,'Không tự ý chạm hoặc di chuyển hiện vật. Hãy tuân thủ hướng dẫn của khu di tích để tránh gây hư hại.'),
  essay('touch_why','b. Vì sao?', 'Hiện vật có giá trị cần bảo vệ. Việc chạm, di chuyển tùy tiện có thể làm hỏng hiện vật hoặc vi phạm nội quy.'),
  essay('touch_advice','c. Em sẽ nói gì với bạn?', 'Nhắc bạn nhẹ nhàng dừng lại, giải thích lý do và đề nghị hỏi hướng dẫn viên về cách chụp ảnh phù hợp.')]),
 dict(title='Thông điệp của em', intro='Hoàn thành thông điệp bằng suy nghĩ và hành động cụ thể của em.', fields=[
  essay('message_understand','Em hiểu rằng bảo tồn di sản văn hóa là…', 'Nêu điều em hiểu về việc giữ gìn và phát huy các giá trị của di sản.'),
  essay('message_action','Vì vậy, em sẽ…', 'Chọn một hành động cụ thể mà em có thể bắt đầu thực hiện.')]),
 dict(title='Tự đánh giá', label='Tự đánh giá', intro='Chọn mức độ phù hợp với bản thân. Phần này không tính vào điểm kiến thức.', fields=[
  field('self_'+str(i),label,'select',options=['😊 Tốt','😐 Đạt','😟 Cần cố gắng']) for i,label in enumerate(['Em hiểu khái niệm di sản văn hóa','Em phân biệt được di sản vật thể và phi vật thể','Em biết một số di sản Hồ Chí Minh ở Huế','Em hiểu ý nghĩa của việc bảo tồn di sản','Em biết trách nhiệm của học sinh'])]),
]
