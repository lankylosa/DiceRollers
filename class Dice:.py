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
    def roll_n(times):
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
FirstDice = Dice(6)
print(FirstDice.roll_n(30)) 
