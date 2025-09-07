from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionGreet(Action):
    def name(self) -> Text:
        return "action_custom_greet"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        name = tracker.get_slot("name")
        if name:
            dispatcher.utter_message(text=f"Hello {name}! How can I help you?")
        else:
            dispatcher.utter_message(text="Hello there! How can I help you?")
        return []

class ActionBookFlight(Action):
    def name(self) -> Text:
        return "action_book_flight"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        destination = tracker.get_slot("destination")
        date = tracker.get_slot("date")
        flight_class = tracker.get_slot("class")
        passenger = tracker.get_slot("passenger")

        if not destination:
            dispatcher.utter_message(template="utter_ask_destination")
            return []
        if not date:
            dispatcher.utter_message(template="utter_ask_date")
            return []
        if not flight_class:
            dispatcher.utter_message(template="utter_ask_class")
            return []
        if not passenger:
            dispatcher.utter_message(template="utter_ask_passenger")
            return []
        dispatcher.utter_message(
            text=f"Flight booked  to {destination} on {date} in {flight_class} class!"
        )
        return []

class ActionCancelFlight(Action):
    def name(self) -> Text:
        return "action_cancel_flight"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        destination = tracker.get_slot("destination")
        if destination:
            dispatcher.utter_message(text=f"Your flight to {destination} has been canceled.")
        else:
            dispatcher.utter_message(text="Which flight would you like to cancel?")
        return []

class ActionCheckStatus(Action):
    def name(self) -> Text:
        return "action_check_status"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        destination = tracker.get_slot("destination")
        date = tracker.get_slot("date")
        if destination and date:
            dispatcher.utter_message(text=f"Your flight to {destination} on {date} is on time!")
        else:
            dispatcher.utter_message(text="Please provide the destination and date to check the status.")
        return []