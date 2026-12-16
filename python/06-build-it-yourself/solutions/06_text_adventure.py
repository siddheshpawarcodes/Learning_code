"""
BUILD IT 6: Text adventure engine (state, commands and a small game loop)

Run it:   python3 06_text_adventure.py
It prints which checks pass. The last line says OK only when ALL of them pass.

YOUR JOB: write the engine of a text adventure like the ones from the 1980s: rooms, exits, items you can
pick up, a locked door, and a command parser ("go north", "take key", "n"). The ENGINE returns text and
changes a state dictionary; it never calls print() or input(). That is how games and chat bots are built:
the same engine can sit behind a terminal, a web page or a test.

The world is a dict of rooms. The state is a dict that remembers where you are and what you carry:
  WORLD = {"hall": {"desc": "A dusty hall.", "exits": {"north": "study"}, "items": ["key"], "locked": {}}, ...}
  state = {"room": "hall", "inventory": [], "moves": 0, "world": <a COPY of the world>}
A room's "locked" maps a direction to the item you need to use that exit.

Useful tools: copy.deepcopy, dict.get, sorted, list.remove, str.split, str.lower, ", ".join(...)
"""
import copy

WORLD = {
    "hall": {"desc": "A dusty hall. A staircase leads up.", "exits": {"north": "study", "east": "vault"}, "items": ["key", "lamp"], "locked": {"east": "key"}},
    "study": {"desc": "A cosy study full of books.", "exits": {"south": "hall"}, "items": [], "locked": {}},
    "vault": {"desc": "A cold vault. Something glitters.", "exits": {"west": "hall"}, "items": ["treasure"], "locked": {}},
}
ALIASES = {"n": "north", "s": "south", "e": "east", "w": "west", "get": "take", "grab": "take", "i": "inventory", "inv": "inventory", "l": "look"}
DIRECTIONS = ("north", "south", "east", "west")


def new_game(world, start):
    """A fresh state in the `start` room. The state holds its OWN COPY of the world, because taking an item
    removes it from a room and the original WORLD must stay untouched (so a second game starts fresh)."""
    return {"room": start, "inventory": [], "moves": 0, "world": copy.deepcopy(world)}


def describe(state):
    """The room description, then 'Exits: ' with the exit directions sorted and joined by ', ' (or 'Exits: none'),
    then, only if the room has items, 'Items: ' with the item names sorted and joined by ', '. One line each,
    joined by newlines."""
    room = state["world"][state["room"]]
    lines = [room["desc"], "Exits: " + (", ".join(sorted(room["exits"])) or "none")]
    if room["items"]:
        lines.append("Items: " + ", ".join(sorted(room["items"])))
    return "\n".join(lines)


def move(state, direction):
    """Try to leave through an exit. Return the message:
    'You go north.' and change the room (moves goes up by 1); or
    "You can't go that way." when there is no such exit; or
    'The door is locked.' when the exit needs an item you are not carrying. A failed move changes nothing."""
    room = state["world"][state["room"]]
    if direction not in room["exits"]:
        return "You can't go that way."
    needed = room["locked"].get(direction)
    if needed and needed not in state["inventory"]:
        return "The door is locked."
    state["room"] = room["exits"][direction]
    state["moves"] += 1
    return "You go " + direction + "."


def take(state, item):
    """Pick an item up from the current room: 'Taken.' (it moves from the room to the inventory), or
    'There is no <item> here.'"""
    room = state["world"][state["room"]]
    if item not in room["items"]:
        return "There is no " + str(item) + " here."
    room["items"].remove(item)
    state["inventory"].append(item)
    return "Taken."


def drop(state, item):
    """Put an item down in the current room: 'Dropped.', or "You don't have <item>."."""
    room = state["world"][state["room"]]
    if item not in state["inventory"]:
        return "You don't have " + str(item) + "."
    state["inventory"].remove(item)
    room["items"].append(item)
    return "Dropped."


def parse_command(text):
    """Turn typed text into (verb, argument). Lowercase it, ignore spaces at the ends, split off the first word
    and use ALIASES for it ('n' is 'go north', 'get' is 'take'); the rest of the text is the argument
    (None when there is none). A bare direction word such as 'north' or 'n' means ('go', 'north').
    Empty text gives (None, None)."""
    words = text.lower().split()
    if not words:
        return None, None
    first = ALIASES.get(words[0], words[0])
    if first in DIRECTIONS:
        return "go", first
    return first, " ".join(words[1:]) or None


def run(state, text):
    """Do one typed command and return the message. Verbs: look, go <direction>, take <item>, drop <item>,
    inventory ('You carry: key, lamp' sorted, or 'You carry nothing.'). 'go' or 'take' with no argument
    asks 'Go where?' / 'Take what?'. An unknown verb gives "I don't understand that." and empty input
    gives 'Say something.'."""
    verb, arg = parse_command(text)
    if verb is None:
        return "Say something."
    if verb == "look":
        return describe(state)
    if verb == "inventory":
        return "You carry: " + ", ".join(sorted(state["inventory"])) if state["inventory"] else "You carry nothing."
    if verb == "go":
        return move(state, arg) if arg else "Go where?"
    if verb == "take":
        return take(state, arg) if arg else "Take what?"
    if verb == "drop":
        return drop(state, arg) if arg else "Drop what?"
    return "I don't understand that."


