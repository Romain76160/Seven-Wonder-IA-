import unittest
from local import app
from rooms import rooms


class Salon(unittest.TestCase):
    def setUp(self):
        rooms.clear()
        self.users = [app.test_client() for i in range(8)]
        for i, user in enumerate(self.users):
            user.set_cookie("test_id", str(i))
        self.code = ""

    def call(self, i, cmd, status=200, **args):
        r = self.users[i].post('/salon', json=dict(code=self.code, cmd=cmd, **args),
                               headers={"X-Jeu": "1"})
        self.assertEqual(r.status_code, status)
        return r.get_json()

    def test_sizes(self):
        self.call(0, "create", 400, size=8)
        for size in range(3, 8):
            self.code = self.call(0, "create", size=size)["code"]
            humans = size if size == 7 else 2
            for i in range(1, humans):
                self.call(i, "join")
            self.call(1, "start", 403)
            for j in range(1, humans): self.call(j, "ready")
            self.call(0, "start")
            self.call(7, "join", 409)
            for i in range(humans):
                view = self.call(i, "face", b=True)
            self.assertEqual(len(set(p['id'] for p in view['players'])), size)
            self.assertNotIn("hands", view)
            self.assertEqual(len(view["hand"]), 7)
            self.call(0, "move", 409, turn=0, k=8, a=2)
            for turn in range(18):
                for i in range(humans):
                    view = self.call(i, "move", turn=turn, k=0, a=2)
                    if i == 0:
                        self.assertEqual(view["t"], turn)
                        self.call(0, "move", 409, turn=turn, k=0, a=2)
                self.assertEqual(view["t"], turn+1)
                self.assertTrue(all(isinstance(p['gold'], int) for p in view['players']))
            self.assertEqual(self.call(1, "join")["t"], 18)
            self.assertEqual(self.call(0, "rematch")["prepared"], [True] + [False]*(humans-1))

    def test_public_log(self):
        self.code = self.call(0, "create", size=3)["code"]
        self.call(1, "join")
        self.call(1, "ready")
        self.call(0, "start")
        self.call(0, "face", b=False)
        self.call(1, "face", b=False)
        self.call(0, "move", turn=0, k=0, a=2)
        self.assertEqual(self.call(1, "poll")["players"][-1]["log"], [])
        view = self.call(1, "move", turn=0, k=1, a=2)
        entry = view["players"][-1]["log"][0]
        self.assertEqual(entry["move"], "Vente · +3 pièces")
        self.assertEqual(set(entry), {"move", "gold", "army", "score", "war"})
        self.assertEqual(self.call(0, "join")["players"][0]["log"], [entry])

    def test_lobby_and_timer(self):
        self.code = self.call(0, "create", size=7, seconds=30)["code"]
        info = self.call(2, "join")
        self.call(0, "kick", seat=1, rev=info["rev"])
        self.call(1, "join")
        self.call(0, "start", 409)
        self.assertEqual(self.call(1, "chat", text="Salut")["chat"][-1][1], "Salut")
        self.call(1, "ready")
        self.call(0, "start")
        for i in range(2):
            self.call(i, "face", b=False)
        self.call(0, "move", turn=0, k=0, a=2)
        self.call(0, "undo", turn=0)
        self.call(0, "move", turn=0, k=1, a=2)
        rooms[self.code]["since"] -= 31
        self.assertEqual(self.call(0, "poll")["t"], 1)
        rooms[self.code]["presence"][1] -= 61
        self.assertEqual(self.call(0, "move", turn=1, k=0, a=2)["t"], 2)
        self.assertEqual(self.call(1, "poll")["absent"], [])

    def test_editions(self):
        for invalid in (3, 6, "4", True):
            self.call(0, "create", 400, size=3, edition=invalid)
        for edition in (4, 5):
            self.code = self.call(0, "create", size=3, edition=edition)["code"]
            self.assertEqual(self.call(1, "join", edition=9-edition)["edition"], edition)
            for match in range(2):
                self.call(1, "ready")
                self.assertEqual(self.call(0, "start")["edition"], edition)
                self.call(0, "face", b=False)
                self.assertEqual(self.call(1, "face", b=False)["edition"], edition)
                for turn in range(18):
                    for i in range(2):
                        self.call(i, "move", turn=turn, k=0, a=2)
                self.assertEqual(self.call(0, "rematch")["edition"], edition)

    def test_extensions_together(self):
        for bad in (-1, 4, True, "3"):
            self.call(0, "create", 400, size=7, mask=bad)
        self.code = self.call(0, "create", size=7, mask=3)["code"]
        self.assertEqual(self.call(1, "join", mask=0)["mask"], 3)
        self.call(1, "ready")
        self.call(0, "start")
        for i in range(2):
            self.call(i, "face", b=False)
        for step in ("draft1", "draft2", "draft3", "hire"):
            a, b = [self.call(i, "poll") for i in range(2)]
            self.assertEqual(a["extensions"]["step"], step)
            self.assertEqual(len(a["extensions"]["projects"]), 3)
            self.assertEqual(len(a["extensions"]["reserve"]), 1)
            self.assertNotIn("spare", a["extensions"])
            self.assertFalse({x["id"] for x in a["hand"]} & {x["id"] for x in b["hand"]})
            self.call(0, "move", 409, turn=0, step="stale", k=0, a=0)
            for i in range(2):
                result = self.call(i, "move", turn=0, step=step, k=0, a=0)
        self.assertEqual(result["extensions"]["step"], "")
        self.assertEqual(len(result["hand"]), 7)
        self.assertEqual(len(result["players"][0]["leaders"]), 1)
        self.assertEqual(len(result["extensions"]["reserve"][0]), 3)
