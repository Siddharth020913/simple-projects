print('''
  ██████╗███████╗ █████╗ ███████╗ █████╗ ██████╗ 
 ██╔════╝██╔════╝██╔══██╗██╔════╝██╔══██╗██╔══██╗
 ██║     █████╗  ███████║███████╗███████║██████╔╝
 ██║     ██╔══╝  ██╔══██║╚════██║██╔══██║██╔══██╗
 ╚██████╗███████╗██║  ██║███████║██║  ██║██║  ██║
  ╚═════╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝''')


alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
             'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input( "Type encode to encrypt Type decode to decrypt:\n" ).lower() 
text = input( "Type your message:\n" ).lower() 
shift = int(input( "Type the shift number:\n" )) 

if direction == "encode": 
    def encrypt(original_text, shift_amount): 
        cypher_text = "" 
        for letter in original_text: 
            if letter in alphabets:
                shifted_position = (alphabets.index(letter) + shift_amount) 
                shifted_position %= len(alphabets) 
                cypher_text += alphabets[shifted_position] 
            else:
                cypher_text += letter
        print(f"Here is the encoded result : {cypher_text}" ) 
        
    encrypt(original_text=text, shift_amount=shift) 

elif direction == "decode": 
    def decrypt(original_text, shift_amount): 
        cypher_text = "" 
        for letter in original_text: 
            if letter in alphabets:
                shifted_position = (alphabets.index(letter)) - shift_amount 
                shifted_position %= len(alphabets) 
                cypher_text += alphabets[shifted_position] 
            else:
                cypher_text += letter
        print(f"Here is the decoded result : {cypher_text}") 
        
    decrypt(original_text= text, shift_amount= shift)