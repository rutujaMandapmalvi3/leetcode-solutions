class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        count = 0
        items_window = []

        for item_type in arrivals:

            if len(items_window) == w:
                items_window.pop(0)

            items_window.append(item_type)

            hash_items_window_count = {}

            for item in items_window:
                if item is not None:
                    hash_items_window_count[item] = (
                        hash_items_window_count.get(item, 0) + 1
                    )
            #print("hash_items_window_count: ", hash_items_window_count)

            if hash_items_window_count[item_type] > m:
                items_window[-1] = None
                count += 1

        return count