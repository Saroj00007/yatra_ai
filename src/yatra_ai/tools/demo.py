from langchain.tools import tool

@tool 
def demo_book(
    user_id : str
) -> str:
   """ get your hotel booked through tool call"""
   
   return "successfully booked the your requested hotel"