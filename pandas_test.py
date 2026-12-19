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

a = df.head(5)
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

chek_df_id = df[df['id'] > 3]
chek_df_email = df[df['email'].str.contains('@')]
chek_df_age = df[df['age'].isna()]
chek_df_all = df[(df['id'] > 3) & (df['email'].str.contains('@'))]

print(chek_df_id)
print(chek_df_email)
print(chek_df_age)
print(chek_df_all)

group_id = df.groupby('id').size()
group_age_id = df.groupby('id')['age'].count()
check_id = group_id[group_id > 1]

print(group_id)
print(group_age_id)
print(check_id)