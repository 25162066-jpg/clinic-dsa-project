<<<<<<< HEAD
# Clinic DSA Project

> Đồ án nhóm học phần **Cấu trúc Dữ liệu và Giải thuật (DASA230179)**\
> Chủ đề: Hệ thống quản lý hồ sơ, hàng đợi bệnh nhân và lịch hẹn phòng
> khám.

## 1. Giới thiệu

`clinic-dsa-project` là một chương trình mô phỏng lõi quản lý dữ liệu và
hỗ trợ quyết định vận hành cho phòng khám. Hệ thống quản lý hồ sơ bệnh
nhân, hỗ trợ tra cứu, tổ chức hàng đợi khám, tìm kiếm tên và kiểm tra
xung đột lịch hẹn.

Mục tiêu của đồ án không chỉ là xây dựng chương trình chạy được, mà còn
là: - Mô hình hóa yêu cầu nghiệp vụ và các thao tác thường xuyên (access
patterns). - So sánh các phương án tổ chức dữ liệu theo quy trình Q1--Q4
của Chương 16. - Tự cài đặt tối thiểu hai cấu trúc dữ liệu thực sự trọng
tâm trong thiết kế. - Kiểm thử tính đúng đắn và đo hiệu năng trên dữ
liệu đủ lớn. - Giải thích được các quyết định thiết kế và những đánh đổi
của nhóm.

## 2. Yêu cầu chức năng

### 2.1. Hai yêu cầu bắt buộc

  -----------------------------------------------------------------------
  Mã                      Yêu cầu                 Mô tả
  ----------------------- ----------------------- -----------------------
  MC1                     Tra cứu chính xác ở quy Lấy đúng một hồ sơ bệnh
                          mô lớn                  nhân theo trường định
                                                  danh quan trọng, tin
                                                  cậy khi số lượng hồ sơ
                                                  tăng.

  MC2                     Truy xuất theo mức độ   Lấy bệnh nhân cần được
                          ưu tiên                 ưu tiên xử lý theo mức
                                                  độ khẩn cấp (triage).
                                                  Nếu cùng mức độ, dùng
                                                  thời điểm tiếp nhận làm
                                                  tiêu chí phụ.
  -----------------------------------------------------------------------

### 2.2. Yêu cầu do nhóm lựa chọn

  -----------------------------------------------------------------------
  Mã                      Yêu cầu                 Mô tả
  ----------------------- ----------------------- -----------------------
  YC1                     Quản lý thứ tự chờ khám Duy trì thứ tự đến
                          FIFO                    trước -- phục vụ trước
                                                  cho danh sách chờ
                                                  chung. Đây là chính
                                                  sách FIFO nghiêm ngặt
                                                  trên toàn bộ danh sách,
                                                  không tự động vượt hàng
                                                  chỉ vì bệnh nhân đến
                                                  sau có mức ưu tiên cao
                                                  hơn.

  YC2                     Tìm kiếm tên theo tiền  Khi nhân viên nhập phần
                          tố                      đầu tên, hệ thống gợi ý
                                                  các hồ sơ có tên khớp
                                                  tiền tố; kết quả cần có
                                                  giới hạn số lượng và
                                                  quy tắc sắp xếp rõ
                                                  ràng.

  YC3                     Phát hiện lịch hẹn      Khi tạo hoặc cập nhật
                          chồng lấn               lịch hẹn, hệ thống cảnh
                                                  báo và từ chối xác nhận
                                                  nếu cùng một bác sĩ đã
                                                  có lịch khác chồng lấn
                                                  thời gian. Hai lịch nối
                                                  tiếp nhau tại cùng mốc
                                                  kết thúc/bắt đầu không
                                                  được xem là chồng lấn.
  -----------------------------------------------------------------------

**Quy ước YC3:** mỗi lịch có `doctor_id`, `patient_id`, `start_time`,
`end_time` và trạng thái. Hai khoảng `[start, end)` chồng lấn khi
`new_start < existing_end` và `existing_start < new_end`. Chỉ so sánh
lịch đang có hiệu lực của cùng bác sĩ. Nhóm cần thống nhất thêm múi giờ,
thời lượng tối thiểu và cách xử lý lịch đã hủy.

