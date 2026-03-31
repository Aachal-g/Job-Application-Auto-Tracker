from datetime import datetime, timedelta

class JobApplication:
    def __init__(self, company, role, platform, applied_date):
        self.company = company
        self.role = role
        self.platform = platform
        self.applied_date = applied_date
        self.status = "Applied"
        self.follow_up_date = self.calculate_follow_up_date()

    def calculate_follow_up_date(self):
        date_obj = datetime.strptime(self.applied_date, "%Y-%m-%d")
        follow_up = date_obj + timedelta(days=7)
        return follow_up.strftime("%Y-%m-%d")

    def update_status(self, new_status):
        self.status = new_status