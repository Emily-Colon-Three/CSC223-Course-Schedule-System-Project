import unittest
from schedule import Schedule
from schedule_item import ScheduleItem

# Creates example ScheduleItem, adds it to a Schedule object. Return behavior is checked.
class AddingEntries(unittest.TestCase):
    def setUp(self):
        self.item = ScheduleItem("Sub", "220", "Sec", "Component", "Session", 1, 50, 100,
                                 "Jane Doe")
    def test_adding(self):
        self.schedule = Schedule()

        self.assertEqual(self.item, self.schedule.add_entry(self.item)) # adds entry
        self.assertIsNone(self.schedule.add_entry(self.item)) # duplicate