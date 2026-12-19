"""Check manually transcribed exam items. No expression evaluation or grade inference."""
from collections.abc import Iterable, Mapping
from decimal import Decimal
from fractions import Fraction
import re

Number = str | int | Decimal | Fraction


def require_data(data: Mapping, *fields: str) -> None:
    """Reject unknown values before calculation. Zero and False are meaningful."""
    missing = [k for k in fields if data.get(k) is None
               or (isinstance(data[k], str) and not data[k].strip())]
    if missing:
        raise ValueError("Thiếu dữ kiện: " + ", ".join(missing))


def _ids(labels: Iterable[str]) -> list[str]:
    if isinstance(labels, (str, set, frozenset)):
        raise ValueError("Cần danh sách mã câu hoặc nhãn có thứ tự.")
    items = list(labels)
    if not items or any(not isinstance(x, str) or not x.strip() for x in items):
        raise ValueError("Thiếu mã câu hoặc nhãn.")
    if len(set(items)) != len(items):
        raise ValueError("Trùng mã câu hoặc nhãn.")
    return items


def check_order(expected: Iterable[str], observed: Iterable[str]) -> None:
    """Compare section-qualified IDs in the document's original order."""
    wanted, seen = _ids(expected), _ids(observed)
    if set(wanted) != set(seen):
        missing = [x for x in wanted if x not in seen]
        extra = [x for x in seen if x not in wanted]
        raise ValueError(f"Thiếu {missing}, thừa {extra}.")
    if wanted != seen:
        raise ValueError("Sai thứ tự câu hoặc trang.")


def _truths(values: Mapping[str, bool]) -> None:
    _ids(values)
    if any(type(v) is not bool for v in values.values()):
        raise ValueError("Mỗi ý cần giá trị đúng/sai đã xác minh.")


def mcq_answer(matches: Mapping[str, bool]) -> str:
    """Return the sole label satisfying the prompt (including 'choose the false one')."""
    _truths(matches)
    selected = [label for label, ok in matches.items() if ok]
    if len(matches) < 2 or len(selected) != 1:
        raise ValueError("Cần đủ phương án và đúng một phương án phù hợp.")
    return selected[0]


def check_true_false(verified: Mapping[str, bool], submitted: Mapping[str, bool]) -> dict[str, bool]:
    """Return whether each submission matches, not the truth value itself."""
    _truths(verified)
    _truths(submitted)
    check_order(verified, submitted)
    return {key: submitted[key] == value for key, value in verified.items()}


def _number(value: Number) -> Fraction:
    if isinstance(value, str):
        token = value.strip()
        if not re.fullmatch(r"[+-]?[0-9]+(?:[.,][0-9]+)?", token):
            raise ValueError("Cần số thập phân, không kèm đơn vị hoặc biểu thức.")
        value = Decimal(token.replace(",", "."))
    if isinstance(value, Decimal) and not value.is_finite():
        raise ValueError("Số phải hữu hạn.")
    if isinstance(value, bool) or not isinstance(value, (int, Fraction, Decimal)):
        raise TypeError("Dùng int, Fraction, Decimal hoặc chuỗi thập phân.")
    return Fraction(value)


def rounded(value: Number, places: int) -> Decimal:
    """Round once to decimal places, ties away from zero, using integer division."""
    if type(places) is not int or not 0 <= places <= 100:
        raise ValueError("Số chữ số thập phân hỗ trợ từ 0 đến 100.")
    exact = _number(value)
    scaled = abs(exact.numerator) * 10**places
    quotient, remainder = divmod(scaled, exact.denominator)
    magnitude = quotient + (2 * remainder >= exact.denominator)
    sign = "-" if exact < 0 and magnitude else ""
    return Decimal(f"{sign}{magnitude}e-{places}")


def check_short(verified: Number, submitted: Number, *, places: int | None = None,
                unit: str = "", submitted_unit: str = "") -> bool:
    """Compare values in the required unit. Round only the verified reference."""
    target = _number(verified) if places is None else _number(rounded(verified, places))
    answer = _number(submitted)
    return unit.strip() == submitted_unit.strip() and target == answer
