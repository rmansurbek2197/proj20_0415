# 16-masala
class Sum:
    def calc(self, arr):
        return sum(arr)

print("16:", Sum().calc([1,2,3]))


# 17-masala
class Max:
    def find(self, arr):
        return max(arr)

print("17:", Max().find([3,7,2]))


# 18-masala
class Min:
    def find(self, arr):
        return min(arr)

print("18:", Min().find([3,7,2]))


# 19-masala
class Even:
    def check(self, x):
        return x % 2 == 0

print("19:", Even().check(4))


# 20-masala
class Odd:
    def check(self, x):
        return x % 2 != 0

print("20:", Odd().check(5))
