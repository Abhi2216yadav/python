import smtplib

# Example use
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login("ay7712129@gmail.com", "[kingabhi@46]")
server.sendmail("ay7712129@gmail.com", "to_abhay189992@gmail.com", "Hello from Python!")
server.quit()
