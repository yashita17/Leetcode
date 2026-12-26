class Solution(object):
    def toggleLightBulbs(self, bulbs):
        st = set()

        for x in bulbs:
            st.symmetric_difference_update({x})

        return sorted(st)
        