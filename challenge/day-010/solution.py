# Day 10 - 380. Insert Delete GetRandom O(1) (brute force: one plain list, insert/remove O(n), getRandom O(1))
import random


class RandomizedSet(object):

    def __init__(self):
        self.vals = []

    def insert(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val in self.vals:      # O(n) scan
            return False
        self.vals.append(val)
        return True

    def remove(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val not in self.vals:  # O(n) scan
            return False
        self.vals.remove(val)     # O(n): shifts everything after it
        return True

    def getRandom(self):
        """
        :rtype: int
        """
        return random.choice(self.vals)