def is_won(state):
    """True once you carry the treasure."""
    return "treasure" in state["inventory"]


def play(world, start, commands):
    """Run the commands in order, stopping as soon as the game is won. Return (messages, state), where messages
    has one reply per command that was run."""
    state = new_game(world, start)
    messages = []
    for command in commands:
        messages.append(run(state, command))
        if is_won(state):
            break
    return messages, state


def check_new_game_copies_world():
    state = new_game(WORLD, "hall")
    assert state["room"] == "hall" and state["inventory"] == [] and state["moves"] == 0
    take(state, "key")
    assert "key" in WORLD["hall"]["items"], "the original WORLD must not change (use a deep copy)"
    assert "key" in new_game(WORLD, "hall")["world"]["hall"]["items"], "a second game starts with the key back in the hall"


def check_describe():
    state = new_game(WORLD, "hall")
    assert describe(state) == "A dusty hall. A staircase leads up.\nExits: east, north\nItems: key, lamp", "got " + repr(describe(state))
    state["room"] = "study"
    assert describe(state) == "A cosy study full of books.\nExits: south", "no items means no Items line: " + repr(describe(state))
    lonely = new_game({"cell": {"desc": "A cell.", "exits": {}, "items": [], "locked": {}}}, "cell")
    assert describe(lonely) == "A cell.\nExits: none"


def check_move():
    state = new_game(WORLD, "hall")
    assert move(state, "north") == "You go north." and state["room"] == "study" and state["moves"] == 1
    assert move(state, "west") == "You can't go that way." and state["room"] == "study" and state["moves"] == 1
    assert move(state, "south") == "You go south." and state["moves"] == 2


def check_locked_door():
    state = new_game(WORLD, "hall")
    assert move(state, "east") == "The door is locked." and state["room"] == "hall" and state["moves"] == 0
    take(state, "key")
    assert move(state, "east") == "You go east." and state["room"] == "vault"


def check_take_and_drop():
    state = new_game(WORLD, "hall")
    assert take(state, "lamp") == "Taken." and state["inventory"] == ["lamp"] and state["world"]["hall"]["items"] == ["key"]
    assert take(state, "lamp") == "There is no lamp here." and take(state, "sword") == "There is no sword here."
    state["room"] = "study"
    assert drop(state, "lamp") == "Dropped." and state["inventory"] == [] and state["world"]["study"]["items"] == ["lamp"]
    assert drop(state, "lamp") == "You don't have lamp."


def check_parse_command():
    assert parse_command("  GO North ") == ("go", "north")
    assert parse_command("n") == ("go", "north") and parse_command("west") == ("go", "west")
    assert parse_command("get brass lamp") == ("take", "brass lamp"), "the argument can be several words"
    assert parse_command("look") == ("look", None) and parse_command("i") == ("inventory", None)
    assert parse_command("go") == ("go", None) and parse_command("") == (None, None) and parse_command("   ") == (None, None)


def check_run():
    state = new_game(WORLD, "hall")
    assert run(state, "look").startswith("A dusty hall.")
    assert run(state, "inventory") == "You carry nothing."
    assert run(state, "get lamp") == "Taken." and run(state, "take key") == "Taken."
    assert run(state, "i") == "You carry: key, lamp"
    assert run(state, "go") == "Go where?" and run(state, "take") == "Take what?" and run(state, "drop") == "Drop what?"
    assert run(state, "dance") == "I don't understand that." and run(state, "") == "Say something."
    assert run(state, "e") == "You go east." and run(state, "drop lamp") == "Dropped."


def check_play():
    messages, state = play(WORLD, "hall", ["take key", "east", "take treasure", "west", "look"])
    assert messages == ["Taken.", "You go east.", "Taken."], "stop as soon as the game is won: " + repr(messages)
    assert is_won(state) and state["room"] == "vault" and state["moves"] == 1
    messages, state = play(WORLD, "hall", ["north", "south"])
    assert len(messages) == 2 and not is_won(state)
    assert WORLD["hall"]["items"] == ["key", "lamp"], "playing must not damage the WORLD"


CHECKS = [
    ("new_game copies the world", check_new_game_copies_world),
    ("describe", check_describe),
    ("move", check_move),
    ("a locked door", check_locked_door),
    ("take and drop", check_take_and_drop),
    ("parse_command", check_parse_command),
    ("run", check_run),
    ("play until you win", check_play),
]

def run_checks(checks):
    passed = 0
    for name, check in checks:
        try:
            check()
            passed += 1
            print("  ok    " + name)
        except NotImplementedError as todo:
            print("  todo  " + name + "   -> " + str(todo))
        except AssertionError as failure:
            print("  FAIL  " + name + "   -> " + (str(failure) or "an assert failed"))
        except Exception as error:  # a bug in your code: show it, keep checking the rest
            print("  ERROR " + name + "   -> " + type(error).__name__ + ": " + str(error))
    print(str(passed) + " of " + str(len(checks)) + " checks pass")
    if passed == len(checks):
        print("OK")


if __name__ == "__main__":
    run_checks(CHECKS)
