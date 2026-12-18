'''
Name: The GCDS Pony Express

Description: This program classifies a piece of mail based on its
dimensions and calculates the shipping cost using the zone difference between
the starting and destination ZIP codes. If the item does not meet any valid
size category, it is flagged as UNMAILABLE. It is returned as a number not
as an amount due

Bugs:
- The outer while True loop has no exit condition, so the program runs
  indefinitely until manually stopped.
- get_zone() returns 0 for out-of-range ZIP codes from less than 0 to over 100000


Author: Harold Chiles

Log:
    1.0 - 12/18/2026: Created the code and documentation.
'''
def determine_item(length, height, thickness, distance_around):

    """
    Description: Determines what type of mail it is based on the item's
    length, height, thickness, and girth measurement.

    Args:
        length : The length of the mail item.
        height: The height of the mail item.
        thickness: The thickness of the mail item.
        distance_around: The calculated length + 2 * (height + thickness).

    Returns:
        One of the following: "REGULAR_POST_CARD", "LARGE_POST_CARD", "ENVELOPE",
        "LARGE_ENVELOPE", "PACKAGE", "LARGE_PACKAGE", or "UNMAILABLE".
    """

    if 3.5 <= length <= 4.25 and 3.5 <= height <= 6 and 0.007 <= thickness <= 0.016:          #this is determining the the dimensions and its corresponding item type
        return "REGULAR_POST_CARD"
    elif 4.25 < length < 6 and 6 < height < 11.5 and 0.007 <= thickness <= 0.015:    #this is determining the the dimensions and its corresponding item type
        return "LARGE_POST_CARD"
    elif 3.5 <= length <= 6.125 and 5 <= height <= 11.5 and 0.016 < thickness < 0.25:    #this is determining the the dimensions and its corresponding item type
        return "ENVELOPE"
    elif 6.125 < length < 24 and 11 <= height <= 18 and 0.25 <= thickness <= 0.5:    #this is determining the the dimensions and its corresponding item type
        return "LARGE_ENVELOPE"
    elif (length >= 24 or height > 18 or thickness > 0.5) and distance_around <= 84:        #this is determining the the dimensions and its corresponding item type
        return "PACKAGE"
    elif (length >= 24 or height > 18 or thickness > 0.5) and 84 < distance_around <= 130:   #this is determining the the dimensions and its corresponding item type
        return "LARGE_PACKAGE"
    else:
        return "UNMAILABLE"

def get_zone(zip_code):
    '''
    Description: Maps a ZIP code to its corresponding shipping zone of 1-6.

    Args:
        zip_code: The ZIP code to evaluate.

    Returns:
        int: The zone number from 1 to 6, or 0 if the ZIP code falls outside
        the range 1-99999.'''
    location = int(zip_code)
    if 1 <= location <= 6999:           #takes the location and finds which zone it is in and returns the corresponding zone
        return 1
    elif 7000 <= location <= 19999:  #takes the location and finds which zone it is in and returns the corresponding zone
        return 2
    elif 20000 <= location <= 35999:     #takes the location and finds which zone it is in and returns the corresponding zone
        return 3
    elif 36000 <= location <= 62999:     #takes the location and finds which zone it is in and returns the corresponding zone
        return 4
    elif 63000 <= location <= 84999:     #takes the location and finds which zone it is in and returns the corresponding zone
        return 5
    elif 85000 <= location <= 99999:     #takes the location and finds which zone it is in and returns the corresponding zone
        return 6
    return 0

def get_distance(start_zip, end_zip):
    """
    Description: Calculates the number of shipping zones crossed between two
    ZIP codes.

    Args:
        start_zip: The originating ZIP code.
        end_zip: The destination ZIP code.

    Returns:
        The absolute difference between the start and end zones.
    """
    start_zone = get_zone(start_zip)
    end_zone = get_zone(end_zip)
    return abs(start_zone - end_zone)                   #returns the absolute value so there are no negatives

def shipping_cost(zone_change, item_type):
    """
    Description: Calculates the total shipping cost by adding the rate
    for the mail category to the per-zone surcharge.

    Args:
        zone_change: The number of zones between origin and destination.
        item_type: The mail classification returned by determine_item().

    Returns:
        The total shipping cost rounded to 2 decimal places,
        or None if item_type is in the UNMAIlABLE category.
    """
    cost = 0

    if item_type == "REGULAR_POST_CARD":        #takes the item type and gives the cost rounded to the 2nd decimal
        for i in range(zone_change):
            cost += .03
        return round(.20 + cost,2)
    elif item_type == "LARGE_POST_CARD":    #takes the item type and gives the cost rounded to the 2nd decimal
        for i in range(zone_change):
            cost += 0.03
        return round(0.37 + cost,2)
    elif item_type == "ENVELOPE":       #takes the item type and gives the cost rounded to the 2nd decimal
        for i in range(zone_change):
            cost += 0.04
        return round(0.37 + cost,2)
    elif item_type == "LARGE_ENVELOPE": #takes the item type and gives the cost rounded to the 2nd decimal
        for i in range(zone_change):
            cost += 0.05
        return round(0.60 + cost,2)
    elif item_type == "PACKAGE":        #takes the item type and gives the cost rounded to the 2nd decimal
        for i in range(zone_change):
            cost += 0.25
        return round(2.95 + cost,2)
    elif item_type == "LARGE_PACKAGE":      #takes the item type and gives the cost rounded to the 2nd decimal
        for i in range(zone_change):
            cost += 0.35
        return round(3.95 + cost,2)
    


def main():
    """
    Description: This is the main function where it takes in data and it spits out the 
    number that correspondes with the price without saying the exact price with a $. 
    
    
    """
    while True:
        while True:
            data = input("Enter data. ").split(", ")        #takes the entered data and seperates it for the variables below
            try:            #make sure the code and inputs work
                length = float(data[0])         #takes first element from data
                height = float(data[1])     #takes second element from data
                thickness = float(data[2])  #takes the third element from data
                start_zip = int(data[3])    #takes the 4th element from data
                end_zip = int(data[4])      #takes the 5th element from data
                break
            except ValueError:      #if there is an error tell the user to fix it
                print("Please put in correct measurements, and make sure to use numbers. Or use a space in between data.")
        distance_around = length + 2 * (height + thickness)                           #this is the formula for distance around
        item_type = determine_item(length, height, thickness, distance_around)      #gets the type of item

        if item_type == "UNMAILABLE":           #if it is unmailable tell the user so
            print(item_type)

        else:                   #print the shipping cost for the mailing
            zone_change = get_distance(start_zip, end_zip)
            cost = shipping_cost(zone_change, item_type)
            print(f"{cost:.2f}")

main()
    