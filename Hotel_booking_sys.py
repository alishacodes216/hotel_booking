import sys

print('-----Welcome to our hotel-------')
class Room:
    def __init__(self,room_no, room_type, price, is_available):
      self.room_no = room_no
      self.room_type = room_type
      self.price = price
      self.is_available = is_available


class Hotel:
    def __init__(self):
      self.rooms = {}
      self.bookings = {}
      self.customers = {}
    def menu(self):
        while True:
            print('1. Add Room')
            print('2. Show Room')
            print('3. Add Customer')
            print('4. Book Room')
            print('5. Cancel Booking')
            print('6. Exit')
            user_choice = input('enter your choice here: ')

            if user_choice == '1':
                self.add_room()
            elif user_choice == '2':
                self.show_room()
            elif user_choice == '3':
                self.add_customer()
            elif user_choice == '4':
                self.book_room()
            elif user_choice == '5':
                self.cancel_booking()
            elif user_choice == '6':
                sys.exit()

    def add_room(self):
        room_no = input('enter your room no: ')
        room_type = input('enter your room_type: ')
        price = input('enter your room price: ')

        self.rooms[room_no] = {'type': room_type, 'price': price, 'status': 'available'}
        print('Room added sucessfully!')

    def show_room(self):
        room_no = input('enter your room no: ')
        if not self.rooms:
            print('no rooms added yet!')
            return
        for room_no in self.rooms:
            info = self.rooms[room_no]
            print('Room',room_no, ":", info["type"], ".price: ", info["price"], ", status: ",info["status"])

    def add_customer(self):
        room_no = input('enter your room no: ')
        if room_no in self.rooms and self.rooms[room_no]["status"] == "available":
            self.rooms[room_no]["status"] = "booked"
            self.customers[input('enter contact: ')] = {
                  "name" : input('emter name: '),
                  "room_no" : room_no
            }
            print("customer added and room booked!")
        else:
            print('room not available!')

    def book_room(self):
        room_no = input('enter your room no: ')
        if room_no in self.rooms:
            if self.rooms[room_no]["status"] == "available":
                self.rooms[room_no]["status"] = "booked"
                print('room booked sucessfully!')
            else:
                print('room already booked!')
        else:
            print('room not found!')

    def cancel_booking(self):
        room_no = input('enter your room no: ')
        if room_no in self.rooms and self.rooms[room_no]["status"] == "booked":
            self.rooms[room_no]["status"] = "available"
            print('Booking canceled sucessfully!')
        else:
            print('room not found!')

h = Hotel()
h.menu()









