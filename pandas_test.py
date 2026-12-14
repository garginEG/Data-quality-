import pandas as pd

users = [
    {"id": 1, "email": "user1@mail.ru", "age": 25},
    {"id": 2, "email": "user2mail.ru", "age": 30},         
    {"id": 3, "email": "user3@mail.ru", "age": "twenty"},  
    {"id": 4, "email": "user4@mail.ru"},                   
    {"id": 5, "email": "", "age": 17},                     
    {"id": 6, "email": "user6@mail.ru", "age": 40},
    {"id": 6, "email": "user6_duplicate@mail.ru", "age": 22}, 
    {"id": 7, "email": "user7@yandex.ru", "age": 19}
]

df = pd.DataFrame(users)

a = df[['id', 'email', 'age']]
b = df.shape
c = df.columns
d = df.dtypes
email = df['email']
email_age = df[['email', 'age']]

print(a)
print(b)
print(c)
print(d)
print(email)
print(email_age)