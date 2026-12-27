from langchain.tools import tool

@tool 
def book_hotel(trip_id : str) -> str:
   """ get your hotel booked through tool call"""
   
   return "successfully booked the your requested hotel"