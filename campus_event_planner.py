"""Campus Event Planner - plan college events, budgets and RSVPs.
Usage: python3 campus_event_planner.py demo
       python3 campus_event_planner.py
"""
import sys
from datetime import date

class Event:
    def __init__(self, name, event_date, venue, budget, capacity):
        self.name = name; self.date = event_date; self.venue = venue
        self.budget = budget; self.capacity = capacity; self.rsvps = []
    def add_rsvp(self, student):
        if len(self.rsvps) >= self.capacity:
            return False
        if student not in self.rsvps:
            self.rsvps.append(student)
        return True
    def seats_left(self):
        return self.capacity - len(self.rsvps)

def demo():
    events = [
        Event("Tech Fest 2026", "2026-12-15", "Main Auditorium", 50000, 200),
        Event("Cultural Night", "2026-12-20", "Open Ground", 30000, 500),
        Event("Sports Day", "2027-01-10", "Sports Complex", 25000, 300),
    ]
    for s in ["Aarav", "Priya", "Rohan", "Sneha", "Vikram"]:
        events[0].add_rsvp(s)
    for s in ["Aarav", "Priya"]:
        events[1].add_rsvp(s)
    print("=== Campus Events (Demo) ===")
    total = 0
    for e in sorted(events, key=lambda x: x.date):
        total += e.budget
        print(f"{e.date} | {e.name:<18} | {e.venue:<16} | Budget Rs.{e.budget} | RSVPs {len(e.rsvps)}/{e.capacity} | Seats left {e.seats_left()}")
    print(f"\nTotal budget for {len(events)} events: Rs.{total}")
    print(f"Most popular: {max(events, key=lambda x: len(x.rsvps)).name}")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo(); return
    events = []
    while True:
        print("\n1. Add event  2. List events  3. RSVP  4. Exit")
        ch = input("Choose: ").strip()
        if ch == "1":
            name = input("Event name: ").strip()
            d = input("Date (YYYY-MM-DD): ").strip()
            venue = input("Venue: ").strip()
            try:
                budget = int(input("Budget (Rs.): ")); cap = int(input("Capacity: "))
            except ValueError:
                print("Numbers only."); continue
            events.append(Event(name, d, venue, budget, cap)); print("Event added.")
        elif ch == "2":
            for e in sorted(events, key=lambda x: x.date):
                print(f"{e.date} | {e.name} | {e.venue} | Rs.{e.budget} | {len(e.rsvps)}/{e.capacity}")
            if not events: print("No events yet.")
        elif ch == "3":
            name = input("Event name: ").strip()
            student = input("Student name: ").strip()
            ev = next((e for e in events if e.name.lower() == name.lower()), None)
            if ev: print("RSVP added." if ev.add_rsvp(student) else "Event is full!")
            else: print("Event not found.")
        elif ch == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
