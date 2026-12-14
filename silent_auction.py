print('''

               .__
              /~=\X~=\,
              Y)=_,~\=J7\,
              .+  `~=\_`~D
            .W'       :*+!
            @ ~\=_,   |,
           |!     `~=\_K
           @           P
          :!          |'
          Z           #W~\=_,
          5\=_,      |#P    `~=\_
          \,  `~=\_  @ ~\=_,     ~\=_,
        ._/!       ~8!     `~=\_     `~=\_
        | ~\=_,   //'           ~\=_,     ~\=_, _
        YG=\_ `~=\W,                `~=\_     `V ~\=_,
         `~=_~~==_,P                     ~\=_, |     `~=\_
             ~~\==/'                         `V_          ~\=,
  |XXXXXXXXXXXXXXXXXXXX8                        ~\=_,       |W
 P~~~~~~~~~~~~~~~~~~~~~~~V                          `~\=_, .*W
 ~V********************M~~                               `~+~M
r=+*********************==q
|                         |
K~T~T~T~T~T~T~T~T~T~T~T~T~T

''')



print("Welcome to the Silent Auction")

def find_high_bidder(bidding_dictionary):
    winner = ""
    highest_bid = 0
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of {highest_bid}")

bids = {}
continue_bidding = True

while continue_bidding:
    name = input("What is your name?: ")
    price = int(input("How much would you like to bid?: "))
    bids[name] = price
    should_continue = input("Are there any other people? Type yes or no:\n").lower()
    
    if should_continue == "no":
        continue_bidding = False
        find_high_bidder(bids)
    elif should_continue == "yes":
        print("\n" * 100)
