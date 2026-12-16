class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        lines = [f'{self.name:*^30}']
        for item in self.ledger:
            lines.append(f"{item['description'][:23]:<23}{item['amount']:>7.2f}")
        lines.append(f'Total: {self.get_balance():.2f}')
        return '\n'.join(lines)


def create_spend_chart(categories):
    spent_per_category = []

    for category in categories:
        spent = sum(-item['amount'] for item in category.ledger if item['amount'] < 0)
        spent_per_category.append(spent)

    total_spent = sum(spent_per_category)

    percentages = [
        int((spent / total_spent) * 100) // 10 * 10 if total_spent > 0 else 0
        for spent in spent_per_category
    ]

    lines = ['Percentage spent by category']

    for level in range(100, -1, -10):
        line = f'{level:>3}| '
        for pr in percentages:
            line += 'o  ' if pr >= level else '   '
        lines.append(line)

    lines.append('    ' + '-' * (len(categories) * 3 + 1))

    max_len = max((len(category.name) for category in categories), default=0)

    for i in range(max_len):
        line = '     '
        for category in categories:
            if i < len(category.name):
                line += f'{category.name[i]}  '
            else:
                line += '   '
        lines.append(line)

    return '\n'.join(lines)


if __name__ == '__main__':
    food = Category('Food')
    food.deposit(1000, 'initial deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant and more food for dessert')

    clothing = Category('Clothing')
    food.transfer(50, clothing)
    clothing.withdraw(25.55)

    auto = Category('Auto')
    auto.deposit(1000, 'initial deposit')
    auto.withdraw(15)

    print(food)
    print()
    print(create_spend_chart([food, clothing, auto]))
