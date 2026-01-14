class InMemoryActivityRepository:
    def __init__(self):
        self.activities = []

    def add_activity(self, activity):
        self.activities.append(activity)

    def get_by_goal(self, goal_id):
        return [a for a in self.activities if a.goal_id == goal_id]

    def get_all(self):
        return self.activities
