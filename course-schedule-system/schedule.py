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

    # Method which scans through a csv file of the path specified in string filename.
    # Goes row-by-row, putting data from relevant columns into a ScheduleItem object that
    # gets added to the Schedule system. If data not found in that category, a 0 is
    # returned as a placeholder.
    def load_csv(self, filename: str):
        with open(filename, mode='r', newline="", encoding="utf-8") as csv_file:
            csv_reader = csv.DictReader(csv_file)
            for row in csv_reader:
                item = ScheduleItem(
                    row.get("Subject", '0'),
                    row.get("Catalog", '0'),
                    row.get("Section", '0'),
                    row.get("Component", '0'),
                    row.get("Session", '0'),
                    int(row.get("Units", 0)),
                    int(row.get("TotEnrl", 0)),
                    int(row.get("CapEnrl", 0)),
                    row.get("Instructor", '0')
                )
                self.add_entry(item)

    def get_section(self, subject: str, catalog, section: str) -> ScheduleItem:
        return self.__dict.get((subject.strip().upper(), str(catalog).strip().upper(),
                                section.strip().upper()))