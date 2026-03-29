import time
import datetime
import random

correct_password = "realpassword"

password_list = ["123456", "password", "shriram", "shri@123", "realpassword", "fakepassword"]

def generate_ip():
    return f"192.168.1.{random.randint(1,255)}"

def log_result(message):

    current_time = datetime.datetime.now()
    ip = generate_ip()

    log_line = f"{current_time} | IP: {ip} | {message}\n"

    with open("attack_log.txt", "a") as file:
        file.write(log_line)


def brute_force_attack():

    start_time = time.time()   # attack start timer

    print("Starting brute force attack simulation...\n")

    attempt = 1

    for password in password_list:

        print(f"Attempt {attempt}: Trying password -> {password}")

        log_result(f"Attempt {attempt}: Tried password '{password}'")

        time.sleep(1)

        if password == correct_password:

            print("\nPassword cracked!")
            print("Correct password:", password)

            log_result(f"SUCCESS: Password cracked -> {password}")

            break

        attempt += 1

    else:
        print("\nAttack failed.")
        log_result("FAILED: Password not cracked")

    end_time = time.time()   # attack end timer

    total_time = end_time - start_time

    print(f"\nAttack completed in {total_time:.2f} seconds")

    log_result(f"Attack completed in {total_time:.2f} seconds")


brute_force_attack()