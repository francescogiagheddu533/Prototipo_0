from email_validator import validate_email, EmailNotValidError
import phonenumbers
from phonenumbers import NumberParseException
from database import session
from models import User
import datetime
from flask import jsonify 

def emailCheck(email):
    try:
        e = validate_email(email, check_deliverability=True)
        emailStandardFormat = e.normalized
        print("VALID email: " + emailStandardFormat)
        return True
    
    except EmailNotValidError as error:
        print("NOT VALID email: " + str(error))
        return False


def phoneNumberCheck(phoneNumber):
    try:
        parsed_number = phonenumbers.parse(phoneNumber, region="IT")
        if phonenumbers.is_valid_number(parsed_number):
            print("VALID phone number")
            return True
        else:
            print("NOT VALID phone number")
            return False
    except NumberParseException:
        print("NOT VALID FORMAT phone number")
        return False

def usernameCheck(usernameInput):
    if usernameInput != "" and usernameInput.count(" ") == 0:  # rimozione spazi all'inizio e alla fine della stringa
        databaseCheckUser = session.query(User).filter_by(username=usernameInput).first()
        try:
            databaseCheckUser.username
            print("NOT VALID username")
            return False
        except:
            print("VALID username")
            return True
    else:
        print("NOT VALID username: spazi vuoti o nessun username fornito")
        return False

def passwordCheck(password):
    if len(password) >= 5 and password.count(" ") == 0:
        print("VALID password")
        return True
    else:
        print("NOT VALID password")
        return False

def isOkDeliveryTime(deliveryTime):
    """
    Restituisce False se l'orario è precendente all'orario attuale, altrimenti restituisce true
    """
    nowTime = datetime.datetime.now().time()
    deliveryTime = datetime.datetime.strptime(deliveryTime, "%H:%M").time()

    if deliveryTime < nowTime:
        return False
    else:
        return True