#!/usr/bin/env python3
from os import environ
from dotenv import load_dotenv

load_dotenv(".env")


def cli():
    try:
        main()
    except KeyboardInterrupt:
        print("\nTerminated by user.")


def main():
    message = f"Project {environ.get('APP_NAME')} was installed successfully!"
    print(message)


if __name__ == "__main__":
    cli()
