class Solution:
    def fractionToDecimal(self, numerator, denominator):
        if numerator == 0:
            return "0"
        res = []
        # 判断符号
        if (numerator < 0) ^ (denominator < 0):
            res.append("-")
        a, b = abs(numerator), abs(denominator)
        res.append(str(a // b))
        rem = a % b
        if rem == 0:
            return "".join(res)
        res.append(".")
        pos = dict()
        # 记录余数出现的位置，用来判断循环
        while rem != 0:
            if rem in pos:
                res.insert(pos[rem], "(")
                res.append(")")
                break
            pos[rem] = len(res)
            rem *= 10
            res.append(str(rem // b))
            rem = rem % b
        return "".join(res)

if __name__ == "__main__":
    s = Solution()
    print(s.fractionToDecimal(1, 2))
    print(s.fractionToDecimal(2, 1))
    print(s.fractionToDecimal(4, 333))