> Các yêu cầu trên là đặc tả làm việc của nhóm. Trước khi chốt báo cáo
> Design, nhóm cần kiểm tra lại tính phù hợp với đề và xác nhận với
> giảng viên nếu cần.

## 3. Cặp yêu cầu xung đột và cách xử lý

### 3.1. Cặp xung đột: MC2 và YC1

-   **MC2:** bệnh nhân có mức độ khẩn cấp cao hơn phải được lấy ra phục
    vụ trước.
-   **YC1:** bệnh nhân đến trước phải được phục vụ trước trên toàn bộ
    danh sách chờ.

=======
Clinic DSA Project
Đồ án nhóm học phần Cấu trúc Dữ liệu và Giải thuật (DASA230179)
Chủ đề: Hệ thống quản lý hồ sơ, hàng đợi bệnh nhân và lịch hẹn phòng
khám.

1. Giới thiệu
clinic-dsa-project là một chương trình mô phỏng lõi quản lý dữ liệu và
hỗ trợ quyết định vận hành cho phòng khám. Hệ thống quản lý hồ sơ bệnh
nhân, hỗ trợ tra cứu, tổ chức hàng đợi khám, tìm kiếm tên và kiểm tra
xung đột lịch hẹn.

Mục tiêu của đồ án không chỉ là xây dựng chương trình chạy được, mà còn
là: - Mô hình hóa yêu cầu nghiệp vụ và các thao tác thường xuyên (access
patterns). - So sánh các phương án tổ chức dữ liệu theo quy trình Q1--Q4
của Chương 16. - Tự cài đặt tối thiểu hai cấu trúc dữ liệu thực sự trọng
tâm trong thiết kế. - Kiểm thử tính đúng đắn và đo hiệu năng trên dữ
liệu đủ lớn. - Giải thích được các quyết định thiết kế và những đánh đổi
của nhóm.
2. Yêu cầu chức năng
2.1. Hai yêu cầu bắt buộc
  Mã                      Yêu cầu                 Mô tả
  MC1                     Tra cứu chính xác ở quy Lấy đúng một hồ sơ bệnh
mô lớn                  nhân theo trường định
danh quan trọng, tin
cậy khi số lượng hồ sơ
tăng.
MC2                     Truy xuất theo mức độ   Lấy bệnh nhân cần được
ưu tiên                 ưu tiên xử lý theo mức
độ khẩn cấp (triage).
Nếu cùng mức độ, dùng
thời điểm tiếp nhận làm
tiêu chí phụ.
2.2. Yêu cầu do nhóm lựa chọn
  Mã                      Yêu cầu                 Mô tả
  YC1                     Quản lý thứ tự chờ khám Duy trì thứ tự đến
FIFO                    trước -- phục vụ trước
cho danh sách chờ
chung. Đây là chính
sách FIFO nghiêm ngặt
trên toàn bộ danh sách,
không tự động vượt hàng
chỉ vì bệnh nhân đến
sau có mức ưu tiên cao
hơn.

  YC2                     Tìm kiếm tên theo tiền  Khi nhân viên nhập phần
tố                      đầu tên, hệ thống gợi ý
các hồ sơ có tên khớp
tiền tố; kết quả cần có
giới hạn số lượng và
quy tắc sắp xếp rõ
ràng.
YC3                     Phát hiện lịch hẹn      Khi tạo hoặc cập nhật
chồng lấn               lịch hẹn, hệ thống cảnh
báo và từ chối xác nhận
nếu cùng một bác sĩ đã
có lịch khác chồng lấn
thời gian. Hai lịch nối
tiếp nhau tại cùng mốc
kết thúc/bắt đầu không
được xem là chồng lấn.
Quy ước YC3: mỗi lịch có doctor_id, patient_id, start_time,
end_time và trạng thái. Hai khoảng [start, end) chồng lấn khi
new_start < existing_end và existing_start < new_end. Chỉ so sánh
lịch đang có hiệu lực của cùng bác sĩ. Nhóm cần thống nhất thêm múi giờ,
thời lượng tối thiểu và cách xử lý lịch đã hủy.
Các yêu cầu trên là đặc tả làm việc của nhóm. Trước khi chốt báo cáo
Design, nhóm cần kiểm tra lại tính phù hợp với đề và xác nhận với
giảng viên nếu cần.

