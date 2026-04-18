import json
from datetime import datetime

# Daily Planner class
class DailyPlanner:
    def __init__(self, name, hometown, favorite_color, age):
        # Save basic information
        self.name = name
        self.hometown = hometown
        self.favorite_color = favorite_color
        self.age = age
        self.hours_slept = 0
        self.tasks_completed = 0
        self.tasks_remaining = 0
        self.favorite_task = ""
        self.energy_level = 0
        self.average_tasks_per_hour = 0
        self.learning_minutes = 0
        self.gratitude_item = ""
        self.stats = {}
    
    def set_sleep(self, hours_slept):
        self.hours_slept = hours_slept
    
    def set_tasks(self, tasks_completed, tasks_remaining):
        self.tasks_completed = tasks_completed
        self.tasks_remaining = tasks_remaining
    
    def set_favorite_task(self, favorite_task):
        self.favorite_task = favorite_task
    
    def set_energy_level(self, energy_level):
        self.energy_level = energy_level
    
    def set_productivity(self, average_tasks_per_hour, learning_minutes, gratitude_item):
        self.average_tasks_per_hour = average_tasks_per_hour
        self.learning_minutes = learning_minutes
        self.gratitude_item = gratitude_item
    
    def calculate_completion_rate(self):
        total_tasks = self.tasks_completed + self.tasks_remaining
        if total_tasks > 0:
            return (self.tasks_completed / total_tasks) * 100
        else:
            return 0
    
    def generate_detailed_report(self):
        # list of categories
        energy_categories = ["Very Low", "Low", "Moderate", "Good", "Excellent"]
        
        # tuple with thresholds
        energy_thresholds = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        
        completion_rate = self.calculate_completion_rate()
        
        # create the dictionary
        self.stats = {}
        self.stats["name"] = self.name
        self.stats["age"] = self.age
        self.stats["energy_level"] = self.energy_level
        self.stats["tasks_completed"] = self.tasks_completed
        self.stats["completion_rate"] = completion_rate
        self.stats["learning_minutes"] = self.learning_minutes
        self.stats["energy_category"] = ""
        self.stats["productivity_score"] = 0
        
        # use the tuple to find the right category
        category_found = False
        for i in range(len(energy_thresholds)):
            threshold = energy_thresholds[i]
            min_val = threshold[0]
            max_val = threshold[1]
            if self.energy_level >= min_val and self.energy_level <= max_val:
                self.stats["energy_category"] = energy_categories[i]
                category_found = True
                break
        
        # default if not found
        if category_found == False:
            self.stats["energy_category"] = energy_categories[0]
        
        # calculate the score
        productivity_factors = [completion_rate, self.energy_level * 10, self.learning_minutes / 10]
        total_score = 0
        for factor in productivity_factors:
            total_score = total_score + factor
        num_factors = len(productivity_factors)
        self.stats["productivity_score"] = total_score / num_factors
        
        
        print("\n" + "="*50)
        print("DETAILED ANALYSIS REPORT")
        print("="*50)
        print(f"Name: {self.stats['name']}")
        print(f"Age: {self.stats['age']} years old")
        print(f"Energy Level: {self.stats['energy_level']}/10 - {self.stats['energy_category']}")
        print(f"Tasks Completed: {self.stats['tasks_completed']}")
        print(f"Completion Rate: {self.stats['completion_rate']:.1f}%")
        print(f"Learning Time: {self.stats['learning_minutes']} minutes")
        print(f"Overall Productivity Score: {self.stats['productivity_score']:.2f}/100")
        print("="*50)
        
        return self.stats
    
    def save_data_to_file(self, filename="user_data.json"):
        try:
            # try to read the file if it exists
            try:
                f = open(filename, "r", encoding="utf-8")
                all_data = json.load(f)
                f.close()
            except FileNotFoundError:
                all_data = []
            except json.JSONDecodeError:
                # corrupted file, starting fresh
                print("Warning: The JSON file was corrupted. Starting with a new file.")
                all_data = []
            
            # add the date
            new_stats = self.stats.copy()
            now = datetime.now()
            date_str = now.strftime("%Y-%m-%d %H:%M:%S")
            new_stats["date"] = date_str
            
            all_data.append(new_stats)
            
            # write to the file
            f = open(filename, "w", encoding="utf-8")
            json.dump(all_data, f, indent=4, ensure_ascii=False)
            f.close()
            
            print(f"\nData saved successfully to: {filename}")
        except PermissionError:
            print(f"\nError: Cannot write to {filename}. Permission denied.")
            print("Please check the file or folder permissions.")
        except OSError as e:
            print(f"\nSystem error during save: {e}")
            print("Please verify that the file path is valid.")
        except Exception as e:
            print(f"\nUnexpected error during save: {e}")
            print("The data could not be saved.")
    
    def show_summary(self):
        total_tasks = self.tasks_completed + self.tasks_remaining
        completion_rate = self.calculate_completion_rate()
        print("Summary:")
        print(f"- Name: {self.name}")
        print(f"- Hometown: {self.hometown}")
        print(f"- Favorite color: {self.favorite_color}")
        print(f"- Age: {self.age}")
        print(f"- Total tasks planned: {total_tasks}")
        print(f"- Completion rate: {completion_rate:.1f}%")
        print(f"- Favorite task: {self.favorite_task}")
        print(f"- Energy level: {self.energy_level}")


