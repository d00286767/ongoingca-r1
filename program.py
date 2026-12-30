from event_management import *

# 10 Attendees
attendee_1=Attendee("Gian", "d00288733@student.dkit.ie")
attendee_2=Attendee("Michael","michaelsmith@yahoo.ie")
attendee_3=Attendee("Susan","suswal@outlook.com")
attendee_4=StudentAttendee("D004324","Tim","tim@gmail.com","Dkit","Nursing",10)
attendee_5=StudentAttendee("Student ID","Andy","andy@Student.gmail.com","Trinity","Computer Science",-5)
attendee_6=StudentAttendee("CE213213","Anna","ana@yahoo.ie","DCU","Engineering",56)
attendee_7=VipAttendee("Steve","steve@yahoo.ie",3,False,True)
attendee_8=VipAttendee("Linda","linda@gmail.com",4,True,True)
attendee_9=VipAttendee("Lisa","lisa@gmail.com",5,False,False)
attendee_10=VipAttendee("Sam","sam@hotmail.com",1,False,False)

attendee_list_1=[attendee_1,attendee_4,attendee_10]
attendee_list_2=[attendee_2,attendee_6,attendee_9]
attendee_list_3=[attendee_3,attendee_5,attendee_8]
attendee_list_4=[attendee_2,attendee_6,attendee_7]
attendee_list_5=[attendee_1,attendee_4,attendee_8]


# 3 Venue
venue_1=Venue(1, "Dkit", 100)
venue_2=Venue(2, "Croke Park", 50000)
venue_3=Venue(3, "Aviva Stadium", 50000)

# 10 events 3 events 3 concert 4 conference
event_1=Event(1,"Conference on AI",Date(2027,3,15),time(10,0),50,venue_1,False,100.0)
event_2=Event(2,"Conference on ML",Date(2027,7,25),time(14,0),100,venue_2,False,150.0)
event_3=Event(3,"Conference on Data Science",Date(2027,8,16),time(9,0),200,venue_3,False,200.0)
event_4=concert("Ed Sheeran","Pop",18,time(2,0),4,"Ed Sheeran Live",Date(2027,3,12),time(19,0),50000,venue_2,False,250.0)
event_5=concert("Coldplay","Rock",12,time(2,30),5,"Coldplay Live",Date(2027,2,21),time(20,0),50000,venue_3,False,300.0)
event_6 = conference("Tech Conference", 5, "Dr. Smith", True, 6, "Tech Conference 2027", Date(2027, 9, 15), time(10, 0), 300, venue_1, False, 150.0)
event_7 = conference("Business Conference", 3, "Ms. Johnson", False, 7, "Business Conference 2027", Date(2027, 10, 20), time(9, 30), 200, venue_2, False, 120.0)
event_8 = conference("Health Conference", 4, "Dr. Lee", True, 8, "Health Conference 2027", Date(2027, 11, 5), time(14, 0), 250, venue_3, False, 180.0)
event_9 = conference("Education Conference", 6, "Prof. Brown", False, 9, "Education Conference 2027", Date(2027, 12, 10), time(11, 0), 150, venue_1, False, 100.0)
event_10 = conference("Science Conference", 2, "Dr. Wilson", True, 10, "Science Conference 2027", Date(2027, 12, 20), time(13, 30), 180, venue_2, False, 130.0)

# 5 Bookings
booking_1=Booking(attendee_list_1,event_1,Date(2026,5,4),False)
booking_2=Booking(attendee_list_2,event_2,Date(2026,7,25),True)
booking_3=Booking(attendee_list_3,event_3,Date(2026,8,16),False)
booking_4=Booking(attendee_list_4,event_4,Date(2026,3,12),True)
booking_5=Booking(attendee_list_5,event_5,Date(2026,2,21),False)
booking_list=[booking_1,booking_2,booking_3,booking_4,booking_5]

#Display Venues
print("Venues:")
for place in [venue_1,venue_2,venue_3]:
    print(f"{place.name}")
print(" ")
print("-"*50)

#Display bookings
print("Current Bookings")
print(" ")
for part in booking_list:
    for name in part.attendee_list:
        print(f"{name}")
        print(part.event)
        print(f"Finish Time {part.event.calc_finish_time()}")



print("-"*50)
#Display all VIP Attendees
print("ALL VIP ATTENDEES")
for part in booking_list:
    for check in part.attendee_list:
        if isinstance(check,VipAttendee):
            print(f"{check}")
            print(f"Cancelled: {part.cancelled}")
            print(f"Booking Date: {part.book_date}")
            print(f"{part.event}")
            print(" ")



print("-"*50)
# print("Changing the emails")
# #Changing the email without an @.
# check_email = person_1.update_email("d00288733student.dkit.ie")
# if not check_email:
#     print("Invalid Email, there is no @")
# print(person_1)

# #Checking domain name
# check_email_2 = person_2.update_email("d00288733@")
# if not check_email_2:
#     print("Invalid Email, no domain name")
# print(person_2)
# print("*"*50)


#displaying the events
for event in [event_1, event_2, event_3, event_4, event_5, event_6, event_7, event_8, event_9, event_10]:
    print(event)
    print("*"*50)

#cancel an event
event_3.cancel_event()

# #Cancel a booking
# print("Before changing booking")
# print(booking_3)
# booking_3.cancel_booking()
# print("After changing booking")
# print(booking_3)
# print(" ")

#display all the active events
print("*"*50)
print("Active Events:")
for event in [event_1, event_2, event_3, event_4, event_5, event_6, event_7, event_8, event_9, event_10]:
    if event.cancelled == False:
        print(event)
        print("*"*50)

# #Display cancelled Bookings
# for result in [booking_1,booking_2,booking_3,booking_4,booking_5]:
#     if result.cancelled==True:
#         print(result)
# print("-"*50)

# #Display bookings of specific attendee(person_1)
# for specific in [booking_1,booking_2,booking_3,booking_4,booking_5]:
#     if specific.attendee.name==person_1.name:
#         print(specific)

#Identify the most common event type - check using class name of the event objects. If the class name is "concert" then it is a concert, if it is "conference" then it is a conference, else it is an event.
event_types = []
for event in [event_1, event_2, event_3, event_4, event_5, event_6, event_7, event_8, event_9, event_10]:
    if isinstance(event, concert):
        event_types.append("concert")
    elif isinstance(event, conference):
        event_types.append("conference")
    else:
        event_types.append("event")

    for event_type in event_types:
        event_type_counts = {}
        for event_type in event_types:
            if event_type in event_type_counts:
                event_type_counts[event_type] += 1
            else:
                event_type_counts[event_type] = 1

most_common_event_type = max(event_type_counts, key=event_type_counts.get)
print(f"The most common event type is: {most_common_event_type}")
print("*"*50)

#Change the duration of all Concerts to 45 minutes where the minimum age is less than 4
new_age = 4
for event in [event_1, event_2, event_3, event_4, event_5, event_6, event_7, event_8, event_9, event_10]:
    if isinstance(event, concert) and event.age_restriction < new_age:
        event.change_age_restriction(new_age)
        event.change_performance_duration(time(0, 45))

#calculate the finish time of all concerts and conferences and display them
for event in [event_1, event_2, event_3, event_4, event_5, event_6, event_7, event_8, event_9, event_10]:
    if isinstance(event, concert) or isinstance(event, conference):
        finish_time = event.calc_finish_time()
        print(f"The finish time of {event.title} is: {finish_time}")