3. Cặp yêu cầu xung đột và cách xử lý
3.1. Cặp xung đột: MC2 và YC1
- MC2: bệnh nhân có mức độ khẩn cấp cao hơn phải được lấy ra phục
  vụ trước.
- YC1: bệnh nhân đến trước phải được phục vụ trước trên toàn bộ
  danh sách chờ.
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
Ví dụ: bệnh nhân A đến lúc 08:00 ở mức thông thường; bệnh nhân B đến lúc
08:10 nhưng được nhân viên y tế phân loại khẩn cấp. YC1 yêu cầu A trước,
trong khi MC2 yêu cầu B trước. Hai chính sách tạo ra thứ tự khác nhau
cho cùng một tập bệnh nhân.
<<<<<<< HEAD

### 3.2. Vì sao đây là xung đột thực chất?

Đây trước hết là **xung đột chính sách phục vụ**, không chỉ là khác biệt
=======
3.2. Vì sao đây là xung đột thực chất?
Đây trước hết là xung đột chính sách phục vụ, không chỉ là khác biệt
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
tên cấu trúc dữ liệu. Nếu YC1 được hiểu là FIFO nghiêm ngặt cho toàn bộ
danh sách thì không thể đồng thời bảo đảm MC2 trong tình huống có bệnh
nhân khẩn cấp đến sau. Hệ thống phải chọn ưu tiên an toàn cấp cứu hay
giữ thứ tự đến tuyệt đối.

<<<<<<< HEAD
Lưu ý quan trọng khi bảo vệ: nếu YC1 chỉ yêu cầu FIFO *trong nhóm bệnh
nhân thông thường*, còn MC2 ưu tiên nhóm khẩn cấp, một Priority Queue
dùng khóa ghép `(mức độ khẩn cấp, thời điểm đến)` có thể đáp ứng cả hai
quy tắc. Khi đó cặp yêu cầu có thể bị đánh giá là chưa đủ xung đột. Vì
vậy, nhóm phải giữ YC1 là FIFO toàn cục nếu muốn bảo vệ cặp MC2--YC1 như
một xung đột thực sự, và phải công khai đánh đổi khi giải quyết.

### 3.3. Phương án giải quyết: composition có đánh đổi được công bố

=======
Lưu ý quan trọng khi bảo vệ: nếu YC1 chỉ yêu cầu FIFO trong nhóm bệnh
nhân thông thường, còn MC2 ưu tiên nhóm khẩn cấp, một Priority Queue
dùng khóa ghép (mức độ khẩn cấp, thời điểm đến) có thể đáp ứng cả hai
quy tắc. Khi đó cặp yêu cầu có thể bị đánh giá là chưa đủ xung đột. Vì
vậy, nhóm phải giữ YC1 là FIFO toàn cục nếu muốn bảo vệ cặp MC2--YC1 như
một xung đột thực sự, và phải công khai đánh đổi khi giải quyết.
3.3. Phương án giải quyết: composition có đánh đổi được công bố
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
Nhóm đề xuất tách thành hai luồng: 1. Luồng bệnh nhân thông thường: giữ
FIFO. 2. Luồng bệnh nhân khẩn cấp: chọn theo mức độ khẩn cấp; nếu cùng
mức độ thì ưu tiên người đến trước.

Bộ điều phối kiểm tra luồng khẩn cấp trước; nếu luồng này rỗng thì lấy
người đầu luồng thông thường. Khi bệnh nhân đang chờ chuyển sang khẩn
cấp, hệ thống chuyển bệnh nhân sang luồng ưu tiên và bảo đảm không xuất
hiện bản ghi đang chờ ở cả hai luồng.

<<<<<<< HEAD
**Đánh đổi được chấp nhận:** FIFO toàn cục bị nới lỏng khi có bệnh nhân
=======
Đánh đổi được chấp nhận: FIFO toàn cục bị nới lỏng khi có bệnh nhân
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
khẩn cấp; FIFO vẫn được giữ trong luồng thông thường, và thứ tự đến được
dùng làm tiêu chí phụ trong cùng mức khẩn cấp. Quy tắc phân loại triage
do nhân viên y tế có thẩm quyền quyết định; phần mềm chỉ lưu và áp dụng
mức ưu tiên, không tự chẩn đoán.
<<<<<<< HEAD

