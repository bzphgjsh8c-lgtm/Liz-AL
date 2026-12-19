"""Choose the shortest justified method after the tutor has classified the question."""
from dataclasses import dataclass

# Suggested route, distinct cross-check, common failure.
ROUTES = {
    "logic": ("Lập bảng chân trị hoặc xét phần tử tùy ý", "Phủ định và tìm phản ví dụ", "Đảo chiều kéo theo"),
    "equation": ("Ghi miền gốc rồi biến đổi tương đương", "Thế từng nghiệm và kiểm tra tính đủ", "Mất nghiệm khi chia"),
    "parameter": ("Tách hệ số bằng 0 trước khi xét biệt thức", "Thử giá trị biên và đếm nghiệm từng miền", "Bỏ nhánh vô số nghiệm"),
    "sequence": ("Dùng hiệu hoặc tỉ số hai số hạng", "Tính ba số hạng đầu và kiểm tra truy hồi", "Quên q = 1 hoặc chỉ số đầu"),
    "trigonometry": ("Đưa về phương trình cơ bản, ghi chu kỳ", "Thế và đếm nghiệm trong một chu kỳ", "Lẫn độ với radian"),
    "function": ("Tìm miền và bảng biến thiên", "Đối chiếu giới hạn và giao điểm", "Nối đồ thị qua chỗ gián đoạn"),
    "quadratic": ("Hoàn thành bình phương", "So với đỉnh parabol và hai đầu miền", "Đỉnh nằm ngoài miền"),
    "optimization": ("Lập hàm mục tiêu, xét đạo hàm và biên", "Dùng chặn đại số hoặc đánh giá số độc lập", "Nhầm cực trị với GTLN"),
    "integral": ("Tìm nguyên hàm trên từng khoảng liên tục", "Lấy đạo hàm ngược, kiểm tra dấu và cận", "Quên đổi cận"),
    "geometry": ("Dựng hình phụ, dùng đồng dạng hoặc hệ thức lượng", "Chọn hệ trục và thế tọa độ", "Đọc độ dài từ hình phác"),
    "vector": ("Lập vectơ chỉ phương, pháp tuyến và tích vô hướng", "Kiểm tra khoảng cách bằng hình chiếu", "Không thể dùng vectơ 0 làm vectơ chỉ phương"),
    "probability": ("Xác định phép thử và đếm các kết quả đồng khả năng", "Liệt kê nếu nhỏ hoặc dùng biến cố đối", "Nhầm thứ tự và hoàn lại"),
    "bayes": ("Lập cây, nhân theo nhánh rồi cộng để tìm mẫu số", "Dựng bảng tần số giả định theo cùng tỉ lệ", "Đảo điều kiện"),
    "statistics": ("Nêu quy ước, sắp xếp hoặc lập tần số tích lũy", "So tổng tần số và công thức mômen", "Coi ước lượng ghép nhóm là số gốc"),
    "proof": ("Từ kết luận tìm bổ đề, viết lại theo chiều suy ra", "Tìm phản ví dụ và kiểm tra điều kiện đẳng thức", "Dùng điều cần chứng minh"),
    "growth": ("Lập trục thời gian và truy hồi theo từng kỳ", "Đối chiếu hai kỳ đầu và lãi suất 0", "Lệch thời điểm đóng tiền"),
}


@dataclass(frozen=True)
class Plan:
    method: str
    crosscheck: str
    trap: str
    presentation: str


def plan(topic, grade, form="written", *, advanced=False, missing=()):
    if missing:
        raise ValueError("Cần bổ sung: " + ", ".join(missing))
    if type(grade) is not int or not 6 <= grade <= 12 or topic not in ROUTES:
        raise ValueError("Kiểm tra lớp hoặc chọn chuyên đề đã hỗ trợ.")
    formats = {
        "written": "Nêu căn cứ mỗi bước và kết luận có điều kiện.",
        "mcq": "Suy ra trước, thử hoặc loại có lý do, kiểm tra chỉ một đáp án khớp.",
        "tf": "Kiểm tra từng ý độc lập, bác bỏ bằng phản ví dụ khi có thể.",
        "short": "Giữ kết quả chính xác, kiểm tra đơn vị rồi làm tròn một lần.",
    }
    if form not in formats:
        raise ValueError("Dạng đề chưa rõ.")
    method, check, trap = ROUTES[topic]
    if not advanced:
        if grade < 11 and topic in ("function", "optimization"):
            method, check = "Dùng biến đổi, so sánh hoặc đồ thị trong miền", "Thử điểm đặc biệt và xét các biên"
        if grade < 10 and topic == "geometry":
            check = "Dùng định lý khác và kiểm tra các độ dài khả dĩ"
        if grade < 10 and topic == "vector":
            method, check = "Tìm cách giải hình học tổng hợp", "Kiểm tra bằng hệ thức độ dài"
        if (grade < 12 and topic in ("integral", "bayes")) or (grade < 10 and topic == "trigonometry"):
            method = "Xác nhận kiến thức được phép dùng, giải thích từ định nghĩa. " + method
    return Plan(method, check, trap, formats[form])


