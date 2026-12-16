"""The Schedule class acts as a system which organizes course schedules and allows them to
be searched, loading in csv data into a private dictionary to do so."""
from schedule_item import ScheduleItem
import csv

class Schedule:
    # Takes no parameters, creates an empty privata dictionary.
    def __init__(self):
        self.__dict = {}

    # Adds an entry to the dictionary, using a ScheduleItem and getting the key from it.
    # Returns None and prints out a message if the entry being added is already present,
    # preventing duplicate data.
    def add_entry(self, item: ScheduleItem):
        if self.__dict.get(item.get_key()) is not None:
            print("Data on this course already present in system.")
            return None
        self.__dict[item.get_key()] = item
        return self.__dict.get(item.get_key())