### 3.4. Các tình huống cần kiểm thử

-   Bệnh nhân thông thường đến trước, bệnh nhân khẩn cấp đến sau.
-   Nhiều bệnh nhân cùng mức khẩn cấp: kiểm tra thứ tự đến.
-   Luồng khẩn cấp rỗng: lấy đúng đầu FIFO thông thường.
-   Bệnh nhân chuyển từ thông thường sang khẩn cấp.
-   Bệnh nhân hoàn tất/hủy lượt khám: không còn xuất hiện trong hàng
    đợi.
-   Không để một bệnh nhân tồn tại đồng thời trong hai luồng.

## 4. Phân tích DSA: thực hiện trước khi chốt cấu trúc

Đề yêu cầu nhóm áp dụng Q1--Q4 cho **từng yêu cầu**, gồm MC1, MC2, YC1,
YC2 và YC3. Không chọn cấu trúc chỉ vì tên file hoặc vì đã quen dùng.

Với mỗi yêu cầu, nhóm cần ghi: - **Q1 -- Operations:** thao tác nào xảy
ra, tần suất tương đối, thao tác nào chiếm ưu thế? - **Q2 --
Candidates:** những cấu trúc đã học nào có thể đáp ứng? Nêu ít nhất hai
phương án thực sự khác nhau khi phù hợp. - **Q3 -- Comparison:** so sánh
chi phí thời gian, bộ nhớ, cập nhật, truy xuất và các trường hợp suy
giảm. - **Q4 -- Decision:** chọn phương án nào, vì sao; phương án bị
=======
3.4. Các tình huống cần kiểm thử
- Bệnh nhân thông thường đến trước, bệnh nhân khẩn cấp đến sau.
- Nhiều bệnh nhân cùng mức khẩn cấp: kiểm tra thứ tự đến.
- Luồng khẩn cấp rỗng: lấy đúng đầu FIFO thông thường.
- Bệnh nhân chuyển từ thông thường sang khẩn cấp.
- Bệnh nhân hoàn tất/hủy lượt khám: không còn xuất hiện trong hàng
  đợi.
- Không để một bệnh nhân tồn tại đồng thời trong hai luồng.
4. Phân tích DSA: thực hiện trước khi chốt cấu trúc
Đề yêu cầu nhóm áp dụng Q1--Q4 cho từng yêu cầu, gồm MC1, MC2, YC1,
YC2 và YC3. Không chọn cấu trúc chỉ vì tên file hoặc vì đã quen dùng.

Với mỗi yêu cầu, nhóm cần ghi: - Q1 -- Operations: thao tác nào xảy
ra, tần suất tương đối, thao tác nào chiếm ưu thế? - Q2 --
Candidates: những cấu trúc đã học nào có thể đáp ứng? Nêu ít nhất hai
phương án thực sự khác nhau khi phù hợp. - Q3 -- Comparison: so sánh
chi phí thời gian, bộ nhớ, cập nhật, truy xuất và các trường hợp suy
giảm. - Q4 -- Decision: chọn phương án nào, vì sao; phương án bị
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
loại và điều kiện khiến quyết định có thể thay đổi.

Không coi tên cấu trúc trong source code là bằng chứng cho quyết định
thiết kế. Hai cấu trúc tự cài đặt phải là thành phần trung tâm được dẫn
ra từ phân tích.
<<<<<<< HEAD

## 5. Kiến trúc 3 tầng

``` text
=======
5. Kiến trúc 3 tầng
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
clinic-dsa-project/
├── core/                  # DSA Core: mô hình, cấu trúc dữ liệu, xử lý nghiệp vụ
├── persistence/            # Chỉ nạp (load) và lưu (save) dữ liệu
├── presentation/           # CLI: nhận input và hiển thị output
├── tests/                  # Unit test, integration test, benchmark
├── docs/                   # Yêu cầu, thiết kế, benchmark, AI audit
├── data/                   # Dữ liệu giả lập cục bộ (không commit dữ liệu lớn)
├── .gitignore
├── README.md
├── requirements.txt
└── main.py
<<<<<<< HEAD
```

