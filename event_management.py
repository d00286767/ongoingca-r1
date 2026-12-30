
from datetime import date as Date, time, timedelta , datetime
# from re import match
from types import NotImplementedType
# from unittest import case


class Venue:
    def __init__(self,Venue_id:int,name:str,Capacity:int):
        """
        This function will take in the Venue_id, name and Capacity and store the values.
        
        
        Args:
            Venue_id (int): Venue's unique id.
            name (str): Venue's name.
            Capacity (int): Venue's capacity.
            valid (bool): Store's the boolean value
        
        returns:
            False - If the capacity is less than or equal to 0.
            True - If the capacity is greater than 0, it will store all the values  in the object variables.
        """
        
        self._Venue_id = Venue_id
        self.name = name
        
        

        if Capacity <= 0:
            self.valid = False
            self._Capacity = None
        else:
            self.valid = True
            self._Capacity = Capacity
            

    def venue_id(self) -> int:
        """
        This function will return the Venue_id of the Venue object.
        
        Returns:
            Venue_id (int): Venue's unique id.
        """
        return self._Venue_id

    def capacity(self) -> int:
        """
        This function will return the capacity of the Venue object.
        
        Returns:
            Capacity (int): Venue's capacity.
        """
        return self._Capacity
    def __str__(self) -> str:
        """
        This function will return a string containing the Venue Information.
        
        Returns:
            A string containing the Venue Information.
        """
        return ("Venue Information\n"
                f"VenueID: {self._Venue_id}\n"
                f"Name: {self.name}\n"
                f"Capacity: {self._Capacity}")
    def __repr__(self) -> str:
        """
        This function will return a string that contains developer
        information of the Venue object.
                
        Returns:
            
            A string that contains the Venue_id, name and Capacity in a Venue object format.
        """
        return ("Venue(Venue_id={self._Venue_id}, name={self.name}, Capacity={self._Capacity})")

    def __format__(self, format_spec: str) -> str:
        """
        This function will return a string depending on
        the value stored in format spec chosen by the user.

        Args:
            format_spec (str) - chooses which format returns
            based on the user input.
        
        Returns:
            A string format based on the users input.
        """

        match format_spec.lower():
            case "basic":
                return (f"{self.name} is a {self._Capacity} capacity venue.")
            case "current":
                return (f"Venue: {self.name}\n"
                        f"Capacity: {self._Capacity}")  
            case _:
                return str(self)

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
        This function check if the two Venue object matches,
        by checking if the object is a Venue object and if
        the Venue IDs matches.

        Args:
            other (object) - The Venue object to check if it matches.
        
        Returns:
            NotImplemented if the other object is not a Venue object.
            False if both of the Venue IDs does not match.
            True if both of the Venue IDs does match.
        """

        if not isinstance(other, Venue):
            return NotImplemented
        return str(self._Venue_id).lower() == str(other._Venue_id).lower()

    def __hash__(self) -> int:
        """
        This function generate a hash using the Venue ID.
        
        Returns:
            A hash value given to the Venue ID.
        """
        return hash(self._Venue_id)


class Event:
    def __init__(self,Event_id:int,title:str,date:Date,start_time:time,capacity:int,venue:Venue,cancelled:bool,ticketprice:float):
        """
        This function will take in the Event_id, title, date, start_time, capacity, venue, cancelled and ticketprice and store the values.
        It will check if the date is in the future and if the event_type is valid and if the capacity is less than or equal to the venue capacity. If any of these checks fail, the corresponding attribute will be set to None.
        
        
        Args:
            Event_id (int): Event's unique id.
            title (str): Event's title.
            date (Date): Event's date.
            start_time (Time): Event's start time.
            capacity (int): Maximum number of attendees.
            venue (Venue): Event's venue.
            cancelled (bool): Whether the event is cancelled.
            ticketprice (float): Price of each ticket.
        
        
        Returns:
            None
            """
        self._Event_id = Event_id
        self.title = title
        self.start_time = start_time
        self.venue = venue.name
        self.cancelled = cancelled
        self.ticketprice = ticketprice

        current = Date.today()
        if date >= current:
            self.date = date
        else:
            self.date = None

        venue_capacity = venue.capacity()
        if venue.valid and venue_capacity is not None and 0 < capacity <= venue_capacity:
            self._capacity = capacity
        else:
            self._capacity = None

    def get_event_id(self) -> int:
        """
        This function will return the Event_id of the Event object.
        
        Returns:
            Event_id (int): Event's unique id.
        """
        return self._Event_id

    def update_scheduling_detials(self,new_date:Date,new_time:time):
        """
        This function will take in the new date and new time and check if the new date is in the future. If it is, it will update the date and start time of the event. 
        
        Args:
            new_date (Date): New date for the event.
            new_time (Time): New start time for the event.

        Returns:
            None
        """
        current = Date.today()
        if new_date >= current:
            self.date = new_date
            self.start_time = new_time

    def change_venue(self,new_venue:Venue) -> bool:
        """
        This function will take in the new venue and check if the new venue is valid and if the new venue's capacity is greater than or equal to the current event's capacity. 
        If both conditions are met, it will update the venue of the event and return True. Otherwise, it will return False.
        
        args:
            new_venue (Venue): New venue for the event.
        Returns:
            True - If the new venue is valid and has enough capacity.
            False - If the new venue is invalid or does not have enough capacity.
        """
        new_capacity = new_venue.capacity()
        if (new_venue.valid and new_capacity is not None and
                self._capacity is not None and new_capacity >= self._capacity):
            self.venue = new_venue.name
            return True
        else:
            return False
    def cancel_event(self) -> bool:
        """
        This function will check if the event can be cancelled.
        If the event date is in the past or the event is already cancelled, it will return False.
        If the event can be cancelled, it will set the cancelled attribute to True and return True.

        Returns:
            True - If the event is successfully cancelled.
            False - If the event cannot be cancelled.
        """
        current = Date.today()
        if self.date is None or current >= self.date or self.cancelled:
            return False
        self.cancelled=True
        return True

    def calc_finish_time(self) -> time:
        """
        This function will calculate the finish time of the event by adding 2 hours to the start time.

        Returns:
            The finish time of the event as a time object.
        """         
        start = datetime.combine(self.date, self.start_time)
        finish = start + timedelta(hours=2)
        return finish.time()


    
    def __str__(self) -> str:
        """
        This function will return a string containing the Event Information and check if it is cancelled.

        returns:
            A string containing the Event Information.
        """
        if self.cancelled:
            answer="Yes"
        else:
            answer="No"
        return ("Event Information\n"
                f"Event_id: {self._Event_id}\n"
                f"Title: {self.title}\n"
                f"Date: {self.date}\n"
                f"Start Time: {self.start_time}\n"
                f"Venue: {self.venue}\n"
                f"Capacity: {self._capacity}\n"
                f"Cancelled: {answer}\n"
                f"Ticket Price: {self.ticketprice}\n")

    def __repr__(self) -> str:
        """
        This function will return a string that contains developer
        information of the Event object.


        Returns:
            A string that contains the Event_id, title, date, start_time, capacity, venue, cancelled and ticketprice in an Event object format.
        """
        return ("Event(event_id={self._Event_id}, title={self.title}, date={self.date}, "
                "start_time={self.start_time}, capacity={self._capacity}, venue={self.venue}, cancelled={self.cancelled}, ticketprice={self.ticketprice})")
    def __format__(self, format_spec: str) -> str:
        """
                This function will return a string depending on
                the value stored in format spec chosen by the user.
        
                Args:
                    format_spec (str) - chooses which format returns
                    based on the user input.
                    
        
                Returns:
                    A string format based on the users input.
        """
        match format_spec.lower():
            case "basic":
                return (f"{self.title} is a {self._capacity} capacity event at {self.venue} on {self.date}.")
            case "current":
                return (f"Event: {self.title}\n"
                        f"Venue: {self.venue}\n"
                        f"Cancelled: {self.cancelled}\n"
                        f"Date: {self.date}")
            case _:
                return str(self)

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
                This function check if the two Event object matches,
                by checking if the object is an Event object and if
                the Event IDs matches.
                  
                Args:
                other (object) - The Event object to check if it matches.
          
                Returns:
                NotImplemented if the other object is not an Event object.
                False if both of the Event IDs does not match.
                True if both of the Event IDs does match.
        """
        if not isinstance(other, Event):
            return NotImplemented
        return str(self._Event_id).lower() == str(other._Event_id).lower()

    def __hash__(self) -> int:
        """
                This function generate a hash using the Event ID.
        
                Returns:
                    A hash value given to the Event ID.
        """
        return hash(self._Event_id)

