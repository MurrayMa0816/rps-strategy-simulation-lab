from collections import Counter
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from lab import ACTIONS, export, player_move, prompt, schedule, summary


class LabChecks(unittest.TestCase):
    def test_controlled_frequency_and_policy_inputs(self):
        for name in ("periodic", "shuffled", "shift_one", "shift_two"):
            self.assertEqual(Counter(schedule(name, 0)), dict.fromkeys(ACTIONS, 20))
        self.assertEqual([player_move("cycle_counter", i) for i in range(3)],
                         ["paper", "scissors", "rock"])

    def test_outcomes_and_csv(self):
        with TemporaryDirectory() as working:
            output = Path(working)
            result = export(("periodic", "shuffled"), range(30), output)
            self.assertEqual([row["total_payoff"] for row in result], [0, 1800, 0, 51])
            with (output / "runs.csv").open(encoding="utf-8", newline="") as stream:
                self.assertEqual(sum(1 for _ in csv.DictReader(stream)), 7200)
        transfer = summary(("periodic", "shift_one", "shift_two"), range(1))
        self.assertEqual([row["mean_payoff"] for row in transfer], [0, 1, 0, 0, 0, -1])

    def test_prompt_release(self):
        received = {s: prompt(s, "initial response")[-1]["content"]
                    for s in ("before", "during", "after")}
        self.assertNotIn("mean_payoff", received["before"])
        self.assertIn("Seed-0 preview", received["during"])
        self.assertIn("mean_payoff", received["after"])
        self.assertNotIn("Seed-0 preview", received["after"])
        for text in received.values():
            self.assertIn("initial response", text)


if __name__ == "__main__":
    unittest.main()
