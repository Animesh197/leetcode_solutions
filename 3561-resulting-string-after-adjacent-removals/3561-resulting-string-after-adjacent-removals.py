class Solution:
    def resultingString(self, s: str) -> str:
        st = []

        for c in s:
            if st:
                a = ord(st[-1]) - ord('a')
                b = ord(c) - ord('a')

                if (a - b) % 26 == 1 or (b - a) % 26 == 1:
                    st.pop()
                    continue

            st.append(c)

        return ''.join(st)