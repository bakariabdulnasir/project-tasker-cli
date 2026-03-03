import argparse
from rich.console import Console
from rich.table import Table
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

console = Console()

def add_user(args):
    data = load_data()
    user = User(args.name, args.email)
    data["users"].append(user.to_dict())
    save_data(data)
    console.print("[green]User added successfully![/green]")

def list_users(args):
    data = load_data()
    table = Table(title="Users")

    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(user["_id"], user["name"], user["email"])

    console.print(table)

def main():
    parser = argparse.ArgumentParser(description="Project Tracker CLI")
    subparsers = parser.add_subparsers()

    # Add user command
    parser_add_user = subparsers.add_parser("add-user")
    parser_add_user.add_argument("--name", required=True)
    parser_add_user.add_argument("--email", required=True)
    parser_add_user.set_defaults(func=add_user)

    # List users
    parser_list_users = subparsers.add_parser("list-users")
    parser_list_users.set_defaults(func=list_users)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()