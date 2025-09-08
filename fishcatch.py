'''
Author: Julie Drogsvold
Date: 2 July 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 Homework 6
fishcatch.py
'''




def fish_dict_from_file(filename):

    '''
    The function has a single string parameter giving the name of a file to read
    '''


    '''
    A. In the function make a dictionary containing the mapping from the
    Numeric Species Code to the English fish name.
        1. For example, in your literal dictionary the key 1 will map to the value
        "Bream". If your literal dictionary is called fishmap then the
        following expression would be True: fishmap[1] == "Bream".
        2. You'll use this dictionary in the next step to get the name of each fish.
    '''
    fishmap = {
        1: "Bream",
        2: "Whitefish",
        3: "Roach",
        4: "?",
        5: "Smelt",
        6: "Pike",
        7: "Perch"
    }   # Fish species mapping dictionary

    '''
    B. Next create an empty dictionary and read each fish Species and Weight from
    the "fishcatch.dat" file into the dictionary, mapping the English name of
    each fish species onto a list containing the weights of all of the fish 
    of that type that were caught.
        1. i.e. for each different fish name the dictionary will contain a single list of
        floats.
            a. e.g. the dictionary will have one key-value pair for "Bream". The
            key will be "Bream" and the value will be a list of floats containing
            the weights of all of the Bream that were caught.
        2. Skip any fish that has a missing weight value (i.e. weight is “NA”).
    '''

    fish_dict = {} # Dictionary to hold fish names and their weights

    
    for line in open(filename): # Open the file for reading
        line = line.strip().split() # Read each line, strip whitespace, and split by whitespace
        species_code = int(line[1]) # Get the species code as an integer
        weight_str = line[2] # Get the weight as a string


        if weight_str == 'NA':
            continue # Skip to the next iteration if weight is "NA", assisted by AI / Copilot

        weight = float(weight_str) # Convert the weight to a float


        fish_name = fishmap.get(species_code, "?") # Get the fish name from the fishmap dictionary using the species code


        if fish_name not in fish_dict: # If the fish name is not already in the dictionary
            fish_dict[fish_name] = [] # Initialize an empty list for that fish name
        
        fish_dict[fish_name].append(weight) # Append the weight to the list for that fish name
    '''
    C. Return the dictionary that contains the fish names and weights.
    '''

    return fish_dict # End of fish_dict_from_file function




#==========================================================
def main():

    '''
    A. Call your function to get a dictionary of fish names and weights.
    '''
    fish_dict = fish_dict_from_file('fishcatch.dat') # Read the fish data from the file and create a dictionary

    '''
    B. Print a report showing for each fish the number of fish of that type, the name
    of the fish, and the mean weight of that fish type in grams.
        1. The report should show the fish in alphabetical order.
        2. Make it pretty as shown in the following example:
    
    # NAME MEAN WT
    11 ? 154.8g
    34 Bream 626.0g
    56 Perch 382.2g
    17 Pike 718.7g
    20 Roach 152.1g
    14 Smelt 11.2g
    6 Whitefish 531.0g


    NOTE: You will need to right justify the # by 4, left justify the 
    NAME by 10 and finally right justify the MEAN WT by 10, if you 
    pass 3 arguments to print. If you use string concatenation, 
    you will have to add to spaces in the appropriate positions.
    '''

    print(f"{'#':>4} {'NAME':<10} {'MEAN WT':>10}") # Print header for the report, assisted by copilot

    for fish_name in sorted(fish_dict.keys()): # Sort the fish names alphabetically
        weights = fish_dict[fish_name] # Get the list of weights for the current fish name
        mean_weight = sum(weights) / len(weights) # Calculate the mean weight of the fish type
        
        
        print(f"{len(weights):>4} {fish_name:<10} {mean_weight:>10.1f}g") # Print the report line for the current fish type with the count, name, and mean weight formatted correctly, assisted by copilot





if __name__ == '__main__':
    main()
