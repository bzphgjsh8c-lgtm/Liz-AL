# Kiểm thử và khôi phục

Giữ các bài thử cạnh mã gốc để đường dẫn tài nguyên và môi trường tiếp tục hoạt động. Chạy từ gốc sau khi [chuẩn bị công cụ](../tools/README.md).

| Bộ | Lệnh |
|---|---|
| [Toán](../mathkit/tests) | npm run math:test |
| [Studio](../studio) | bash studio/python.sh -m pytest -q studio/test_*.py |
| [Web](../studio/web/scenes.test.mjs) | npm --prefix studio/web run unit |
| [Cấu hình và skill](../scripts/skills-check.mjs) | npm run check |
| [Phim gốc](../scripts/verify.mjs) | npm run verify |
| [Sau cơn mưa](../studio/rain/verify.py) | npm run rain:verify |
| [Phim Studio](../studio/verify_film.py) | npm run studio:verify |
| [Vision](../vision/verify.py) | bash vision/python.sh vision/verify.py |
| [Danh mục](../tools/inventory.py) | python3 tools/inventory.py --check |

Kiểm tra phụ thuộc bằng uv pip check --python với đường dẫn bin/python của từng môi trường. Dùng npm ls --depth=0 ở gốc và studio/web. Bài thử xuất bản Studio ghi lại tệp trong out/studio/print. Dùng bản sao khi cần bảo toàn sản phẩm gốc.

Trước đồng bộ, lưu bản ổn định bằng python3 scripts/updates.py backup math-verification trên checkout sạch. Bundle chứa lịch sử đi đến HEAD của toàn kho. [Các bước phục hồi](../mathkit/README.md#sao-lưu-và-khôi-phục) dùng thư mục mới. Để hoàn tác một lần đồng bộ đã công bố, dùng git revert với đúng mã commit trên nhánh riêng, kiểm thử và duyệt trước khi nhập lại. Không đẩy toàn bộ nhánh cục bộ.

## Năm nhóm chính

Chạy `python3 tests/test_groups.py` từ gốc để kiểm tra nhóm, môn, đường dẫn, dẫn chứng và phép tính trong bài tự soạn. Các phép thử này không đánh giá chất lượng toàn bài văn, hiệu lực pháp luật hoặc khả năng chẩn đoán mã độc. Dùng `npm run check` để kiểm tra thêm metadata skill và tệp khóa Remotion.
