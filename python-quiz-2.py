#Python Quiz 2
#Fork this repository to your own GitHub account and complete the following tasks in the pythonquiz2.py file.

#Submit a URL link to your completed repository ON GITHUB on Moodle. 

#variables: show an example of variable assignment and usage. Be sure to print the variable to demonstrate its value.
name = "Garrett"
former_profession = "marine"
hobby = "gaming"
print("Hi, my name is " + name + ", I am former " + former_profession + " and love " + hobby + ".")

#data types: demonstrate at least three different data types (e.g., integer, string, list) and print their types using the type() function.
name = "Garrett"
age = 28
favorite_games = ["Halo Reach", "Helldivers 2", "Rocket League"]
print("My name is " + str(name) + ",")
print("I am " + str(age) + " years old.")
print("My favorite games are:", favorite_games)  


#functions: define a simple function that takes an argument and returns a value. Call the function and print the result.
def calculate_budget(monthly_income, monthly_expenses):
    """Calculates disposable income based on monthly income and expenses.

    Args:
        monthly_income: total monthly income
        monthly_expenses: total monthly expenses

    Returns:
    float: budget (monthly_income - monthly_expenses)
    """
    monthly_income = 5000 # example income
    monthly_expenses = 3000 # example expenses
    budget = (monthly_income - monthly_expenses) # calculate budget
    return budget # return budget

budget = calculate_budget(monthly_income=5000, monthly_expenses=3000) # call the function
print("Your budget is $" + str(budget)) # print the result

#classes: create a simple class with an __init__ method and one other method. Instantiate the class and call the method, printing the result.
class Pet:
    def __init__(self, name):
        self.name = name

class Cat(Pet):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def meow(self):
        return f"{self.name} says Merr!"
cat = Cat("Bean", "Tabby")
print(cat.meow())  # Output: Bean says Merr!

class MainecooneCat(Cat):
    def __init__(self, name, color, favorite_foods):
        super().__init__(name, color)
        self.favorite_foods = favorite_foods
        favorite_foods = ["chicken", "wetfood"]

    def show_favorite_foods(self):
        return f"{self.name}'s favorite foods: {', '.join(self.favorite_foods)}"







