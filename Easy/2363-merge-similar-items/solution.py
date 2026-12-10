class Solution(object):
    def mergeSimilarItems(self, items1, items2):
        total = {}
        for value, weight in items1 + items2:
            total[value] = total.get(value, 0) + weight
        return [[value, total[value]] for value in sorted(total)]
