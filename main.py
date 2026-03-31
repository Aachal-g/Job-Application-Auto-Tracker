from database import DatabaseManager
from job import JobApplication


def add_new_application(db):
    print("\n--- Add New Job Application ---")
    company = input("Company Name: ")
    role = input("Job Role: ")
    platform = input("Platform (LinkedIn/Naukri/Indeed/Intershala/Company Website etc): ")
    applied_date = input("Applied Date (YYYY-MM-DD): ")

    job = JobApplication(company, role, platform, applied_date)
    db.insert_application(job)

    print("\n✅ Job application added successfully!")
    print("📅 Follow-up on:", job.follow_up_date)


def view_all_applications(db):
    print("\n--- All Job Applications ---")
    records = db.fetch_all_applications()

    if not records:
        print("No applications found.")
        return

    for app in records:
        print("----------------------------------")
        print(f"ID: {app[0]}")
        print(f"Company: {app[1]}")
        print(f"Role: {app[2]}")
        print(f"Platform: {app[3]}")
        print(f"Applied Date: {app[4]}")
        print(f"Status: {app[5]}")
        print(f"Follow-up Date: {app[6]}")
        
def update_application_status(db):
    print("\n--- Update Application Status ---")
    app_id = input("Enter Application ID: ")

    print("Choose New Status:")
    print("1. Applied")
    print("2. Interview")
    print("3. Rejected")
    print("4. Offer")

    status_choice = input("Enter choice: ")

    status_map = {
        "1": "Applied",
        "2": "Interview",
        "3": "Rejected",
        "4": "Offer"
    }

    if status_choice not in status_map:
        print("❌ Invalid status choice")
        return

    new_status = status_map[status_choice]
    db.update_status(app_id, new_status)

    print("✅ Status updated successfully!")
    
def delete_application(db):
    app_id = int(input("Enter Application ID to delete: "))
    db.delete_application(app_id)
    print("Application deleted successfully!")


def main():
    # ✅ db IS DEFINED HERE
    db = DatabaseManager()

    # ✅ LOOP IS DEFINED HERE
    while True:
        print("\n===== JOB APPLICATION TRACKER =====")
        print("1. Add New Application")
        print("2. View All Applications")
        print("3. Update Application Status")
        print("4. Delete Application")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_new_application(db)

        elif choice == "2":
            view_all_applications(db)
        
        elif choice == "3":
            update_application_status(db)
            
        elif choice == "4":
            delete_application(db)

        elif choice == "5":
            print("Goodbye 👋")
            db.close_connection()
            break   # ✅ valid because we are inside while loop

        else:
            print("❌ Invalid choice")


# ✅ PROGRAM STARTS HERE
if __name__ == "__main__":
    main()