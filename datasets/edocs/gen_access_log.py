import csv
import random
from datetime import datetime, timedelta
from uuid import uuid4

# Define possible attributes based on ABAC policies
roles = ["Member", "Admin", "User", "Tenant", "Subtenant", "Any"]
resources = ["Document", "Action", "Tenant Configuration", "Monitoring Data", "Any"]
actions = [
    "Send",
    "Bill",
    "Log",
    "Search",
    "View Meta-Information",
    "Read",
    "Delegate Read and Configuration Management",
    "Access",
    "Create",
    "Manage Configuration",
]
outcomes = ["Allow", "Deny", "Log"]

# Conditions corresponding to policies
conditions = {
    "Allow_Send": "Tenant Credit is Sufficient",
    "Allow_Bill": "Tenant is Member's Tenant",
    "Log_User": "None",
    "Allow_Search": "Member is in Helpdesk",
    "Allow_View_Meta": "Member is in Helpdesk",
    "Allow_Read": "Member is in Helpdesk; Assigned Responsible for Document's Tenant",
    "Allow_Tenant_Config": "Member is in Helpdesk; Assigned Responsible for Tenant",
    "Allow_Delegate_4w": "Member is in Helpdesk; Assigned Responsible for Tenant; Time <= 4 weeks",
    "Allow_Delegate_12w": "Member is in Helpdesk; Assigned Responsible for Tenant; Time <= 12 weeks in a year",
    "Allow_Read_Meta": "Member is in Helpdesk; Read Contents of Conflicting Document",
    "Log_Member": "None",
    "Deny_Subtenant": "Any",
    "Allow_Tenant_Access": "None",
    "Allow_Admin_Create": "None",
    "Allow_Admin_Read_Meta": "Read Contents of Conflicting Document",
    "Deny_Confidential": "Tenant labels Document as Confidential",
}


# # Function to determine outcome and condition based on role, resource, action
# def evaluate_access(role, resource, action):
#     outcomes_conditions = []

#     # Policy 1
#     if role == "Member" and resource == "Document" and action == "Send":
#         outcomes_conditions.append(("Allow", conditions["Allow_Send"]))
#     # Policy 2
#     if role == "Member" and resource == "Action" and action == "Bill":
#         outcomes_conditions.append(("Allow", conditions["Allow_Bill"]))
#     # Policy 3
#     if role == "User":
#         outcomes_conditions.append(("Log", conditions["Log_User"]))
#     # Policy 4
#     if role == "Member" and resource == "Document" and action == "Search":
#         outcomes_conditions.append(("Allow", conditions["Allow_Search"]))
#     # Policy 5
#     if (
#         role == "Member"
#         and resource == "Document"
#         and action == "View Meta-Information"
#     ):
#         outcomes_conditions.append(("Allow", conditions["Allow_View_Meta"]))
#     # Policy 6
#     if role == "Member" and resource == "Document" and action == "Read":
#         outcomes_conditions.append(("Allow", conditions["Allow_Read"]))
#     # Policy 7
#     if role == "Member" and resource == "Tenant Configuration" and action == "Access":
#         outcomes_conditions.append(("Allow", conditions["Allow_Tenant_Config"]))
#     # Policy 8
#     if (
#         role == "Member"
#         and resource == "Document"
#         and action == "Delegate Read and Configuration Management"
#     ):
#         outcomes_conditions.append(("Allow", conditions["Allow_Delegate_4w"]))
#     # Policy 9
#     if (
#         role == "Member"
#         and resource == "Document"
#         and action == "Delegate Read and Configuration Management"
#     ):
#         outcomes_conditions.append(("Allow", conditions["Allow_Delegate_12w"]))
#     # Policy 10
#     if role == "Member" and resource == "Document" and action == "Read Meta-Data":
#         outcomes_conditions.append(("Allow", conditions["Allow_Read_Meta"]))
#     # Policy 11
#     if role == "Member":
#         outcomes_conditions.append(("Log", conditions["Log_Member"]))
#     # Policy 12
#     if role == "Subtenant" and resource == "Document":
#         outcomes_conditions.append(("Deny", "Any"))
#     # Policy 13
#     if role == "Tenant" and resource == "Monitoring Data" and action == "Access":
#         outcomes_conditions.append(("Allow", conditions["Allow_Tenant_Access"]))
#     # Policy 14
#     if (
#         role == "Admin"
#         and resource == "Tenant"
#         and action in ["Create", "Manage Configuration"]
#     ):
#         outcomes_conditions.append(("Allow", conditions["Allow_Admin_Create"]))
#     # Policy 15
#     if role == "Admin" and resource == "Document" and action == "Read Meta-Data":
#         outcomes_conditions.append(("Allow", conditions["Allow_Admin_Read_Meta"]))
#     # Policy 16
#     if resource == "Document" and action == "Read":
#         outcomes_conditions.append(("Deny", conditions["Deny_Confidential"]))

#     if not outcomes_conditions:
#         outcomes_conditions.append(("Deny", "No matching policy"))

#     outcomes_map = {
#         outcome: [] for outcome in set([oc for oc, _ in outcomes_conditions])
#     }
#     for outcome, condition in outcomes_conditions:
#         outcomes_map[outcome].append(condition)

