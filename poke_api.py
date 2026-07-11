'''
Library for interacting with the PokeAPI.
https://pokeapi.co/
'''
import requests
import pastebin_api


POKE_API_URL = 'https://pokeapi.co/api/v2/pokemon/'

def main():
    # Test out the get_pokemon_info() function
    # Use breakpoints to view returned dictionary
    poke_info = get_pokemon_info("Rockruff")
    return

def get_pokemon_info(pokemon_name):
    """Gets information about a specified Pokemon from the PokeAPI.

    Args:
        pokemon_name (str): Pokemon name (or Pokedex number)

    Returns:
        dict: Dictionary of Pokemon information, if successful. Otherwise None.
    """    
    # TODO: Clean the Pokemon name parameter    
    pokemon_name = str(pokemon_name).strip().lower()
    
    # check if pokemon is an empty string 
    if pokemon_name == '':
        print("Error: No Pokemon name specified.")
        return
    
    # TODO: Build a clean URL and use it to send a GET request
    url = POKE_API_URL + pokemon_name
    
    # send GET request for pokemon info
    print(f'Getting information for {pokemon_name}...', end='')
    resp_msg = requests.get(url)
    
    # TODO: If the GET request was successful, convert the JSON-formatted message body text to a dictionary and return it    
    # check if request was succesful
    if resp_msg.status_code == requests.codes.ok:
        print(f'Success')
        # return dictionary of pokemon 
        return resp_msg.json()
    # TODO: If the GET request failed, print the error reason and return None    
    else:
        print('Failure.')
        print(f'Response code: {resp_msg.status_code}({resp_msg.reason})')

    return

if __name__ == '__main__':
    main()