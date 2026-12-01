
def validate_password(password):

    if len(password) < 8:
        print("Password mein minimum 8 characters hone chahiye!")
        return False

    if not any(char.isupper() for char in password):
        print("Password mein kam se kam ek capital letter hona chahiye!")
        return False

    if not any(char.islower() for char in password):
        print("Password mein kam se kam ek Small letter hona chahiye!")
        return False

    if not any(char.isdigit() for char in password):
        print("Password mein kam se kam ek number hona chahiye!")
        return False

    return True
