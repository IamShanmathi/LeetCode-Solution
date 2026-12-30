class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        parts = []
        if (numerator < 0) ^ (denominator < 0):
            parts.append("-")

        num, den = abs(numerator), abs(denominator)
        parts.append(str(num // den))
        rem = num % den
        if rem == 0:
            return "".join(parts)

        parts.append(".")
        seen = {}
        while rem != 0:
            if rem in seen:
                idx = seen[rem]
                parts.insert(idx, "(")
                parts.append(")")
                break
            seen[rem] = len(parts)
            rem *= 10
            parts.append(str(rem // den))
            rem %= den
        return "".join(parts)
        