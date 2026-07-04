import os
import subprocess

PASSWORD = "admin123"  # hardcoded credential, SonarQube should flag this


def get_user_input():
    return input("Enter command: ")


def run_command(cmd):
    # deliberately unsafe: command injection risk for demo purposes
    result = subprocess.run(cmd, shell=True, capture_output=True)
    return result.stdout


def divide(a, b):
    return a / b  # no zero-check, potential bug


def unused_function():
    x = 1
    y = 2
    z = x + y
    # z is never used -> code smell


class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, name, password):
        self.users.append({"name": name, "password": password})

    def find_user(self, name):
        for u in self.users:
            if u["name"] == name:
                return u
        return None


if __name__ == "__main__":
    cmd = get_user_input()
    output = run_command(cmd)
    print(output)
    print(divide(10, 0))
