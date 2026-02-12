import random

# 1 usage / encapsulation in action
class AviatorGame:
    def __init__(self):
         self.total_collected = 0   # Private attribute
         self.fake_win_threshold = 1000000  # When collected money crosses this, give one person a big win

    # 1 usage / Method/ behaviour to display collected amount
    def get_multiplier(self, bet_amount):
    #  Update collected amount
     self.total_collected += bet_amount

     # Logic to ring outcome
     if self.total_collected < self.fake_win_threshold:
        #   Loose most of the time 
     print (f"User {i} bet Ksh {bet}. plane crashed at {result:.2f}x")
