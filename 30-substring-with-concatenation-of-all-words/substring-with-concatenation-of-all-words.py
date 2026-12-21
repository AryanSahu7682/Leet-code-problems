class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
   

class Solution(object):
    def findSubstring(self, s, words):

        from collections import Counter

        ans = []
        word_len = len(words[0])
        word_count = len(words)

        word_map = Counter(words)

        for i in range(word_len):

            left = i
            count = 0
            seen = Counter()

            for right in range(i, len(s) - word_len + 1, word_len):

                word = s[right:right + word_len]

                if word in word_map:

                    seen[word] += 1
                    count += 1

                    while seen[word] > word_map[word]:
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        count -= 1
                        left += word_len

                    if count == word_count:
                        ans.append(left)

                else:
                    seen.clear()
                    count = 0
                    left = right + word_len

        return ans

       