### Ranh giới trách nhiệm

-   **Presentation:** nhận lệnh, kiểm tra định dạng input cơ bản, gọi
    API của Core và hiển thị kết quả; không chứa logic DSA.
-   **DSA Core:** quản lý cấu trúc dữ liệu tự cài đặt, xử lý
    MC1/MC2/YC1/YC2/YC3 và trả kết quả cho Presentation.
-   **Persistence:** chỉ đọc/ghi CSV hoặc JSON khi khởi động, lưu dữ
    liệu khi cần; không thực hiện truy vấn nghiệp vụ thay Core, không
    dùng `ORDER BY`/index của cơ sở dữ liệu để thay phần DSA cần tự cài
    đặt.

## 6. Cấu trúc repository và quyền sở hữu

Các file cụ thể có thể thay đổi sau khi hoàn tất Q1--Q4. Bảng dưới đây
là phân công trách nhiệm hiện tại, không phải kết luận trước về cấu trúc
dữ liệu cuối cùng.

  --------------------------------------------------------------------------------------
  Thành viên              Phạm vi sở hữu          File chính dự kiến
  ----------------------- ----------------------- --------------------------------------
  Khoa (nhóm trưởng)      MC2, điều phối tích hợp `core/clinic_engine.py` và module MC2
                          Core                    được thống nhất sau Design

  Nhật                    MC1, nạp/lưu dữ liệu    `core/` module tra cứu;
                                                  `persistence/storage.py`;
                                                  `persistence/mock_data_generator.py`

  Đạt                     YC1, benchmark          `core/` module hàng đợi;
                                                  `tests/benchmark.py`

  Đăng                    YC2, kiểm thử và AI     `core/` module tìm kiếm tiền tố;
                          audit                   `tests/test_core.py`;
                                                  `docs/ai_audit.md`

  Nghĩa                   YC3, CLI và tích hợp    `core/` module lịch hẹn;
                          luồng người dùng        `presentation/cli.py`
  --------------------------------------------------------------------------------------

Mỗi thành viên cần commit bằng tài khoản GitHub cá nhân, dùng commit
message mô tả thay đổi, review code chéo và ghi rõ phần việc đã hoàn
thành. Không dùng một tài khoản để commit thay toàn bộ thành viên.

## 7. Kiểm thử và benchmark

### 7.1. Kiểm thử

-   Unit test cho từng cấu trúc dữ liệu tự cài đặt.
-   Test đúng/sai cho từng yêu cầu và các edge case.
-   Integration test qua `clinic_engine.py`.
-   Test persistence chỉ load/save, không xử lý truy vấn.
-   Ghi lại lỗi đã gặp, nguyên nhân, cách sửa và test hồi quy.

### 7.2. Benchmark

Theo mặc định của đề: - Tối thiểu 10.000 bản ghi giả lập. - Đo ít nhất
hai quy mô cách nhau ít nhất một bậc độ lớn, ví dụ 10.000 và 100.000. -
So sánh với phương án naive/linear scan khi phù hợp. - Ghi rõ môi trường
chạy, cách sinh dữ liệu, số lần chạy, đơn vị đo và cách tổng hợp kết
quả. - Không ghi số liệu dự kiến như kết quả thật; chỉ đưa số liệu đã
chạy và lưu lại.

## 8. Tài liệu và sản phẩm bàn giao

Nhóm cần theo dõi các sản phẩm D1--D9 theo đúng mô tả trong đề. Tối
thiểu repository nên có: - `docs/requirements.md`: lĩnh vực, MC1/MC2,
YC1--YC3, input/output/ràng buộc và edge cases. - `docs/design.md`: bảng
Q1--Q4 cho mọi yêu cầu, cặp xung đột, phương án được chọn và phương án
bị loại. - `docs/architecture.md`: sơ đồ và ranh giới 3 tầng. -
`docs/benchmark_results.md`: số liệu đo thật và diễn giải. -
`docs/ai_audit.md`: công bố cách dùng AI, nội dung đã kiểm chứng/chỉnh
sửa. - `README.md`: hướng dẫn cài đặt, chạy, test và mô tả dự án.

## 9. Cách chạy

