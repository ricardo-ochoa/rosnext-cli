import sys

from rosnext_cli.commands.create import create_project_interactive


def print_help():
    print(
        """
RosNext CLI

Usage:
  rosnext <command> [options]

Commands:
  create <project_name>   Create a new RosNext project
  --help, -h              Show this help message
  --version               Show CLI version
        """.strip()
    )


def main():
    args = sys.argv[1:]

    if not args or args[0] in ("--help", "-h"):
        print_help()
        return

    if args[0] == "--version":
        print("rosnext-cli 0.1.0")
        return

    if args[0] == "create":
        project_name = args[1] if len(args) > 1 else None
        create_project_interactive(project_name)
        return

    print(f"[RosNext] Unknown command: {args[0]}")
    print_help()
    sys.exit(1)


if __name__ == "__main__":
    main()