#     outcome = random.choice(list(outcomes_map.keys()))
#     condition = "; ".join(
#         random.sample(
#             outcomes_map[outcome], random.randint(1, len(outcomes_map[outcome]))
#         )
#     )
#     condition = "; ".join(
#         set(cond for cond in map(str.strip, condition.split(";")) if cond)
#     )

#     return outcome, condition

# Function to determine outcome and condition based on role, resource, action
def evaluate_access(role, resource, action):
    # Mapping policies to determine outcome and condition
    # Policy 1
    if role == 'Member' and resource == 'Document' and action == 'Send':
        return 'Allow', conditions['Allow_Send']
    # Policy 2
    elif role == 'Member' and resource == 'Action' and action == 'Bill':
        return 'Allow', conditions['Allow_Bill']
    # Policy 3
    elif role == 'User':
        return 'Log', conditions['Log_User']
    # Policy 4
    elif role == 'Member' and resource == 'Document' and action == 'Search':
        return 'Allow', conditions['Allow_Search']
    # Policy 5
    elif role == 'Member' and resource == 'Document' and action == 'View Meta-Information':
        return 'Allow', conditions['Allow_View_Meta']
    # Policy 6
    elif role == 'Member' and resource == 'Document' and action == 'Read':
        return 'Allow', conditions['Allow_Read']
    # Policy 7
    elif role == 'Member' and resource == 'Tenant Configuration' and action == 'Access':
        return 'Allow', conditions['Allow_Tenant_Config']
    # Policy 8
    elif role == 'Member' and resource == 'Document' and action == 'Delegate Read and Configuration Management':
        return 'Allow', conditions['Allow_Delegate_4w']
    # Policy 9
    elif role == 'Member' and resource == 'Document' and action == 'Delegate Read and Configuration Management':
        return 'Allow', conditions['Allow_Delegate_12w']
    # Policy 10
    elif role == 'Member' and resource == 'Document' and action == 'Read Meta-Data':
        return 'Allow', conditions['Allow_Read_Meta']
    # Policy 11
    elif role == 'Member':
        return 'Log', conditions['Log_Member']
    # Policy 12
    elif role == 'Subtenant' and resource == 'Document':
        return 'Deny', 'Any'
    # Policy 13
    elif role == 'Tenant' and resource == 'Monitoring Data' and action == 'Access':
        return 'Allow', conditions['Allow_Tenant_Access']
    # Policy 14
    elif role == 'Admin' and resource == 'Tenant' and action in ['Create', 'Manage Configuration']:
        return 'Allow', conditions['Allow_Admin_Create']
    # Policy 15
    elif role == 'Admin' and resource == 'Document' and action == 'Read Meta-Data':
        return 'Allow', conditions['Allow_Admin_Read_Meta']
    # Policy 16
    elif resource == 'Document' and action == 'Read':
        return 'Deny', conditions['Deny_Confidential']
    else:
        # Default outcome
        return 'Deny', 'No matching policy'

# Function to generate a single log entry
def generate_log_entry(user_id):
    # Randomly select role, resource, action
    role = random.choice(roles)
    resource = random.choice(resources)
    action = random.choice(actions) if resource != "Any" else "Any"

    # Evaluate access based on ABAC policies
    outcome, condition = evaluate_access(role, resource, action)
    

    if resource == "Any":
        resource = random.choice([res for res in resources if res != "Any"])
    if action == "Any":
        action = random.choice([act for act in actions if act != "Any"])

    # Create log entry
    log_entry = {
        "UserID": user_id,
        "Role": role,
        "Resource": resource,
        "Action": action,
        "Outcome": outcome,
        "Conditions": condition,
    }

    return log_entry


# Function to generate multiple log entries
def generate_access_log(num_entries):
    log_entries = []
    
    percentage_split = [0.8, 0.2, 0.0]
    max_counts = {outcome: int(num_entries * perc) for outcome, perc in zip(outcomes, percentage_split)}
    current_counts = {access: 0 for access in outcomes}

    while sum(current_counts.values()) < num_entries:
        user_id = str(uuid4())
        log_entry = generate_log_entry(user_id)
        outcome = log_entry["Outcome"]
        if current_counts[outcome] >= max_counts[outcome]:
            continue
        log_entries.append(log_entry)
        current_counts[outcome] += 1

    random.shuffle(log_entries)

    return log_entries


# Function to save log entries to a CSV file
def save_to_csv(log_entries, filename="access_log.csv"):
    fieldnames = [
        "UserID",
        "Role",
        "Resource",
        "Action",
        "Outcome",
        "Conditions",
    ]
    with open(filename, mode="w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for entry in log_entries:
            writer.writerow(entry)

    print(f"Access log saved to {filename}")


# Main execution
if __name__ == "__main__":
    random.seed(0)  # Set seed for reproducibility
    NUM_ENTRIES = 10000  # Change this value for more entries
    START_DATETIME = datetime(2024, 4, 1, 8, 0, 0)  # Starting timestamp

    access_log = generate_access_log(NUM_ENTRIES)
    save_to_csv(access_log)
