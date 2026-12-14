
class Room:
    desc = None
    floor = None
    conns = None
    items = None
    def __init__(self,room):
        roomlist = room.split("/")
        self.desc = roomlist[0]
        self.floor = int(roomlist[1])
        self.conns = [RoomConnection(x.split(":")[0],int(x.split(":")[1])) for x in roomlist[2].split(",")]
        self.items = roomlist[3].split(",")
    def __str__(self):
        return str((self.desc, self.floor, [str(x) for x in self.conns], self.items))
class RoomConnection:
    name = None
    idf = None
    def __init__(self,name,idf):
        self.name = name
        self.idf = idf
    def __str__(self):
        return "Dir: "+str(self.name)+";RID: "+str(self.idf)