class concert(Event):
    def __init__(self,artist_name: str,music_genre:str,age_restriction:int,performance_duration:time,Event_id:int,title:str,date:Date,start_time:time,capacity:int,venue:Venue,cancelled:bool,ticketprice:float):
        """
        This function will take in the artist_name, music_genre, age_restriction,
        performance_duration, Event_id, title, date, start_time, capacity, venue, cancelled and ticketprice and store the values.
        It will check if the age_restriction is greater than or equal to 0 and
        if the performance_duration is greater than 0. If any of these checks fail, the corresponding attribute will be set to None.
        
        
        Args:
            artist_name (str): Concert's artist name.
            music_genre (str): Concert's music genre.
            age_restriction (int): Concert's age restriction.
            performance_duration (time): Concert's performance duration.
            Event_id (int): Event's unique id.
            title (str): Event's title.
            date (Date): Event's date.
            start_time (Time): Event's start time.
            capacity (int): Maximum number of attendees.
            venue (Venue): Event's venue.
            cancelled (bool): Whether the event is cancelled.
            ticketprice (float): Price of each ticket.
            
            
            
        Returns:
            None
        """
        
        super().__init__(Event_id, title, date, start_time, capacity, venue, cancelled, ticketprice)

        if artist_name is not None:
            self._artist_name=artist_name
        else:
            self._artist_name=None

        if music_genre is not None:
            self._music_genre=music_genre
        else:
            self._music_genre=None

        if age_restriction is not None:
            if age_restriction>=0:
                self.age_restriction=age_restriction
            else:
                self.age_restriction=None
        else:
            self.age_restriction=None

        if performance_duration is not None:
            if performance_duration>time(0):
                self.performance_duration=performance_duration
            else:
                self.performance_duration=None
        else:
            self.performance_duration=None

    def change_age_restriction(self,new_age:int)->bool:
            """
            This function will change the age restriction of the concert if the new age is greater than or
            equal to 0 and greater than or equal to the current age restriction. If the new age is valid, it will update the age restriction and return True. Otherwise, it will return False.
            
            Args:
                new_age (int): New age restriction for the concert.
            Returns:
                bool: True if the age restriction was changed, False otherwise.
            
            """
            if new_age>=0 and new_age>=self.age_restriction:
                self.age_restriction=new_age
                return True
            return False
        
    def change_performance_duration(self,new_duration:time)->bool:
            """
            This function will change the performance duration of the concert if the new duration is greater than time(0). If the new duration is valid, it will update the performance duration and return True. Otherwise, it will return False.

            Args:
                new_duration (time): New performance duration for the concert.

            Returns:
                bool: True if the performance duration was changed, False otherwise.
            """
            if new_duration>time(0):
                self.performance_duration=new_duration
                return True
            return False

    def __str__(self) -> str:
            """
            This function will return a string containing the Concert Information.

            Returns:
                A string containing the Concert Information.
            """
            return (f"Concert Information\n"
                    f"Artist Name: {self._artist_name}\n"
                    f"Music Genre: {self._music_genre}\n"
                    f"Age Restriction: {self.age_restriction}\n"
                    f"Performance Duration: {self.performance_duration}\n"
                    f"{super().__str__()}")
        
    def __repr__(self) -> str:
            """
            This function will return a string that contains developer
            information of the Concert object.


            Returns:
                A string that contains the artist_name, music_genre, age_restriction, performance_duration and the Event object in a Concert object format.
            """
            return (f"Concert(artist_name={self._artist_name}, music_genre={self._music_genre}, "
                    f"age_restriction={self.age_restriction}, performance_duration={self.performance_duration}, "
                    f"{super().__repr__()})")

    def __format__(self, format_spec: str) -> str:
            """
            This function will return a string depending on the format specification.
            
            Args:
            
                format_spec (str): The format specification.
                
            Returns:
                A string format based on the format specification.    
            
            """
            match format_spec.lower():
                case "basic":
                    return (f"{self._artist_name} is performing {self._music_genre} music at {self.venue} on {self.date}.")
                case "current":
                    return (f"Concert: {self._artist_name}\n"
                            f"Music Genre: {self._music_genre}\n"
                            f"Age Restriction: {self.age_restriction}\n"
                            f"Performance Duration: {self.performance_duration}\n"
                            f"{super().__format__('current')}")
                case _:
                    return str(self)

 

        
    def __eq__(self, other: object) -> bool | NotImplementedType:
            """
            This function check if the two Concert object matches,
            by checking if the object is a Concert object and if
            the Event IDs matches.

            Args:
                other (object) - The Concert object to check if it matches.
            
            Returns:
                NotImplemented if the other object is not a Concert object.
                False if both of the Event IDs does not match.
                True if both of the Event IDs does match.
            """
            if not isinstance(other, concert):
                return NotImplemented
            if self.event_id.lower() != other.event_id.lower():
                return False
            return True

    def calc_finish_time(self) -> time:
        """
        This function will calculate the finish time of the concert by adding the performance duration to the start time.

        Returns:
            The finish time of the concert as a time object.
        """
        start = datetime.combine(self.date, self.start_time)
        finish = start + timedelta(
            hours=self.performance_duration.hour,
            minutes=self.performance_duration.minute,
            seconds=self.performance_duration.second
        )
        return finish.time()


    
        
