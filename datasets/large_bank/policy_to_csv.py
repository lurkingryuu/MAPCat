import re
import csv

# Define the input and output file paths
input_file = 'policy.txt'
output_file = 'policy.csv'

# Define the CSV headers
headers = ['Policy Number', 'Label', 'Role', 'Operation', 'Resource', 'Condition', 'Time']

# Compile a regex pattern to extract key-value pairs within parentheses
# This pattern captures everything between '(' and ')', allowing commas within the value
pattern = re.compile(r'\(([^:]+):\s*([^)]+)\)')

# Initialize a list to hold all policy dictionaries
policies = []

with open(input_file, 'r', encoding='utf-8') as file:
    for line_num, line in enumerate(file, 1):
        line = line.strip()
        if not line:
            continue  # Skip empty lines

        # Split the line into policy number and the rest
        try:
            policy_num_part, attributes_part = line.split(':', 1)
            policy_number = policy_num_part.strip()
        except ValueError:
            print(f"Skipping invalid line {line_num} (no colon found): {line}")
            continue

        # Find all key-value pairs in the attributes part
        attributes = dict()
        for match in pattern.finditer(attributes_part):
            key = match.group(1).strip()
            value = match.group(2).strip()
            attributes[key] = value

        # Create a policy dictionary with default empty strings
        policy = {header: '' for header in headers}
        policy['Policy Number'] = policy_number

        # Map extracted attributes to the policy dictionary
        for key in ['Label', 'Role', 'Operation', 'Resource', 'Condition', 'Time']:
            if key in attributes:
                value = attributes[key]
                # For fields that can have multiple comma-separated values, replace commas with semicolons
                if key in ['Operation', 'Condition']:
                    # Split by comma and strip whitespace, then join with semicolon
                    value = '; '.join([item.strip() for item in value.split(',')])
                policy[key] = value

        policies.append(policy)

# Write the policies to the CSV file
with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=headers)
    writer.writeheader()
    for policy in policies:
        writer.writerow(policy)

print(f"Policies have been successfully written to {output_file}")
