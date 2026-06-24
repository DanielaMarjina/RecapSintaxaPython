numbers = [1, 2, 3, 4, 5]
print(sum(numbers))


def nr_pare():
    for number in numbers:
        if number % 2 == 0:
            print(number)


nr_pare()

student = {"name": "Daniela", "age": 21, "city": "Suceava"}

print(student)

for value in student.values():
    print(value)


def is_even(number):
    return number % 2 == 0


if is_even(8):
    print("Even")

users = [
    {"id": 1, "name": "Ana", "age": 19},
    {"id": 2, "name": "Ion", "age": 17},
    {"id": 3, "name": "Maria", "age": 22},
]


def get_user_by_id(user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return None


print("get")
print(get_user_by_id(2))

print("utilizatori majori")


def olderThan18(user):
    return user["age"] > 18


def get_adults():
    adults = []

    for user in users:
        if user["age"] > 18:
            adults.append(user)

    return adults


print(get_adults())

print("post")


def add_user(id, name, age):
    users.append({"id": id, "name": name, "age": age})


add_user(4, "Daniela", 21)

for user in users:
    print(user)


def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            break


print("delete")
delete_user(2)


def create_user(name, age):
    index = 0
    for user in users:
        if user["id"] > index:
            index = user["id"]

    index += 1

    new_user = {"id": index, "name": name, "age": age}

    users.append(new_user)

    return new_user


print("create")
created_user = create_user("Alex", 25)

print(created_user)


for user in users:
    print(user)


def get_average_age():
    total = 0

    for user in users:
        total += user["age"]

    return total / len(users)


print(get_average_age())
