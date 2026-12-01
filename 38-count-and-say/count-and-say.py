class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """

        result = "1"

        for i in range(2, n + 1):

            new_result = ""
            count = 1

            for j in range(1, len(result)):

                if result[j] == result[j - 1]:
                    count += 1

                else:
                    new_result += str(count) + result[j - 1]
                    count = 1

            # Handle the last character
            new_result += str(count) + result[-1]

            result = new_result

        return result