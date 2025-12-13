import random
from typing import Dict, List, Optional, Tuple


class Man:
    def __init__(self, name: str, preference: Dict[str, int]):
        self.name = name
        self.preference = preference  # Dictionary: woman's name -> preference rank
        self.status: Optional[str] = None  # Partner's name if matched, None if unmatched
        self.unproposed_preference: List[str] = list(preference.keys())  # Women not yet proposed to
    
    def __repr__(self):
        return f"Man(name={self.name}, status={self.status})"


class Woman:
    def __init__(self, name: str, preference: Dict[str, int]):
        self.name = name
        self.preference = preference  # Dictionary: man's name -> preference rank
        self.status: Optional[str] = None  # Partner's name if matched, None if unmatched
    
    def __repr__(self):
        return f"Woman(name={self.name}, status={self.status})"


def select(unmatched_men: List[Man]) -> Man:
    """
    Selects a free (unmatched) man arbitrarily from the input list of unmatched men.
    """
    return random.choice(unmatched_men)


def propose(men: List[Man], women: List[Woman], man: Man) -> Tuple[List[Man], List[Woman]]:
    """
    The man proposes to the next woman on his preference list who he has not yet proposed to.
    The woman's status is updated based on her preferences.
    Returns the updated lists of men and women.
    """
    # Ensure that the man still has women to propose to
    if not man.unproposed_preference:
        return men, women  # If no women left to propose, return the lists unchanged

    # Find the first woman that the man hasn't proposed to
    woman_name = man.unproposed_preference.pop(0)  # Pop the first woman from his preference list
    woman = next(w for w in women if w.name == woman_name)

    # Woman is considering the proposal
    if woman.status is None:
        # Woman is free, so she accepts the proposal
        woman.status = man.name
        man.status = woman.name
    else:
        # Woman is already matched, but needs to check if she prefers the new man
        current_partner_name = woman.status
        if woman.preference[man.name] < woman.preference[current_partner_name]:
            # She prefers the new man, so she switches partners
            # Update current partner status to unmatched
            current_partner = next(m for m in men if m.name == current_partner_name)
            current_partner.status = None
            current_partner.unproposed_preference.append(woman_name)  # He will propose to this woman later

            # Accept the new proposal
            woman.status = man.name
            man.status = woman.name
        else:
            # She prefers her current partner, so the man remains unmatched
            man.unproposed_preference.append(woman_name)  # He will propose to this woman later
    
    # Return the updated lists
    unmatched_men = [m for m in men if m.status is None]
    unmatched_women = [w for w in women if w.status is None]
    
    return unmatched_men, unmatched_women


def stable_marriage(men: List[Man], women: List[Woman]) -> Tuple[List[Man], List[Woman]]:
    # Initialize the unmatched lists
    unmatched_men = [man for man in men if man.status is None]
    unmatched_women = [woman for woman in women if woman.status is None]

    # Run the iterative improvement algorithm
    while unmatched_men:
        # Select a free man
        man = select(unmatched_men)
        
        # Propose to a woman and update the lists
        unmatched_men, unmatched_women = propose(men, women, man)
    
    return men, women


if __name__ == '__main__':
    # Create some sample men and women with preferences
    men = [
        Man("A", {"X": 1, "Y": 2, "Z": 3}),
        Man("B", {"X": 2, "Y": 1, "Z": 3}),
        Man("C", {"X": 3, "Y": 1, "Z": 2})
    ]
    
    women = [
        Woman("X", {"A": 1, "B": 2, "C": 3}),
        Woman("Y", {"A": 2, "B": 1, "C": 3}),
        Woman("Z", {"A": 3, "B": 1, "C": 2})
    ]
    
    # Call the stable marriage algorithm
    men, women = stable_marriage(men, women)
    
    # Display the results (final matches)
    print("Final Matches:")
    for man in men:
        print(f"{man.name} is matched with {man.status}")
    for woman in women:
        print(f"{woman.name} is matched with {woman.status}")
