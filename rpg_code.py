full_dot = '●'
empty_dot = '○'

def create_character(char_name, strength, intellect, charisma):
    
    if not isinstance(char_name, str):
        return 'The character name should be a string'
    if len(char_name) < 1:
        return 'The character should have a name'
    if len(char_name) > 10:
        return 'The character name is too long'
    if ' ' in char_name:
        return 'The character name should not contain spaces'
    if not isinstance(strength, int) or not isinstance(intellect, int) or not isinstance(charisma, int):
        return 'All stats should be integers'
    if strength < 1 or intellect < 1 or charisma < 1:
        return 'All stats should be no less than 1'
    if strength > 4 or intellect > 4  or charisma > 4 :
        return 'All stats should be no more than 4'
    stats_at_start = strength + intellect + charisma
    if stats_at_start != 7:
        return 'The character should start with 7 points'

    strength_stat = (full_dot * strength) + (empty_dot * (10 - strength))
    intellect_stat = (full_dot * intellect) + (empty_dot * (10 - intellect))
    charisma_stat = (full_dot * charisma) + (empty_dot * (10 - charisma))


    char_result = f"""{char_name}\nSTR {strength_stat}\nINT {intellect_stat}\nCHA {charisma_stat}"""



    return char_result
    


print(create_character('ren', 4, 2, 1))