class conference(Event):
    def __init__(self,conference_topic:str,number_of_sessions:int,keynote_speaker_name:str,catering_included:bool,Event_id:int,title:str,date:Date,start_time:time,capacity:int,venue:Venue,cancelled:bool,ticketprice:float):
        """
        This function will take in the conference_topic, number_of_sessions, keynote_speaker_name, catering_included, Event_id, title, date, start_time, capacity, venue, cancelled and ticketprice and store the values.
        It will check if the number_of_sessions is greater than or equal to 0. If this check fails, the corresponding attribute will be set to None.


        Args:
            conference_topic (str): Conference's topic.
            number_of_sessions (int): Conference's number of sessions.
            keynote_speaker_name (str): Conference's keynote speaker name.
            catering_included (bool): Whether catering is included.
            Event_id (int): Event's unique id.
            title (str): Event's title.
            date (Date): Event's date.
            start_time (Time): Event's start time.
            capacity (int): Maximum number of attendees.
            venue (Venue): Event's venue.
            cancelled (bool): Whether the event is cancelled.
            ticketprice (float): Price of each ticket.

        Returns:
            None
        """
        super().__init__(Event_id, title, date, start_time, capacity, venue, cancelled, ticketprice)  

        if conference_topic is not None:
            self._conference_topic=conference_topic
        else:
            self._conference_topic=None

        if number_of_sessions is not None:
            if number_of_sessions>=0:
                self.number_of_sessions=number_of_sessions
            else:
                self.number_of_sessions=None
        else:
            self.number_of_sessions=None

        if keynote_speaker_name is not None:
            self.keynote_speaker_name=keynote_speaker_name
        else:
            self.keynote_speaker_name=None

        if catering_included is not None:
            self.catering_included=catering_included
        else:
            self.catering_included=False
           
    def __str__(self) -> str:
        """
        This function will return a string containing the Conference Information.

        Returns:
            A string containing the Conference Information.
        """
        return (f"Conference Information\n"
                f"Conference Topic: {self._conference_topic}\n"
                f"Number of Sessions: {self.number_of_sessions}\n"
                f"Keynote Speaker Name: {self.keynote_speaker_name}\n"
                f"Catering Included: {self.catering_included}\n"
                f"{super().__str__()}")

    def __repr__(self) -> str:
        """
        This function will return a string that contains developer
        information of the Conference object.

        Returns:
            A string that contains the conference_topic, number_of_sessions, keynote_speaker_name and the Event object in a Conference object format.
        """
        return (f"Conference(conference_topic={self._conference_topic}, number_of_sessions={self.number_of_sessions}, "
                f"keynote_speaker_name={self.keynote_speaker_name}, catering_included={self.catering_included}, {super().__repr__()})")
    
    def __format__(self, format_spec: str) -> str:
        """
        This function will return a string depending on the format specification.

        Args:
            format_spec (str): The format specification.
        
        Returns:
            A string format based on the format specification.
        """
        match format_spec.lower():
            case "basic":
                return (f"{self._conference_topic} conference with {self.number_of_sessions} sessions and keynote speaker {self.keynote_speaker_name} at {self.venue} on {self.date}.")
            case "current":
                return (f"Conference Topic: {self._conference_topic}\n"
                        f"Number of Sessions: {self.number_of_sessions}\n"
                        f"Keynote Speaker Name: {self.keynote_speaker_name}\n"
                        f"Catering Included: {self.catering_included}\n"
                        f"{super().__format__('current')}")
            case _:
                return  str(self)

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
        This function check if the two Conference object matches,
        by checking if the object is a Conference object and if
        the Event IDs matches.

        Args:
            other (object) - The Conference object to check if it matches.
        
        Returns:
            NotImplemented if the other object is not a Conference object.
            False if both of the Event IDs does not match.
            True if both of the Event IDs does match.
        """
        if not isinstance(other, conference):
            return NotImplemented
        if self.event_id.lower() != other.event_id.lower():
            return False
        return True

    def calc_finish_time(self) -> time:
        """
        This function will calculate the finish time of the conference by adding 1 hour to the start time.


        Returns:
            The finish time of the conference as a time object.
        """
        start = datetime.combine(self.date, self.start_time)
        finish = start + timedelta(hours=1)
        return finish.time()


class Attendee:
    counter:int=0

    symbols:list[str]=["!",",","£","$","%","^","&","*","(",")","_","-","+","=","]","[","{","}",":",";","/","?","<",">","|","¬","``"]
    def __init__(self,name: str, email:str | None) ->None:
        """
        This function will take in the name and email and store the values,
        it will be given a unique id and there is a valid email check
        and if it is invalid it will be set as None.

        Args:
           name (str): Attendee's name.
           email (str | None): Attendee's email.

        Returns:
            None
        """
        self.valid= False
        Attendee.counter+=1

        self.__attendee_id=Attendee.counter
        self.name=name

        self.verify_email(email)

        #If valid is set to true, the email is stored.
        if self.valid:
            self.email=email
        #IF valid is set to false, the email is not stored and is set to none.
        else:
            self.email=None
    
    def update_email(self,new_email:str)->bool:
        """
        This function will take in the new email and use the
        verify_email function to check if the email is valid
        to change.

        Args:
            new_email (str) - New email to be added.

        Returns:
            True - If it passes the checks
            False - If it fails the checks
        """
        self.verify_email(new_email)

        if self.valid:
            self.email=new_email
            return True
        return False

    def verify_email(self,check_email: str | None)->None:
        """
               This function will take in an email and check if the email
                   has the correct length, no symbols that are in the list, the email
                   should contain at least a . and only one @, the email is in lowercase,
                   and there should be text after the final . of the email.

               Args:
                   check_email (str) - verifies the email.

               Returns:
                   None
        """
        if check_email is not None:
            check_1 = check_email.count("@")
            check_2 = check_email.count(".")
            if len(check_email) >= 8 and len(check_email) <= 50 and check_1 == 1 and check_2 >= 1 and check_email.islower():
                portion = check_email.split(".")
                section = check_email.split("@")
                last = len(portion)
                if portion[last - 1].isalnum() and len(section[1]) > 0:
                    self.valid = True
                for x in check_email:
                    if x in Attendee.symbols:
                        print("Invalid email")
                        self.valid = False
        return None

    def __repr__(self) -> str:
        """
              This function will return a string that contains developer
              information of the Attendee.

              Returns:
                  A string that contains the Attendee's name and Attendee's email
                  in an Attendee object format.
        """
        return f"Attendee(name={self.name}, email={self.email})"
    
    def __str__(self) -> str:
        """
        This function will return a string that contains information
        of the Attendee.

        Returns:
            A string that contains the Attendee's name and Attendee's email.
        """
        return (f"Name: {self.name}\n "
                f"Email: {self.email}")

    def __format__(self, format_spec: str) -> str:
        """
               This function will return a string depending on
               the value stored in format spec chosen by the user.

               Args:
                   format_spec (str) - chooses which format returns
                   based on the user input.

               Returns:
                   A string format based on the users input.
        """
        match format_spec.lower():
            case "basic":
                return f"{self.name} email is {self.email}."
            case "file":
                return f"{self.name}%%{self.email}"
            case _:
                return str(self)


    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
              This function checks if the two Attendee object matches,
              by checking if the object is an Attendee object and if
              the Attendee IDs matches.

              Args:
                  other (object) - The Attendee object to check if it matches.

              Returns:
                  NotImplemented if the other object is not an Attendee object.
                  False if both of the Attendee IDs does not match.
                  True if both of the Attendee IDs does match.
        """
        if not isinstance(other, Attendee):
            return NotImplemented
        if self.__attendee_id!=other.__attendee_id:
            return False
        return True

    def __ne__(self, other: object) -> bool | NotImplementedType:
        """
                     This function checks if the two Attendee object does not match,
                     by checking if the object is an Attendee object and if
                     the Attendee IDs matches.

                     Args:
                         other (object) - The Attendee object to check if it matches.

                     Returns:
                         True if both of the Attendee IDs does not match.
                         False if both of the Attendee IDs does match.
        """
        return not self == other

    def __hash__(self) -> int:
        """
              This function generate a hash using the Attendee ID.

              Returns:
                  A hash value given to the Attendee ID.
        """
        return hash(self.__attendee_id)



        
