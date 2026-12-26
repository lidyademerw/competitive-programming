class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        stack=[0]
        seen=set(stack)
        while stack:
            ind=stack.pop()
            for i in rooms[ind]:
                if i not in seen:
                    stack.append(i)
                    seen.add(i)
        return len(seen)==len(rooms)
        
        