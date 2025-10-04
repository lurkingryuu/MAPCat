import csv
import random
import re
from datetime import datetime, timedelta

# ------------------------------
# Policy Parsing and Representation
# ------------------------------

class Policy:
    def __init__(self, policy_id, label, role, resource, action, condition):
        self.policy_id = policy_id
        self.label = label
        self.role = role
        self.resource = resource
        self.action = action
        self.condition = condition

    def __repr__(self):
        return (f"Policy(ID={self.policy_id}, Label={self.label}, Role={self.role}, "
                f"Resource={self.resource}, Action={self.action}, Condition={self.condition})")

def parse_policy_file(file_path):
    policies = []
    policy_pattern = re.compile(r'(\d+):\s*(.*)')
    attribute_pattern = re.compile(r'\(([^:]+):\s*([^)]+)\)')

    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue  # Skip empty lines
            policy_match = policy_pattern.match(line)
            if not policy_match:
                print(f"Skipping invalid policy line: {line}")
                continue
            policy_id = int(policy_match.group(1))
            attributes_str = policy_match.group(2)
            attributes = dict(attribute_pattern.findall(attributes_str))

            # Extract attributes with defaults
            label = attributes.get('Label', 'Undefined').strip()
            role = attributes.get('Role', 'Any').strip()
            resource = attributes.get('Resource', 'Any').strip()
            action = attributes.get('Action', 'Any').strip()
            condition = attributes.get('Condition', 'None').strip()

            policy = Policy(policy_id, label, role, resource, action, condition)
            policies.append(policy)
    return policies

# ------------------------------
# Access Log Generation
# ------------------------------

def generate_access_log(policies, num_entries, start_datetime):
    log_entries = []
    current_time = start_datetime

    for i in range(1, num_entries + 1):
        # Randomly select a policy
        policy = random.choice(policies)

        # Generate UserID
        user_id = f'U{random.randint(1, random.randint(1, num_entries)):03}'

        # Assign Role, Resource, Action based on policy
        role = policy.role
        resource = policy.resource
        action = policy.action

        # Handle 'Any' in Resource or Action
        if resource == 'Any':
            resource = random.choice(['Document', 'Action', 'Tenant Configuration', 'Monitoring Data', 'Any'])
        if action == 'Any':
            action = random.choice(['Send', 'Bill', 'Log', 'Search', 'View Meta-Information', 'Read',
                                    'Delegate Read and Configuration Management', 'Access', 'Create', 'Manage Configuration'])

        # Determine Outcome and Conditions
        outcome = policy.label
        conditions = policy.condition

        # Handle special labels
        if outcome.lower() == 'bill':
            outcome = 'Allow'
        elif outcome.lower() == 'log':
            outcome = 'Log'
        elif outcome.lower() == 'deny':
            outcome = 'Deny'

        # Format timestamp
        timestamp = current_time.strftime('%Y-%m-%d %H:%M:%S')

        # Create log entry
        log_entry = {
            'Timestamp': timestamp,
            'UserID': user_id,
            'Role': role,
            'Resource': resource,
            'Action': action,
            'Outcome': outcome,
            'Conditions': conditions
        }
        log_entries.append(log_entry)

        # Increment time by random seconds (1 to 300)
        current_time += timedelta(seconds=random.randint(1, 300))

    return log_entries

# ------------------------------
# Save Logs to CSV
# ------------------------------

def save_to_csv(log_entries, filename='access_log.csv'):
    fieldnames = ['Timestamp', 'UserID', 'Role', 'Resource', 'Action', 'Outcome', 'Conditions']
    with open(filename, mode='w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for entry in log_entries:
            writer.writerow(entry)

    print(f"Access log saved to {filename}")

# ------------------------------
# Main Execution
# ------------------------------

def main():
    import argparse

    parser = argparse.ArgumentParser(description="Generate Access Logs Based on ABAC Policies")
    parser.add_argument('--policy_file', type=str, default='policies.txt', help='Path to the policy text file')
    parser.add_argument('--num_entries', type=int, default=100, help='Number of log entries to generate')
    parser.add_argument('--start_datetime', type=str, default='2024-04-01 08:00:00', help='Starting timestamp (YYYY-MM-DD HH:MM:SS)')
    parser.add_argument('--output_file', type=str, default='access_log.csv', help='Output CSV file name')

    args = parser.parse_args()

    # Parse policies
    policies = parse_policy_file(args.policy_file)
    print(f"Parsed {len(policies)} policies.")

    from pprint import pprint
    pprint(policies)

    # Parse start datetime
    try:
        start_datetime = datetime.strptime(args.start_datetime, '%Y-%m-%d %H:%M:%S')
    except ValueError:
        print("Invalid start_datetime format. Use YYYY-MM-DD HH:MM:SS")
        return

    # Generate access log
    access_log = generate_access_log(policies, args.num_entries, start_datetime)

    # Save to CSV
    save_to_csv(access_log, args.output_file)

if __name__ == "__main__":
    main()