class Booking:
    book_count: int= 0
    def __init__(self,attendee_list: list[Attendee] | None, event: Event | None, book_date:Date, cancelled: bool) -> None:
        """
                This function will take in the attendee, event,
                booking date and cancelled.It will do checks on the booking date to check if the
                dates are not in the future and the event and attendee to ensure it is None.The
                values are stored in the Booking object variables.The Booking id gives each object
                a unique id.

                Args:
                    attendee_list (list[object] | None) = Stores the list of Attendee objects
                    event (Event | None) = Stores the Event Object
                    book_date (Date) = Stores the booking date
                    cancelled (bool) = Stores a boolean.

                Returns:
                    None
        """
        Booking.book_count+=1
        self.__book_id=Booking.book_count
        self.cancelled=cancelled

        current: Date=Date.today()

        if current>book_date:
            self.book_date=book_date

        else:
            self.book_date=None

        if attendee_list is not None:
            self.attendee_list=attendee_list
        else:
            self.attendee_list=None

        if event is not None:
            self.event=event
        else:
            self.event=None

    def change_attendee(self,new_person: Attendee | None, rep_person: Attendee | None)-> bool | NotImplementedType:
        """
           This function will change the attendee on the attendee list,
           by checking if the new attendee is an attendee object, and it
           is not in the attendee list.

           Args:
               new_person (Attendee | None) = Stores the attendee object that will replace.
               rep_person (Attendee | None) = Stores the attendee object that's being replaced.

           Returns:
               False if the attendee being replaced is not part of the booking.
               NotImplemented if the new attendee is not a valid Attendee object.
               True if the attendee is replaced.
        """
        if rep_person not in self.attendee_list:
            return False

        if not isinstance(new_person, Attendee):
            return NotImplemented

        pos=self.attendee_list.index(rep_person)
        self.attendee_list[pos]=new_person
        return True


    def get_contact_info(self, person: Attendee | None) -> str | None:
        """
                   This function will return the Attendee's email, by checking if
                   the attendee is in the list.

                   Args:
                       person (Attendee | None) = Attendee object will be used to display email.

                   Returns:
                       The Attendee's email or None if the Attendee is not on the list.
        """
        if person in self.attendee_list:
            return person.email
        return None



    def cancel_booking(self)->bool:
        """
                 This function will cancel the booking by changing the cancelled
                 field to True.

                 Returns:
                     If the cancelled field is not set to True, it will set it to True
                     and return True.If it is set to True, it returns False because there
                     is no change added to the cancelled field.
        """
        if not self.cancelled:
            self.cancelled=True
        return False

    def __str__(self)-> str:
        """
                     This function will return a string that contain the Booking Information,
                     the if statement will check if the event is cancelled and store yes or no
                     in the answer variable.

                     Returns:
                         It returns a string containing the Booking Information.
        """
        if self.cancelled:
            answer: str="Yes"
        else:
            answer="No"

        names=[]
        for part in self.attendee_list:
            names.append(part.name)

        return ("Details below:\n"
                "Attendee details:\n"
                " "
                f"List of names of the Booking:"
                f"{names}\n"
                f"Booking Date: {self.book_date}\n"
                f"Booking Cancelled: {answer}\n"
                "Event Details:\n"
                f"Event: {self.event}"
                " ")

    def __repr__(self) -> str:
        """
                     This function will return a string that contains developer
                     information of the Booking object.

                     Returns:
                         A string that contains the Attendee object, Event object,
                         book_date and cancelled in a Booking object format.
        """
        return f"Booking(attendee= {self.attendee}, event={self.event}, book_date{self.book_date}, cancelled={self.cancelled})"

    def __hash__(self) -> int:
        """
            This function generate a hash using the Booking ID.

            Returns:
                A hash value given to the Booking ID.
        """
        return hash(self.__book_id)

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
                      This function check if the two Booking object matches,
                      by checking if the object is a Booking object and if
                      the Booking IDs matches.

                      Args:
                          other (object) - The Booking object to check if it matches.

                      Returns:
                          NotImplemented if the other object is not a Booking object.
                          False if both of the Booking IDs does not match.
                          True if both of the Booking IDs does match.
        """
        if not isinstance(other, Booking):
            return NotImplemented
        if self.__book_id!=other.__book_id:
            return False
        return True

    def __format__(self, format_spec: str) -> str:
        """
                      This function will return a string depending on
                      the value stored in format spec chosen by the user.

                      Args:
                          format_spec (str) - chooses which format returns
                          based on the user input.

                      Returns:
                          A string format based on the users input.
        """
        match format_spec.lower():
            case "basic":
                return (f"{self.attendee.name} has a booking"
                        f"at {self.event.venue} is a  {self.event.event_type} "
                        f"at {self.event.date}.")
            case "current":
                return (f"Name: {self.attendee.name}"
                        f"Venue: {self.event.venue}"
                        f"Cancelled: {self.cancelled}"
                        f"Date: {self.event.date}")
            case _:
                return str(self)

class VipAttendee(Attendee):
    allowed_levels=[1,2,3,4]
    def __init__(self,name: str, email:str | None,access_level: int, priority_access: bool, lounge_access: bool)->None:
        """
                This function will take in the name, email, access level, priority access
                and lounge access.The super class is called to create the Attendee object
                using the name and email.The access level is checked if the value is valid
                in the list and if the priority access and lounge access values are boolean

                Args:
                   name (str): Attendee's name.
                   email (str | None): Attendee's email.
                   access_level (int): Attendee's access number level.
                   priority_access (bool): Does the Attendee have priority access.
                   lounge_access (bool): Does the Attendee have lounge access.

                Returns:
                    None
        """
        super().__init__(name,email)

        if access_level in VipAttendee.allowed_levels:
            self.access_level=access_level
        else:
            self.access_level=1

        if priority_access is bool:
            self.priority_access=priority_access
        else:
            self.priority_access=False

        if lounge_access is bool:
            self.lounge_access=lounge_access
        else:
            self.lounge_access=False

    def change_access_level(self, value: int)->bool:
        """
                This function will change the VipAttendee's
                access level if the new value is in the list and
                return True, if the value is not in the list,
                it will return False.

                Args:
                    value (int) - the access level value to be changed.

                Returns:
                        True if the access level value is changed.
                        False if the access level value is not changed.
        """
        if value in VipAttendee.allowed_levels:
            self.access_level=value
            return True
        return False

    def grant_priority_access(self)->bool:
        """
            This function will change the priority_access to True.

            Returns:
                    The VipAttendee's priority_access is set to True.
        """
        self.priority_access=True
        return True

    def revoke_priority_access(self)->bool:
        """
            This function will change the priority_access to False.

            Returns:
                    The VipAttendee's priority_access is set to False.
        """
        self.priority_access=False
        return False

    def grant_lounge_access(self) -> bool:
        """
                   This function will change the lounge_access to True.

                   Returns:
                           The VipAttendee's lounge_access is set to True.
        """
        self.lounge_access = True
        return True

    def revoke_lounge_access(self) -> bool:
        """
            This function will change the lounge_access to False.

            Returns:
                    The VipAttendee's lounge_access is set to False.
        """
        self.lounge_access = False
        return False

    def __str__(self)->str:
        """
            This function will return a string that contains
            the Vip Attendee's information.

            Returns:
                    It returns a string containing the Vip Attendee's Information.
        """
        return (f"{super().__str__()}\n"
                f"access level: {self.access_level}\n"
                f"priority level: {self.priority_access}\n"
                f"lounge access: {self.lounge_access}")

    def __rep__(self):
        """
            This function will return a string that contains developer
            information of the VipAttendee object.

            Returns:
                    A string that contains the name, email, access level,
                    priority access and lounge access in the developer
                    information format.
        """
        return f"VipAttendee(name={self.name}, email={self.email}, access level={self.access_level}, priority access={self.priority_access}, lounge access={self.lounge_access})"

    def __format__(self, format_spec: str) -> str:
        """
            This function will return a string depending on
            the value stored in format spec chosen by the user.

            Args:
                format_spec (str) - chooses which format returns
                based on the user input.

            Returns:
                    A string format based on the users input.
        """
        match format_spec.lower():
            case "basic":
                return super().__str__()
            case "privileges":
                return (f"{self.name} privileges:\n"
                        f"access level: {self.access_level}\n"
                        f"priority access: {self.priority_access}\n"
                        f"lounge access: {self.lounge_access}")
            case _:
                return str(self)


    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
            This function check if the two VipAttendee object matches,
            by checking if the object is a VipAttendee object and if
            the Attendee IDs matches.

            Args:
                other (object) - The Vip Attendee object to check if it matches.

            Returns:
                    NotImplemented if the other object is not a VipAttendee object.
                    False if both of the Attendee IDs does not match.
                    True if both of the Attendee IDs does match.
        """
        if not isinstance(other, VipAttendee):
            return NotImplemented
        if super().__ne__(other):
            return False
        return True

