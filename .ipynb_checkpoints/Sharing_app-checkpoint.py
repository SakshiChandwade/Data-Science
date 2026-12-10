class ExpenseSharing:
    def __init__(self, friends):
        self.friends = friends
        self.balances = {friend: 0 for friend in friends}
        
    def add_expense(self,payer, amount, participants):
        split_amount = amount / len(participants)
        for participant in participants:
            self.balances[participant] -= split_amount
        self.balances[payer] += amount
                
    def calculate_settlement(self):
        creditors = []
        debtors = []
        for friend, balances in self.balances.items():
            if balances > 0:
                creditors.append((friend, balances))
            elif balances < 0:
                debtors.append((friend, -balances))
                
                while debtors and creditors :
                    debtor, debt_amount = debtors.pop()
                    creditor, credit_amount = creditors.pop()
                    payment = min(debt_amount, credit_amount)
                    print(f"{debtor} owes {creditor}: Rs.{payment:.2f}")
                   
                    if debt_amount > payment :
                        debtors.append((debtor,debt_amount - payment))
                        if credit_amount> payment:
                            creditors.append((creditor,credit_amount - payment))


if __name__ == "__main__":
    names_input = input("Enter the names of friends separated by commas: ")
    friends = [friend.strip() for friend in names_input.split(",")]
    app = ExpenseSharing(friends)

    while True:
        payer = input("Enter payer name (or type 'done' to finish): ")
        if payer.lower() == 'done':
            break
        amount = float(input("Enter amount: "))
        participants_input = input("Enter participants separated by commas: ")
        participants = [p.strip() for p in participants_input.split(",")]
        app.add_expense(payer, amount, participants)

    print("Final Settlement")
    expense_sharing.calculate_settlement()