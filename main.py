from collections import UserDict
from typing import Optional


class Field:
    
    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
   
    pass  


class Phone(Field):
    
    def __init__(self, value: str):
        if not self.validate(value):
            raise ValueError("Номер телефону має містити рівно 10 цифр.")
        super().__init__(value)

    @staticmethod
    def validate(phone: str) -> bool:
       
        return len(phone) == 10 and phone.isdigit()


class Record:
    
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones: list[Phone] = []

    def add_phone(self, phone_number: str) -> None:
       
        self.phones.append(Phone(phone_number))

    def remove_phone(self, phone_number: str) -> None:
        
        for phone in self.phones:
            if phone.value == phone_number:
                self.phones.remove(phone)
                return
        raise ValueError("Телефон не знайдено.")

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        
        for phone in self.phones:
            if phone.value == old_phone:
                
                phone.value = Phone(new_phone).value
                return
        raise ValueError("Старий телефон не знайдено.")

    def find_phone(self, phone_number: str) -> Optional[Phone]:
        
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def __str__(self) -> str:
        
        phones_str = '; '.join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict):
    
    def add_record(self, record: Record) -> None:
        
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        
        return self.data.get(name)

    def delete(self, name: str) -> None:
       
        if name in self.data:
            del self.data[name]


if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

        # Пошук конкретного телефону в записі John
        found_phone = john.find_phone("5555555555")
        if found_phone:
            print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

    # Видалення запису Jane
    book.delete("Jane")