# Main program
print("Welcome to the Daily Planner App!")

name = input("What is your name? ")
print(f"Hello, {name}!")

hometown = input("What city are you in right now? ")
favorite_color = input("What is your favorite color ? ")

# age validation
while True:
    age = int(input("How old are you? "))
    if age >= 0:
        break
    print("Age must be >= 0. Please try again.")
future_age = age + 5
print(f"In five years you will be {future_age}.")

# Create DailyPlanner instance
planner = DailyPlanner(name, hometown, favorite_color, age)

# sleep hours validation
while True:
    hours_slept = float(input("How many hours did you sleep last night? "))
    if 0 <= hours_slept <= 24:
        break
    print("Hours slept must be between 0 and 24. Please try again.")
minutes_slept = hours_slept * 60
print(f"That is equal to {minutes_slept} minutes of sleep.")
planner.set_sleep(hours_slept)

# tasks validation
while True:
    tasks_completed = int(input("How many tasks did you finish today? "))
    if tasks_completed >= 0:
        break
    print("Number of tasks must be >= 0. Please try again.")

while True:
    tasks_remaining = int(input("How many tasks are still pending? "))
    if tasks_remaining >= 0:
        break
    print("Number of tasks must be >= 0. Please try again.")

planner.set_tasks(tasks_completed, tasks_remaining)

favorite_task = input("Which task felt the most rewarding? ")
planner.set_favorite_task(favorite_task)

# energy level validation
while True:
    energy_level = int(input("Rate your energy today from 1 to 10: "))
    if 1 <= energy_level <= 10:
        break
    print("Energy level must be between 1 and 10. Please try again.")

planner.set_energy_level(energy_level)

# Show summary
planner.show_summary()

# productive hours validation
while True:
    average_tasks_per_hour = float(input("Average number of productive hours today? "))
    if 0 <= average_tasks_per_hour <= 24:
        break
    print("Productive hours must be between 0 and 24. Please try again.")

# learning minutes validation
while True:
    learning_minutes = int(input("Minutes spent learning something new? "))
    if learning_minutes >= 0:
        break
    print("Learning minutes must be >= 0. Please try again.")

gratitude_item = input("Name one thing you're grateful for today: ")

planner.set_productivity(average_tasks_per_hour, learning_minutes, gratitude_item)

if average_tasks_per_hour > 0:
    tasks_per_hour = tasks_completed / average_tasks_per_hour
else:
    tasks_per_hour = 0

print(f"You completed about {tasks_per_hour:.2f} tasks per productive hour.")
print(f"You invested {learning_minutes} minutes in learning and felt thankful for {gratitude_item}.")

# Generate and save report using the class
planner.generate_detailed_report()
planner.save_data_to_file()

print("\nThanks for using the Daily Planner App!")