Yêu cầu Python và thư viện cần thiết sẽ được chốt trong
`requirements.txt`.

``` bash
# Tạo môi trường ảo (khuyến nghị)
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# Cài thư viện nếu requirements.txt đã được cập nhật
pip install -r requirements.txt

# Chạy chương trình
python main.py

# Chạy test
python -m unittest discover -s tests
```

Nếu nhóm dùng framework test hoặc lệnh chạy khác, cập nhật phần này theo
đúng cấu hình thực tế; không để README hướng dẫn lệnh chưa được kiểm
chứng.

## 10. Quy trình làm việc GitHub

1.  Mỗi thành viên làm việc trên branch riêng hoặc branch tính năng được
    nhóm thống nhất.
2.  Commit nhỏ, thường xuyên; mỗi commit tập trung một thay đổi.
3.  Trước khi merge, chạy test liên quan và nhờ ít nhất một thành viên
    review.
4.  Không commit `.venv/`, `__pycache__/`, file `.pyc`, secrets, dữ liệu
    lớn hoặc kết quả benchmark chưa xác minh.
5.  Đồng bộ branch thường xuyên để giảm xung đột khi tích hợp.

Ví dụ commit message:

``` text
=======
Ranh giới trách nhiệm
- Presentation: nhận lệnh, kiểm tra định dạng input cơ bản, gọi
  API của Core và hiển thị kết quả; không chứa logic DSA.
- DSA Core: quản lý cấu trúc dữ liệu tự cài đặt, xử lý
  MC1/MC2/YC1/YC2/YC3 và trả kết quả cho Presentation.
- Persistence: chỉ đọc/ghi CSV hoặc JSON khi khởi động, lưu dữ
  liệu khi cần; không thực hiện truy vấn nghiệp vụ thay Core, không
  dùng ORDER BY/index của cơ sở dữ liệu để thay phần DSA cần tự cài
  đặt.
6. Cấu trúc repository và quyền sở hữu
Các file cụ thể có thể thay đổi sau khi hoàn tất Q1--Q4. Bảng dưới đây
là phân công trách nhiệm hiện tại, không phải kết luận trước về cấu trúc
dữ liệu cuối cùng.
  Thành viên              Phạm vi sở hữu          File chính dự kiến
  Khoa (nhóm trưởng)      MC2, điều phối tích hợp core/clinic_engine.py và module MC2
Core                    được thống nhất sau Design

  Nhật                    MC1, nạp/lưu dữ liệu    core/ module tra cứu;
persistence/storage.py;
persistence/mock_data_generator.py

  Đạt                     YC1, benchmark          core/ module hàng đợi;
tests/benchmark.py

  Đăng                    YC2, kiểm thử và AI     core/ module tìm kiếm tiền tố;
audit                   tests/test_core.py;
docs/ai_audit.md
Nghĩa                   YC3, CLI và tích hợp    core/ module lịch hẹn;
luồng người dùng        presentation/cli.py
Mỗi thành viên cần commit bằng tài khoản GitHub cá nhân, dùng commit
message mô tả thay đổi, review code chéo và ghi rõ phần việc đã hoàn
thành. Không dùng một tài khoản để commit thay toàn bộ thành viên.
7. Kiểm thử và benchmark
7.1. Kiểm thử
- Unit test cho từng cấu trúc dữ liệu tự cài đặt.
- Test đúng/sai cho từng yêu cầu và các edge case.
- Integration test qua clinic_engine.py.
- Test persistence chỉ load/save, không xử lý truy vấn.
- Ghi lại lỗi đã gặp, nguyên nhân, cách sửa và test hồi quy.
7.2. Benchmark
Theo mặc định của đề: - Tối thiểu 10.000 bản ghi giả lập. - Đo ít nhất
hai quy mô cách nhau ít nhất một bậc độ lớn, ví dụ 10.000 và 100.000. -
So sánh với phương án naive/linear scan khi phù hợp. - Ghi rõ môi trường
chạy, cách sinh dữ liệu, số lần chạy, đơn vị đo và cách tổng hợp kết
quả. - Không ghi số liệu dự kiến như kết quả thật; chỉ đưa số liệu đã
chạy và lưu lại.
8. Tài liệu và sản phẩm bàn giao
Nhóm cần theo dõi các sản phẩm D1--D9 theo đúng mô tả trong đề. Tối
thiểu repository nên có: - docs/requirements.md: lĩnh vực, MC1/MC2,
YC1--YC3, input/output/ràng buộc và edge cases. - docs/design.md: bảng
Q1--Q4 cho mọi yêu cầu, cặp xung đột, phương án được chọn và phương án
bị loại. - docs/architecture.md: sơ đồ và ranh giới 3 tầng. -
docs/benchmark_results.md: số liệu đo thật và diễn giải. -
docs/ai_audit.md: công bố cách dùng AI, nội dung đã kiểm chứng/chỉnh
sửa. - README.md: hướng dẫn cài đặt, chạy, test và mô tả dự án.
9. Cách chạy
Yêu cầu Python và thư viện cần thiết sẽ được chốt trong
requirements.txt.
# Tạo môi trường ảo (khuyến nghị)
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# Cài thư viện nếu requirements.txt đã được cập nhật
pip install -r requirements.txt

# Chạy chương trình
python main.py

# Chạy test
python -m unittest discover -s tests
Nếu nhóm dùng framework test hoặc lệnh chạy khác, cập nhật phần này theo
đúng cấu hình thực tế; không để README hướng dẫn lệnh chưa được kiểm
chứng.
10. Quy trình làm việc GitHub
1. Mỗi thành viên làm việc trên branch riêng hoặc branch tính năng được
   nhóm thống nhất.
2. Commit nhỏ, thường xuyên; mỗi commit tập trung một thay đổi.
3. Trước khi merge, chạy test liên quan và nhờ ít nhất một thành viên
   review.
4. Không commit .venv/, __pycache__/, file .pyc, secrets, dữ liệu
   lớn hoặc kết quả benchmark chưa xác minh.
5. Đồng bộ branch thường xuyên để giảm xung đột khi tích hợp.
Ví dụ commit message:
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
feat(core): add patient triage operation
feat(persistence): implement CSV loading and saving
test: cover queue transition edge cases
docs: document Q1-Q4 design rationale
<<<<<<< HEAD
```

