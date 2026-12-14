from room import Room
direction = [
    "left",
    "straight",
    "right",
    "back"
]

opplist = {
    "N": "S",
    "S": "N",
    "E": "W",
    "W": "E"
}
class Game:
    curr_roomid = 0
    rooms = []
    player = None
    def __init__(self,player):
        self.player = player
    def parseints(self, list_):
        return [int(x) if x != '' else None for x in list_]
    def load_rooms(self):
        with open("rooms.txt", "r") as f:
            rooms = f.read().splitlines()
            for room in rooms:
                self.rooms.append(Room(room))
            roomid = 1
            for room in self.rooms:
                connectionpos = 0
                # For connection in the rooms connection list
                for c in room.conns:
                    # If it is set to autoinfer
                    if c.name == '':
                        # find opposite room and loop the connections
                        conopposite = self.rooms[c.idf - 1].conns
                        for oppcon in conopposite:
                            # If the connection is to the current room set the room's autoinfer to the opposite of that room's connection
                            if roomid == oppcon.idf:
                                self.rooms[roomid - 1].conns[connectionpos].name = opplist[oppcon.name]
                    connectionpos += 1
                roomid += 1

    def run(self):
        self.load_rooms()
        print([str(x) for x in self.rooms])
        while True:
            curr_room = self.rooms[self.curr_roomid]
            description = curr_room.desc
            floor = curr_room.floor
            connections = curr_room.conns
            items = curr_room.items
            print(description,"You can go to " + str(len(connections)) + " rooms.")
            self.input = input()