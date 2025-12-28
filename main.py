'''
My automated wisher project

1) I imported the relevant modules I wanted to use first

2) I created a constant variable name PLACEHOLDER, because I will want to replace the item
in that variable later

3) I read the CSV file so as get the relevant address I will be sending to

4) I used a relatively simple method to solve this project, as the project did not require me
to send to multiple emails. If it did, I would have converted the data in the CSV
into dictionaries

5) The date I used as the birthday date was the day I completed this project
'''

from datetime import date
import pandas
import random
import smtplib
PLACEHOLDER = "[NAME]"


#reading the CSV
birthday_data = pandas.read_csv("birthdays.csv")

# converting to dictionary - I will use the method of converting to a dictionary if I later want
# to expand the code to send to more than one email
#birthday_data_dict = birthday_data.to_dict(orient='records')

#getting birthday day and month and celebrant items
birth_month = birthday_data.month.item()
birth_day = birthday_data.day.item()
celebrant = birthday_data.name.item()

# setting the day (today)
today = date.today()


# Creating a list of the possible letters to pick from, so that I will
# use random to select anyone later
possible_letters = ["letter_1.txt", "letter_2.txt", "letter_3.txt"]
letter_of_choice = random.choice(possible_letters)

# reading the chosen file and replacing the ["Name"] placeholder
with open(f"letter_templates/{letter_of_choice}") as file:
    reading = file.read()
    reading2 = reading.replace(PLACEHOLDER, celebrant)


# Bringing on smtp now

my_email = 'femisplayground@gmail.com'
password = "rbhr pods cgul lflv"


with smtplib.SMTP("smtp.gmail.com", 587) as connection:
    connection.starttls()
    connection.login(user = my_email, password = password )
    connection.sendmail(
        from_addr=my_email,
        to_addrs=birthday_data.email.item(),
        msg = f"Subject: Happy Birthday\n\n{reading2}"


    )


