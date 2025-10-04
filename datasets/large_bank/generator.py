import random
import datetime
from dataclasses import dataclass, field
from typing import List, Optional
from faker import Faker
import pandas as pd
import argparse

random.seed(42)
Faker.seed(42)
fake = Faker()


@dataclass
class PolicyRule:
    number: int
    label: str
    roles: List[str]
    operations: List[str]
    resources: List[str]
    condition: Optional[str] = None
    effect: str = "Allow"  # Default effect


@dataclass
class User:
    name: str
    roles: List[str]
    department: Optional[str] = None
    supervisor: Optional[str] = None
    subtenant: Optional[str] = None
    bank_office: Optional[str] = None
    insurance_customer: bool = False
    savings_account: bool = False


@dataclass
class LogEntry:
    timestamp: str
    user: str
    roles: List[str]
    operation: str
    resource: str
    outcome: str
    policy_rule: Optional[int] = None


class AccessLogGenerator:
    def __init__(self, num_users: int = 50):
        self.roles = self._initialize_roles()
        self.policies = self._initialize_policies()
        self.resources = self._initialize_resources()
        self.operations = self._initialize_operations()
        self.users = self._initialize_users(num_users)
        self.user_lookup = {user.name: user for user in self.users}

    def _initialize_roles(self) -> List[str]:
        return [
            "Authenticated user",
            "Supervisor",
            "Supervisee",
            "Project member",
            "Subtenant member",
            "Sales department member",
            "Senior sales department member",
            "Automated services of ICT department",
            "ICT department member",
            "Payroll responsible employee",
            "Senior bank office manager",
            "Bank office manager",
            "HR department member",
            "Senior IT department member",
            "Customer care office member",
            "Bank office personnel",
            "Insurance agents of bank office",
            "Secretary",
            "Office director",
        ]

    def _initialize_policies(self) -> List[PolicyRule]:
        return [
            PolicyRule(
                1,
                "Allow Authenticated user send/receive always",
                ["Authenticated user"],
                ["send", "receive"],
                [
                    "Emails",
                    "Documents",
                    "Customers",
                    "Invoices",
                    "Banking notes",
                    "Paychecks",
                    "Sales offers",
                    "Insurances",
                    "Savings accounts",
                    "Manual billing",
                    "Traffic fines",
                    "Users",
                    "Subtenants",
                    "Paycheck documents",
                    "Banking notes status",
                ],
                None,
                "Allow",
            ),
            PolicyRule(
                2,
                "Allow Supervisor read Documents when supervisee is sender",
                ["Supervisor"],
                ["read"],
                ["Documents"],
                "supervisee is the document sender",
                "Allow",
            ),
            PolicyRule(
                3,
                "Deny Supervisee read Documents when supervisor is sender",
                ["Supervisee"],
                ["read"],
                ["Documents"],
                "supervisor is the document sender",
                "Deny",
            ),
            PolicyRule(
                4,
                "Allow Project member to read Documents when project-related",
                ["Project member"],
                ["read"],
                ["Documents"],
                "project-related",
                "Allow",
            ),
            PolicyRule(
                5,
                "Allow Subtenant member to send Customers when recipient is a customer of the subtenant",
                ["Subtenant member"],
                ["send"],
                ["Customers"],
                "recipient is a customer of the subtenant",
                "Allow",
            ),
            PolicyRule(
                6,
                "Allow Sales department member to send, view, search Invoices when sender is sales department member",
                ["Sales department member"],
                ["send", "view", "search"],
                ["Invoices"],
                "sender is a sales department member",
                "Allow",
            ),
            PolicyRule(
                7,
                "Allow Automated services of ICT department to send Banking notes",
                ["Automated services of ICT department"],
                ["send"],
                ["Banking notes"],
                None,
                "Allow",
            ),
            PolicyRule(
                8,
                "Allow ICT department member to view Banking notes status when responsible for banking notes",
                ["ICT department member"],
                ["view"],
                ["Banking notes status"],
                "responsible for banking notes",
                "Allow",
            ),
            PolicyRule(
                9,
                "Allow Payroll responsible employee to send Paychecks restricted to department members and 20th-25th of each month",
                ["Payroll responsible employee"],
                ["send"],
                ["Paychecks"],
                "restricted to department members and 20th-25th of each month",
                "Allow",
            ),
            PolicyRule(
                10,
                "Allow Payroll responsible employee to read Paycheck documents when receiver of the paycheck",
                ["Payroll responsible employee"],
                ["read"],
                ["Paycheck documents"],
                "receiver of the paycheck",
                "Allow",
            ),
            PolicyRule(
                11,
                "Allow Sales department member to send Sales offers on weekdays between 07:00-19:00",
                ["Sales department member"],
                ["send"],
                ["Sales offers"],
                "weekday operations between 07h00-19h00",
                "Allow",
            ),
            PolicyRule(
                12,
                "Allow Senior sales department member to send Sales offers to all customers at once",
                ["Senior sales department member"],
                ["send"],
                ["Sales offers"],
                "all customers at once",
                "Allow",
            ),
            PolicyRule(
                13,
                "Allow Sales department member to send Insurances when recipients are insurance customers",
                ["Sales department member"],
                ["send"],
                ["Insurances"],
                "recipients are insurance customers",
                "Allow",
            ),
            PolicyRule(
                14,
                "Allow Sales department member to send Savings accounts when recipients own savings accounts",
                ["Sales department member"],
                ["send"],
                ["Savings accounts"],
                "recipients own savings accounts",
                "Allow",
            ),
            PolicyRule(
                15,
                "Allow Bank office manager to send Documents when responsible for specific bank office",
                ["Bank office manager"],
                ["send"],
                ["Documents"],
                "responsible for specific bank office",
                "Allow",
            ),
            PolicyRule(
                16,
                "Allow Senior bank office manager to send Documents to all bank offices at once",
                ["Senior bank office manager"],
                ["send"],
                ["Documents"],
                "to all bank offices at once",
                "Allow",
            ),
            PolicyRule(
                17,
                "Allow HR department member to create Users",
                ["HR department member"],
                ["create"],
                ["Users"],
                None,
                "Allow",
            ),
            PolicyRule(
                18,
                "Allow Senior IT department member to create Subtenants with Senior Management approval",
                ["Senior IT department member"],
                ["create"],
                ["Subtenants"],
                "Senior Management approval",
                "Allow",
            ),
            PolicyRule(
                19,
                "Allow Customer care office member to view Traffic fines",
                ["Customer care office member"],
                ["view"],
                ["Traffic fines"],
                None,
                "Allow",
            ),
            PolicyRule(
                20,
                "Allow Customer care office member to create Manual billing",
                ["Customer care office member"],
                ["create"],
                ["Manual billing"],
                None,
                "Allow",
            ),
            PolicyRule(
                21,
                "Allow Bank office personnel to read Documents restricted to secretary and office director",
                ["Bank office personnel"],
                ["read"],
                ["Documents"],
                "restricted to secretary, office director",
                "Allow",
            ),
            PolicyRule(
                22,
                "Allow Insurance agents of bank office to send Customers when insurance customers of bank office",
                ["Insurance agents of bank office"],
                ["send"],
                ["Customers"],
                "insurance customers of bank office",
                "Allow",
            ),
            # Additional Deny Policies to help create 20% Deny
            PolicyRule(
                23,
                "Deny any user to delete Documents",
                self.roles,  # Applies to all roles
                ["delete"],
                ["Documents"],
                None,
                "Deny",
            ),
            PolicyRule(
                24,
                "Deny Sales department member to create Users",
                ["Sales department member"],
                ["create"],
                ["Users"],
                None,
                "Deny",
            ),
        ]

    def _initialize_resources(self) -> List[str]:
        return [
            "Emails",
            "Documents",
            "Customers",
            "Invoices",
            "Banking notes",
            "Paychecks",
            "Sales offers",
            "Insurances",
            "Savings accounts",
            "Manual billing",
            "Traffic fines",
            "Users",
            "Subtenants",
            "Paycheck documents",
            "Banking notes status",
        ]

    def _initialize_operations(self) -> List[str]:
        return ["send", "receive", "read", "view", "create", "search", "delete"]

    def _initialize_users(self, num_users: int) -> List[User]:
        users = []
        departments = {
            "Sales": ["Sales department member", "Senior sales department member"],
            "ICT": [
                "Automated services of ICT department",
                "ICT department member",
                "Senior IT department member",
            ],
            "Payroll": ["Payroll responsible employee"],
            "Banking": [
                "Bank office manager",
                "Senior bank office manager",
                "Bank office personnel",
                "Insurance agents of bank office",
            ],
            "HR": ["HR department member"],
            "Customer Care": ["Customer care office member"],
            "Supervision": ["Supervisor", "Supervisee"],
            "Project": ["Project member"],
            "Subtenant": ["Subtenant member"],
            "Administration": ["Secretary", "Office director"],
        }

        bank_offices = ["North Branch", "South Branch", "East Branch", "West Branch"]
        subtenants = ["Subtenant A", "Subtenant B", "Subtenant C"]

        # Create supervisors and supervisees
        supervisors = [
            self._create_user_with_roles("Supervisor"),
            self._create_user_with_roles("Supervisee"),
        ]
        users.extend(supervisors)

        # Create additional users
        for _ in range(num_users - len(users)):
            department = random.choice(list(departments.keys()))
            role = random.choice(departments[department])
            user = self._create_user_with_roles(role, department=department)

            # Assign bank office if applicable
            if "Bank office" in role or "Insurance agents of bank office" in role:
                user.bank_office = random.choice(bank_offices)

            # Assign subtenant if applicable
            if "Subtenant member" in role:
                user.subtenant = random.choice(subtenants)

            # Randomly assign insurance customer
            if "Insurance agents of bank office" in role:
                user.insurance_customer = True

            # Randomly assign savings account ownership
            if "Sales department member" in role or "Senior sales department member" in role:
                user.savings_account = random.choice([True, False])

            # Assign secretary or office director roles
            if role in ["Secretary", "Office director"]:
                user.department = "Administration"

            users.append(user)

        # Ensure at least one user per role
        for role in self.roles:
            if not any(role in user.roles for user in users):
                user = self._create_user_with_roles(role)
                # Assign bank office if applicable
                if "Bank office" in role or "Insurance agents of bank office" in role:
                    user.bank_office = random.choice(bank_offices)
                # Assign subtenant if applicable
                if "Subtenant member" in role:
                    user.subtenant = random.choice(subtenants)
                users.append(user)

        return users

    def _create_user_with_roles(
        self,
        role: str,
        supervisor: Optional[str] = None,
        department: Optional[str] = None,
    ) -> User:
        name = fake.name()
        return User(
            name=name,
            roles=[role],
            department=department,
            supervisor=supervisor,
        )

    def generate_log(self, num_entries: int) -> List[LogEntry]:
        log = []
        allow_count = 0
        deny_count = 0
        target_allow = int(1 * num_entries)
        target_deny = num_entries - target_allow
        
        for _ in range(num_entries):
            # Decide outcome based on remaining Allow/Deny quota
            if allow_count < target_allow and deny_count < target_deny:
                outcome_decision = random.choices(
                    ["Allow", "Deny"], weights=[100, 0], k=1
                )[0]
            elif allow_count < target_allow:
                outcome_decision = "Allow"
            else:
                outcome_decision = "Deny"

            timestamp = self._random_timestamp()
            user = random.choice(self.users)

            # Filter operations and resources based on user's roles
            possible_policies = [
                policy
                for policy in self.policies
                if set(user.roles).intersection(set(policy.roles))
            ]

            if not possible_policies:
                # If no policies apply, skip to next iteration
                continue

            # Select a policy based on desired outcome distribution
            if outcome_decision == "Allow":
                allow_policies = [
                    policy for policy in possible_policies if policy.effect == "Allow"
                ]
                if allow_policies:
                    policy = random.choice(allow_policies)
                else:
                    # Fallback to Deny if no Allow policies are available
                    deny_policies = [
                        policy for policy in possible_policies if policy.effect == "Deny"
                    ]
                    if deny_policies:
                        policy = random.choice(deny_policies)
                        outcome_decision = "Deny"
                    else:
                        continue  # No applicable policy
            else:
                deny_policies = [
                    policy for policy in possible_policies if policy.effect == "Deny"
                ]
                if deny_policies:
                    policy = random.choice(deny_policies)
                else:
                    # Fallback to Allow if no Deny policies are available
                    allow_policies = [
                        policy for policy in possible_policies if policy.effect == "Allow"
                    ]
                    if allow_policies:
                        policy = random.choice(allow_policies)
                        outcome_decision = "Allow"
                    else:
                        continue  # No applicable policy

            # Select operation and resource from the policy
            operation = random.choice(policy.operations)
            resource = random.choice(policy.resources)

            # Evaluate condition
            condition_met = self._evaluate_condition(
                policy.condition, policy, user, operation, resource
            )

            # Determine final outcome
            if condition_met:
                outcome = policy.effect
            else:
                # If condition not met, decide based on desired distribution
                # If originally intended to Allow, but condition not met, set to Deny
                # Vice versa for Deny
                outcome = "Deny" if outcome_decision == "Allow" else "Allow"

            # Update counts
            if outcome == "Allow":
                allow_count += 1
            else:
                deny_count += 1

            # Append log entry
            log.append(
                LogEntry(
                    timestamp=timestamp,
                    user=user.name,
                    roles=user.roles,
                    operation=operation,
                    resource=resource,
                    outcome=outcome,
                    policy_rule=policy.number,
                )
            )

        return log

    def _random_timestamp(self) -> str:
        start_date = datetime.datetime.now() - datetime.timedelta(days=365)
        random_date = start_date + datetime.timedelta(
            seconds=random.randint(0, 365 * 24 * 60 * 60)
        )
        return random_date.strftime("%Y-%m-%d %H:%M:%S")

    def _evaluate_condition(
        self,
        condition: Optional[str],
        policy: PolicyRule,
        user: User,
        operation: str,
        resource: str,
    ) -> bool:
        if not condition:
            return True  # No condition means always applicable

        condition = condition.lower()

        # Implement condition checks based on policy conditions
        if "supervisee is the document sender" in condition:
            # Placeholder logic: 50% chance
            return random.choice([True, False])

        elif "supervisor is the document sender" in condition:
            # Check if the user's supervisor is the sender
            # Since sender is the user themselves, this condition might need more context
            # Placeholder: assume False
            return False

        elif "project-related" in condition:
            # Placeholder logic: 70% chance it's project-related
            return random.random() < 0.7

        elif "recipient is a customer of the subtenant" in condition:
            # Placeholder logic: 60% chance
            return user.subtenant is not None and random.random() < 0.6

        elif "sender is a sales department member" in condition:
            return "Sales department member" in user.roles or "Senior sales department member" in user.roles

        elif "responsible for banking notes" in condition:
            # Placeholder logic: assume ICT department members are responsible
            return "ICT department member" in user.roles

        elif "restricted to department members and 20th-25th of each month" in condition:
            today = datetime.datetime.now().day
            current_day = today
            return (
                20 <= current_day <= 25
                and any(
                    role in user.roles
                    for role in ["Payroll responsible employee"]
                )
            )

        elif "receiver of the paycheck" in condition:
            # Placeholder logic: 70% chance
            return random.random() < 0.7

        elif "weekday operations between 07h00-19h00" in condition:
            now = datetime.datetime.now()
            return now.weekday() < 5 and 7 <= now.hour < 19

        elif "all customers at once" in condition:
            return "Senior sales department member" in user.roles

        elif "recipients are insurance customers" in condition:
            return user.insurance_customer

        elif "recipients own savings accounts" in condition:
            return user.savings_account

        elif "to all bank offices at once" in condition:
            return "Senior bank office manager" in user.roles

        elif "senior management approval" in condition:
            return "Senior IT department member" in user.roles

        elif "restricted to secretary, office director" in condition:
            return any(
                role in user.roles for role in ["Secretary", "Office director"]
            )

        elif "insurance customers of bank office" in condition:
            return user.insurance_customer and user.bank_office is not None

        else:
            return False  # Default to not meeting the condition

    def export_log_to_csv(
        self, log: List[LogEntry], filename: str = "access_log.csv"
    ):
        data = [
            {
                "Timestamp": entry.timestamp,
                "User": entry.user,
                "Roles": ", ".join(entry.roles),
                "Operation": entry.operation,
                "Resource": entry.resource,
                "Outcome": entry.outcome,
                "Policy Rule": entry.policy_rule if entry.policy_rule else "N/A",
            }
            for entry in log
        ]

        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"Access log exported to {filename}")

    def print_log(self, log: List[LogEntry], num_entries: int = 10):
        print(
            f"{'Timestamp':<19} | {'User':<20} | {'Roles':<40} | {'Operation':<10} | {'Resource':<25} | {'Outcome':<6} | {'Policy Rule':<12}"
        )
        print("-" * 130)
        for entry in log[:num_entries]:
            roles = ", ".join(entry.roles)
            print(
                f"{entry.timestamp:<19} | {entry.user:<20} | {roles:<40} | {entry.operation:<10} | {entry.resource:<25} | {entry.outcome:<6} | {str(entry.policy_rule):<12}"
            )
        if len(log) > num_entries:
            print(f"... and {len(log) - num_entries} more entries.")


def main():
    epilog = """Example Usage:

    python %(prog)s --num_users 50 --num_entries 100
    python %(prog)s --num_users 5000 --num_entries 10000 --save_csv
    """

    parser = argparse.ArgumentParser(
        description="Access Log Generator based on Access Control Policies.",
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--num_users", type=int, default=50, help="Number of users to generate."
    )
    parser.add_argument(
        "--num_entries",
        type=int,
        default=100,
        help="Number of log entries to generate.",
    )
    parser.add_argument(
        "--save_csv", action="store_true", help="Save the access log to a CSV file."
    )
    parser.add_argument(
        "--csv_filename",
        type=str,
        default="access_log.csv",
        help="Filename for the CSV output.",
    )
    args = parser.parse_args()

    generator = AccessLogGenerator(num_users=args.num_users)
    access_log = generator.generate_log(num_entries=args.num_entries)

    generator.print_log(access_log, num_entries=10)
    if args.save_csv:
        generator.export_log_to_csv(access_log, filename=args.csv_filename)


if __name__ == "__main__":
    main()
