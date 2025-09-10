

class CreditCard:
    
    

    def __init__(self, name, card_num, debt=0):
        
        if not card_num.isdigit() or len(card_num) != 12:
            raise ValueError("Card number must be exactly 12 digits")
        
        self._card_num = card_num
        self._debt = int(debt)  # Ensure debt is always an integer
        self.name = name
        self._limit = 100000  # Default credit limit
        used_no = set()
        used_nums = set()

        if card_num in used_nums:  
            raise ValueError("This card number already exists")  
        else:
            used_nums.add(card_num)


    @property
    def card_num(self):
        return self._card_num

    @property
    def debt(self):
        return self._debt

    @property
    def limit(self):
        return self._limit



    def debit(self, amount):
        amount = int(amount)

        if amount <= 0:
            return "Amount must be positive"

        if self._debt + amount > self._limit:
            return "Insufficient funds"

        self._debt += amount
        return f"{amount} has been charged. Current debt: {self._debt}"



    def credit(self, amount):
        amount = int(amount) #Ensure the amount user inputs is always an int

        #If the amount were negative (error):
        if amount <= 0:
            return "Amount must be positive"

        if self._debt == 0:
            return "You have no debt to pay"

        # Cap payment at current debt
        if amount >= self._debt:
            #we force the amount given by the user to equal the amount of debt
            amount = self._debt  #We wrote this so that the amount could be returned in the string
            self._debt = 0
            return f"{amount} has been paid. Your debt is now fully cleared!"

        self._debt -= amount
        return f"{amount} has been paid. Current debt: {self._debt}"

    def masked_card(self):
        return "**** **** **** " + str(self._card_num)[-4:]