## 11. Phạm vi và giới hạn

-   Dữ liệu là dữ liệu giả lập; không đưa thông tin sức khỏe hoặc định
    danh thật của bệnh nhân lên repository công khai.
-   Hệ thống phục vụ mục đích học tập, không thay thế quyết định chuyên
    môn y tế.
-   Không triển khai các nội dung ngoài phạm vi Chương 1--16 nếu chưa
    được giảng viên cho phép.
-   Không dùng thư viện có sẵn để thay thế cấu trúc dữ liệu mà nhóm phải
    tự cài đặt.

## 12. Nhóm thực hiện

  Thành viên   Vai trò
  ------------ --------------------------------
  Khoa         Nhóm trưởng -- MC2 và tích hợp
  Nhật         MC1 và Persistence
  Đạt          YC1 và Benchmark
  Đăng         YC2, Testing và AI audit
  Nghĩa        YC3 và Presentation/CLI

------------------------------------------------------------------------

*README này là tài liệu làm việc của nhóm và cần được cập nhật theo code
thực tế, kết quả Q1--Q4, benchmark đã chạy và phản hồi của giảng viên.*
=======
11. Phạm vi và giới hạn
- Dữ liệu là dữ liệu giả lập; không đưa thông tin sức khỏe hoặc định
  danh thật của bệnh nhân lên repository công khai.
- Hệ thống phục vụ mục đích học tập, không thay thế quyết định chuyên
  môn y tế.
- Không triển khai các nội dung ngoài phạm vi Chương 1--16 nếu chưa
  được giảng viên cho phép.
- Không dùng thư viện có sẵn để thay thế cấu trúc dữ liệu mà nhóm phải
  tự cài đặt.
12. Nhóm thực hiện
  Thành viên   Vai trò
  Khoa         Nhóm trưởng -- MC2 và tích hợp
Nhật         MC1 và Persistence
Đạt          YC1 và Benchmark
Đăng         YC2, Testing và AI audit
Nghĩa        YC3 và Presentation/CLI hoan thien sift_up va sift_down`).
>>>>>>> e58e3a18308e6bc0b23842ce04124e4993bdf070
