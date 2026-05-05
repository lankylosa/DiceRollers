import matplotlib.pyplot as plt
from collections import defaultdict
import math
class Dice:
    """
    A class that represents a single die with defined face labels or face count.

    Args:
        faces (int | List[int]): An integer to represent the number of faces, 
            or a list containing the label on each face.
    """
    def __init__(self, faces):
            if isinstance(faces, int):
                self.face_count = faces
                self.face_labels = list(range(1, faces + 1))
            elif isinstance(faces, list):
                self.face_count = len(faces)
                self.face_labels = faces
            else:
                raise TypeError("faces must be an int or a list of integers")

    def roll(self): 
        """
        Simulates rolling the die once.

        Returns:
        int: The label of the outcome/chosen face.
        """
        import random
        return random.choice(self.face_labels)
    def roll_n(self, times):
        """
        Simulates rolling the die multiple times.

        Args:
            times (int): The number of rolls to perform.

        Returns:
            List[int]: A list of results for each roll.
        """
        rolls = []
        for i in range(times):
            rolls.append(self.roll())
        return rolls
class DiceRoll:
    """
    Represents a roll of multiple dice, optionally with a modifier.

    Attributes:
        dice (List[Dice]): A list of `Dice` objects representing the dice to roll.
        count (List[int]): A list of integers representing how many times each die is rolled.
        modifier (int): A numeric modifier to add to the total roll result.

    Args:
        roll (List[Tuple[Dice, int]]): A list of tuples where each tuple contains a `Dice` object 
            and the number of times it should be rolled.
        modifier (int | None): An optional modifier to add to the total result. Defaults to 0.
    """
    def __init__(self, roll, modifier=0):
        self.dice = [die for die, _ in roll]
        self.count = [count for _, count in roll]
        self.modifier = modifier

    def roll(self):
        """
        Performs a roll of all dice with their respective counts and adds the modifier.

        Returns:
        Tuple[int, List[int]]: A tuple where the first element is the total roll result (including the modifier), 
        and the second element is a list of the individual rolls contributing towards the total.
        """
        individual_rolls = []
        total = 0
        for die, count in zip(self.dice, self.count):
            for _ in range(count):
                total += die.roll()
                individual_rolls.append(total)
        return total + self.modifier , individual_rolls

    def possible_outcomes(self):
        """
        Calculates all possible outcomes of rolling the dice with their respective counts and modifier.
    
        Returns:
        List[Tuple[int, List[int]]]: A list of all possible total outcomes and their corresponding individual rolls.
        """
        allrolls = []
        from itertools import product
        for die, count in zip(self.dice, self.count):
            allrolls.append(list(product(die.face_labels, repeat=count)))
        print(allrolls)
        possible_outcomes = []
        for rolls in allrolls:
            for combo in rolls:
                combinations = sum(combo) + self.modifier
                possible_outcomes.append((combinations, combo))
            
        return possible_outcomes

class RollAnalyser:
    """
    Analyses a DiceRoll instance to compute outcome frequencies and plot histograms.
    Args:
        dice_roll (DiceRoll): A DiceRoll instance to analyse.
    """
    def __init__(self, dice_roll: DiceRoll):
        self.roll = dice_roll

    def calc_roll_histogram(self) -> dict[int, int]:
        """
        Computes how many ways each outcome total can be achieved.
        Returns:
            dict[int, int]: A dictionary mapping each outcome total to its frequency count.
        """
        outcome_counts = defaultdict(int)
        for total, combo in self.roll.possible_outcomes():
            outcome_counts[total] += 1
        return dict(sorted(outcome_counts.items()))

    def calc_roll_average(self) -> float:
        """
        Calculates the average outcome across all possible outcomes.
        Returns:
            float: The mean outcome value.
        """
        histogram = self.calc_roll_histogram()
        total_outcomes = sum(histogram.values())
        weighted_sum = sum(outcome * count for outcome, count in histogram.items())
        return weighted_sum / total_outcomes

    def calc_roll_std(self) -> float:
        """
        Calculates the standard deviation across all possible outcomes.
        Returns:
            float: The standard deviation of outcome values.
        """
        histogram = self.calc_roll_histogram()
        total_outcomes = sum(histogram.values())
        mean = self.calc_roll_average()
        variance = sum(count * (outcome - mean) ** 2
                       for outcome, count in histogram.items()) / total_outcomes
        return math.sqrt(variance)

    def plot_histogram(self, histogram: dict[int, int] | None = None) -> None:
        """
        Plots the outcome frequency distribution as a bar chart.
        Args:
            histogram (dict[int, int] | None): A precomputed histogram to plot.
                If None, computes it automatically.
        """
        if histogram is None:
            histogram = self.calc_roll_histogram()

        totals = list(histogram.keys())
        counts = list(histogram.values())

        plt.figure(figsize=(10, 6))
        plt.bar(totals, counts, color='steelblue', edgecolor='black', width=0.8)
        plt.xlabel('Outcome Total')
        plt.ylabel('Number of Ways')
        plt.title('Outcome Distribution')
        plt.xticks(totals)
        plt.tight_layout()
        plt.show()

roll = DiceRoll([(Dice(6), 2)])   # 4d4
analyser = RollAnalyser(roll)

print(analyser.calc_roll_histogram())

print(analyser.calc_roll_average())

print(analyser.calc_roll_std())

analyser.plot_histogram()