class StudentAttendee(Attendee):
    def __init__(self,student_id: str, name: str, email: str | None, institution: str | None, course_title: str | None, dis_percent: int)->None:
        """
                This function will take in the name, email, institution, course title and discount percentage.
                The super class is called to create the Attendee object using the name and email.
                The student id, institution and course title is checked if it is present.
                The discount percentage is checked if the integer is above 0.

                Args:
                    name (str): Attendee's name.
                    email (str | None): Attendee's email.
                    institution (str | None): Attendee's place of study.
                    course title (str | None): Attendee's course name.
                    dis_percent (int): Attendee's discount percentage.

                Returns:
                        None
        """
        super().__init__(name,email)

        if student_id and len(student_id.strip())>0:
            self.student_id=student_id
        else:
            self.student_id=None

        if institution:
            self.institution=institution
        else:
            self.institution=None

        if course_title:
            self.course_title=course_title
        else:
            self.course_title=None

        if dis_percent>=0 and dis_percent<=100:
            self.dis_percent=dis_percent
        else:
            self.dis_percent=0

    def change_discount(self,value: int)->bool:
        """
                This function will change the Student Attendee's
                discount percentage value.

                Args:
                        value (int) - the discount percentage value to be changed.

                Returns:
                        True if the discount percentage value is changed.
                        False if the discount percentage value is not changed.
        """
        if value>=0 and value<=100:
            self.dis_percent=value
            return True
        return False

    def __str__(self)->str:
        """
            This function will return a string that contains
            the Student Attendee's information.

            Returns:
                    It returns a string containing the Student Attendee's Information.
        """
        return (f"Student ID: {self.student_id}\n"
                f"{super().__str__()}\n"
                f"Institution: {self.institution}\n"
                f"Course Title: {self.course_title}")

    def __rep__(self):
        """
                  This function will return a string that contains developer
                  information of the StudentAttendee object.

                  Returns:
                          A string that contains the student id,name, email, institution, course title
                          and discount percentage in the developer information format.
        """
        return f"StudentAttendee(student_id={self.student_id},name={self.name}, email={self.email}, institution={self.institution}, course_title={self.course_title}, dis_percent={self.dis_percent})"

    def __format__(self, format_spec: str) -> str:
        """
                This function will return a string depending on
                the value stored in format spec chosen by the user.

                Args:
                    format_spec (str) - chooses which format returns
                    based on the user input.

                Returns:
                        A string format based on the users input.
        """
        match format_spec.lower():
            case "basic":
                return super().__str__()
            case "profile":
                return (f"Name: {self.name}\n"
                        f"Student ID: {self.student_id}\n"
                        f"Institution: {self.institution}\n"
                        f"Course Title: {self.course_title}")
            case _:
                return str(self)

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """
                This function check if the two StudentAttendee object matches,
                by checking if the object is a StudentAttendee object and if
                the Attendee IDs and student IDs matches.

                Args:
                    other (object) - The Student Attendee object to check if it matches.

                Returns:
                        NotImplemented if the other object is not a StudentAttendee object.
                        False if both of the Attendee IDs does not match.
                        True if both of the Attendee IDs does match.
        """
        if not isinstance(other, StudentAttendee):
            return NotImplemented
        if super().__ne__(other):
            return False
        if self.student_id.lower()!=other.student_id.lower():
            return False
        return True

    def get_contact_info(self):
        """
            This function will return a string containing the Student
            Attendee's information that is formatted for user display.

            Returns:
                A string containing the Student Attendee's information.
        """
        return (f"{self.name} information:\n"
                f"Email: {self.email}\n"
                f"Course Title: {self.course_title}\n"
                f"Institution: {self.institution}")



#person_1=Attendee("Gian", "d00288733@student.dkit.ie")
#print(person_1)
# person_2=Attendee("Tom","Tommy@gmail.com")
# venue_1=Venue(1, "Dkit", 100)
# event_1=Event(1,"Conference","conference",Date(2027,8,26),time(10,0),100,venue_1,False,50.0)
# group=[person_1]
# booking_1=Booking(group,event_1,Date(2026,5,4),False)

# res=booking_1.change_attendee(person_2, person_1)
# print(res)
# answer=booking_1.get_contact_info(person_1)
# print(answer)

attendee_4=StudentAttendee("D004324","Tim","tim@gmail.com","Dkit","Nursing",10)
attendee_5=StudentAttendee("Student ID","Andy","andy@student.gmail.com","Trinity","Computer Science",-5)
attendee_6=StudentAttendee("CE213213","Anna","ana@yahoo.ie","DCU","Engineering",56)