def practice(topic, level):
    """Small, reproducible graduated exercises with checked answers, no learner data."""
    if type(level) is not int or not 1 <= level <= 3:
        raise ValueError("Chọn mức 1, 2 hoặc 3.")
    if topic == "equation":
        import sympy as s
        from .algebra import audit_roots
        x = s.Symbol("x", real=True)
        # Change what the learner has to reason about, not just the constants.
        prompt, hint, left, right, root = (
            ("√(x + 2) = x", "Xét dấu của x trước khi bình phương.", s.sqrt(x+2), x, 2),
            ("√(x + 1) = x − 1", "Xét x ≥ 1, sau đó thử lại hai nghiệm.", s.sqrt(x+1), x-1, 3),
            ("√(2x + 1) = √(x + 5)", "Tìm miền chung của hai căn rồi so sánh các biểu thức dưới căn.",
             s.sqrt(2*x+1), s.sqrt(x+5), 4),
        )[level-1]
        candidates = s.solve(left**2-right**2, x)
        report = audit_roots(left, right, x, candidates)
        if report.accepted != (root,) or report.unresolved:
            raise ArithmeticError("Kiểm tra lại nghiệm.")
        return f"Giải {prompt} trên ℝ.", hint, f"x = {root}"
    if topic == "probability":
        from .probability import Draw
        # Level 3 conditions on the first draw and uses the remaining population.
        prompt, hint, draw = (
            ("Có 3 bi đỏ và 3 bi trắng. Rút 2 bi.", "Xét một bi mỗi màu.", Draw(6, 3, 2, 1)),
            ("Có 3 bi đỏ và 4 bi trắng. Rút 3 bi.", "Chọn một bi đỏ và hai bi trắng.", Draw(7, 3, 3, 1)),
            ("Có 3 bi đỏ và 6 bi trắng. Biết lần đầu rút được bi trắng. Rút thêm 4 bi.",
             "Sau lượt đầu còn 8 bi, trong đó có 3 bi đỏ.", Draw(8, 3, 4, 1)),
        )[level-1]
        result = draw.exact()
        if result != draw.enumerate():
            raise ArithmeticError("Hai phép đếm không khớp.")
        return (f"Rút đều ngẫu nhiên, không hoàn lại. {prompt} Xác suất có đúng một bi đỏ trong số đã rút?",
                hint, str(result))
    if topic == "optimization":
        from .calculus import extrema
        import sympy as s
        x = s.Symbol("x", real=True)
        prompt, hint, area, end, best_x, best_area = (
            ("Tìm giá trị lớn nhất của A(x) = 20x − x² trên [0, 20].",
             "Đưa về hiệu của hằng số và một bình phương.", 20*x-x*x, 20, 10, 100),
            ("Dùng 80 m rào cho cả bốn cạnh hình chữ nhật. Tìm diện tích lớn nhất, gọi một cạnh là x mét.",
             "Tổng hai cạnh kề là 40 m.", x*(40-x), 40, 20, 400),
            ("Dùng 120 m rào cho ba cạnh vườn chữ nhật ven sông. Tìm diện tích lớn nhất, gọi cạnh vuông góc bờ sông là x mét.",
             "Hai cạnh bằng x, cạnh còn lại bằng 120 − 2x.", x*(120-2*x), 60, 30, 1800),
        )[level-1]
        result = extrema(area, x, 0, end)
        gap = s.factor(best_area-area)
        if result.maximum != best_area or gap.subs(x, best_x) != 0 or gap.is_nonnegative is not True:
            raise ArithmeticError("Hai cách tối ưu không khớp.")
        answer = f"{best_area}, khi x = {best_x}" if level == 1 else f"{best_area} m², khi x = {best_x} m"
        return prompt, hint, answer
    raise ValueError("Chọn equation, probability hoặc optimization.")
