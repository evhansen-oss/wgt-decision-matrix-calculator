from bakery import assert_equal
from dataclasses import dataclass
from drafter import *

hide_debug_information()
set_website_title("Weighted Decision Matrix Calculator")
set_website_framed(False)
set_site_information(author="Evelynn Hansen",
                     description="""A decision matrix calcualtor that guides users
                                  through the process of deciding between difficult
                                  options based on weighted criteria.""",
                     sources=["https://nanoglobals.com/tools/decision-matrix/", 
                              "https://ilovefreesw.github.io/WeightedDecisionMatrix/",
                             "https://calcimator.com/calculators/math-statistics/decision-matrix"],
                     planning=["Final Project 0_ Pick a Project.pdf", 
                              "Final Project 1_ Design.pdf",
                              "Final Project 3_ Feedback.pdf",
                              "Final Project 4_ Update.pdf"],
                     links=["https://github.com/evhansen-oss/wgt-decision-matrix-calculator.git"],
                     server=None)

set_website_style("terminal")

@dataclass
class Option:
    name: str
    scores: list[int]
    total_score: float
    
@dataclass
class Criterion:
    name: str
    weight: int
    
@dataclass
class State:
    message: str
    options: list[Option]
    criteria: list[Criterion]
    winner: str
    
INTRODUCTION = """A decision matrix is a mathematical way of deciding between multiple complex options.
                  They are often used in processes like engineering design and product development, but
                  can be used for any complicated decision. A weighted decision matrix uses weighted
                  criteria, where each aspect of an option has a varying importance in the final outcome,
                  to provide a total score for each option that will help you determine the best decision
                  to take. Click the button below to get started."""

NAMING_OPTIONS = """Name all of the options that you are deciding between. Select the amount of options
                    that you want to name (up to 5) before inputing their names."""

NAMING_CRITERIA = """Name the criteria that you will use to make your decision. What qualities do you want
                     the winning option to have? Select the amount of criteria (up to 5) before inputing
                     their names."""

WEIGHING_CRITERIA = """Select weights for your criteria. A weight represents how important the criterion is
                       for your decision process. In this decision matrix, weights are represented by
                       percentages of 100, so be sure to only input numbers from 1-99. Your weights should
                       add up to 100."""

SCORING_OPTIONS = """Now score each of your options against each criterion, on a scale of 1-10 (1 being
                     the least aligned with the criteria and 10 being the most). Click 'Next' to score
                     the next option."""

def apply_weight(weight: int, score: int) -> float:
    """
    This helper function takes in a numerical weight,
    which is a number from 1-99 and represents a
    percentage of 100, and converts that number into
    a float that represents the decimal form of that
    weight. Then it multiplies the provided score (1-10)
    by that float in order to calculate a value that
    represents a sub-score of one option based on one
    criterion.
    
    Args:
        weight (int): the numerical value from 1-99 that
                      the user provided on the 'weigh_criteria'
                      page, and that represents a percentage of
                      100
        score (int): the score that the user provided on the
                     'score_options' page that correspondes with
                     the same criterion that the given weight
                     correspondes to
        
    Return:
        float: the sub-score of one option based on the given
               criterion weight and score
    """
    converted_weight = weight / 100
    return score * converted_weight

assert_equal(apply_weight(70, 4), 2.8)
assert_equal(apply_weight(20, 9), 1.8)
assert_equal(apply_weight(50, 6), 3.0)

def calculate_option(option: Option, criteria: list[Criterion]) -> float:
    """
    This is a helper function that takes in an Option and
    a list of Criterion in order to calculate the total score
    of one Option, based on the weights and scores provided
    by the user during the program. A higher weight value
    and a higher score value will result in a high score,
    and vice versa.
    
    Args:
        option (Option): the option that is being scored
        criteria (list[Criterion]): all of the criteria that the user
                                    established with the 'name_criteria'
                                    page (each Criterion has a numerical
                                    weight that represents a percentage of
                                    100)
        
    Return:
        float: the total score of the option provided in the argument's
               function call
    """
    weighted_scores = []
    for index, criterion in enumerate(criteria):
        weighted_scores.append(apply_weight(criterion.weight, option.scores[index]))
        
    total = 0.0
    for score in weighted_scores:
        total = total + score
    
    return total

assert_equal(calculate_option(Option("Red", [2, 3, 4], 0.0),
                              [Criterion("A color", 25),
                               Criterion("Nice", 25),
                               Criterion("Unique", 50)]), 3.25)
assert_equal(calculate_option(Option("Elephant", [9, 3, 2], 0.0),
                              [Criterion("Friendliness", 40),
                               Criterion("Diet", 20),
                               Criterion("Rarity", 10)]), 4.4)

@route
def index(state: State) -> Page:
    """
    This function represents the introduction page, which
    provides an overall description of the website and
    has a Button named 'Start a New Decision Matrix' that
    brings the user to the first step of the program.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'name_options' page, which prompts the
              user to type in the names of the options
              that they are trying to decide between
    """
    return Page(state, [
         Header("Weighted Decision Matrix Calculator"),
         Paragraph(state.message),
         Button("Start a New Decision Matrix", "name_options")
         ])

assert_equal(index(State(INTRODUCTION,
                   [Option("", [0, 0, 0, 0, 0], 0.0), Option("", [0, 0, 0, 0, 0], 0.0)],
                   [Criterion("", 0), Criterion("", 0)],
                   "")),
             Page(State(INTRODUCTION,
                   [Option("", [0, 0, 0, 0, 0], 0.0), Option("", [0, 0, 0, 0, 0], 0.0)],
                   [Criterion("", 0), Criterion("", 0)],
                   ""), [
                 Header("Weighted Decision Matrix Calculator"),
                 Paragraph(INTRODUCTION),
                 Button("Start a New Decision Matrix", "name_options")
         ]))
    
@route
def name_options(state: State) -> Page:
    """
    This function prompts the user to input the options that
    they are trying to decide between. The page starts with
    two TextBoxes for writing names, but the user can click
    an 'Add Option' Button to add one TextBox to this page.
    The user can input a maximum of 5 names with this function,
    and it returns the 'save_criteria' route when the user clicks
    the 'Next' Button.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: either the 'add_option' route if the user
              clicks the 'Add Option' Button, or the
              'save_options' route if they click 'Next'
              after having provided all their option names
    """
    state.message = NAMING_OPTIONS
    
    textboxes = []
    for index, option in enumerate(state.options):
        textboxes.append("\nOption " + str(index+1) + ":")
        textboxes.append(TextBox("option_" + str(index+1), state.options[index].name))
        
    content = []
    content.append(state.message)
    content.append("\n")
    content.append(Button("Add Option", "add_option"))
    for item in textboxes:
        content.append(item)
    content.append("\n")
    content.append(Button("Next", "save_options"))
        
    return Page(state, content)
                   
@route
def add_option(state: State) -> Page:
    """
    This function is called when the user clicks the
    'Add Option' Button on the 'name_options' page,
    and updates the state to have another empty Option
    value in the options field of the state. If the
    user clicks on the Button and there are already 5
    options listed in the state, the function will not
    add another Option and will just return the same
    'name_options' page as before.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'name_options' page, which will not
              show any differences if the list of options
              in the state is has 5 elements when the
              'Add Option' Button is clicked
    """
    if len(state.options) >=5:
        return name_options(state)
    state.options.append(Option("", [0, 0, 0, 0, 0], 0.0))
    return name_options(state)

@route
def save_options(state: State, option_1: str, option_2: str, option_3: str ="", option_4: str="", option_5: str="") -> Page:
    """
    This function takes in the values that the user gave
    on the 'name_options' page, which asked them to state which
    options they are trying to decide between, and saves those
    values to the state. Then it brings the user to the 'name_criteria'
    page, where they will name the criterion that they want to use
    to decide between the established options.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'name_criteria' page
    """
    for index, option in enumerate(state.options):
        if index == 0:
            option.name = option_1
        elif index == 1:
            option.name = option_2
        elif index == 2:
            option.name = option_3
        elif index == 3:
            option.name = option_4
        elif index == 4:
            option.name = option_5
            
    return name_criteria(state)

@route
def name_criteria(state: State) -> Page:
    """
    This function prompts the user to input the criteria that
    they would like to use to decide between the options they
    provided on the 'name_options' page. The page starts with
    two TextBoxes for writing names, but the user can click
    an 'Add Criterion' Button to add one TextBox to this page.
    The user can input a maximum of 5 names with this function,
    and it returns the 'save_criteria' route when the user clicks
    the 'Next' Button.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: either the 'add_criteria' route if the user
              clicks the 'Add Criterion' Button, or the
              'save_criteria' route that will save the values
              they provided
    """
    state.message = NAMING_CRITERIA
    
    textboxes = []
    for index, criterion in enumerate(state.criteria):
        textboxes.append("\nCriterion " + str(index+1) + ":")
        textboxes.append(TextBox("criterion_" + str(index+1), state.criteria[index].name))
        
    content = []
    content.append(state.message)
    content.append("\n")
    content.append(Button("Add Criterion", "add_criterion"))
    for item in textboxes:
        content.append(item)
    content.append("\n")
    content.append(Button("Next", "save_criteria"))
    
    return Page(state, content)

@route
def add_criterion(state: State) -> Page:
    """
    This function is called when the user clicks the
    'Add Criterion' Button on the 'name_criteria' page,
    and updates the state to have another empty Criterion
    value in the criteria field of the state. If the
    user clicks on the Button and there are already 5
    criteria listed in the state, the function will not
    add another Criterion and will just return the same
    'name_criteria' page as before.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'name_criteria' page, which will not
              show any differences if the list of criteria
              in the state is has 5 elements when the
              'Add Criterion' Button is clicked
    """
    if len(state.criteria) >=5:
        return name_criteria(state)
    state.criteria.append(Criterion("", 0))
    return name_criteria(state)

@route
def save_criteria(state: State, criterion_1: str, criterion_2: str, criterion_3: str ="", criterion_4: str="", criterion_5: str="") -> Page:
    """
    This function takes in the values that the user gave
    on the 'name_criteria' page, which asked them to state which
    criteria they would like to use to decide between their
    options, and saves those values to the state. Then it brings
    the user to the 'weigh_criteria' page, where they will
    assign appropriate weights to each of the criteria they
    establish.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'weigh_criteria' page
    """
    for index, criterion in enumerate(state.criteria):
        if index == 0:
            criterion.name = criterion_1
        elif index == 1:
            criterion.name = criterion_2
        elif index == 2:
            criterion.name = criterion_3
        elif index == 3:
            criterion.name = criterion_4
        elif index == 4:
            criterion.name = criterion_5
            
    return weigh_criteria(state)
    
@route
def weigh_criteria(state: State) -> Page:
    """
    This function prompts the user to input numerical values
    from 1-99 in order to assign a reasonable weight to each
    of their options. The numerical value represents the
    percent out of a hundred that best shows the importance
    of the criterion. 80 would correspond to a higher importance
    and 20 would correspond to a lower importance.It returns the
    'save_weights' route through the 'Next' Button, which updates
    the state with the values the user put in.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'save_weights' route, which updates the
              state with the values the user inputs with the
              textboxes provided by this function
    """
    state.message = WEIGHING_CRITERIA
    
    textboxes = []
    for index, criterion in enumerate(state.criteria):
        textboxes.append(criterion.name + ":")
        textboxes.append(TextBox("weight_" + str(index+1), criterion.weight))
        textboxes.append("%")
        textboxes.append("\n")
        
    content = []
    content.append(state.message)
    content.append("\n")
    for item in textboxes:
        content.append(item)
    content.append(Button("Next", "save_weights"))
        
    return Page(state, content)

@route
def save_weights(state: State, weight_1: str, weight_2: str, weight_3: str="", weight_4: str="", weight_5: str="") -> Page:   
    """
    This function takes in the values given by the user on
    the 'weigh_criteria' page and updates the state with
    them. Then it brings the user to the next step in the
    program, which is the 'score_options' page.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'score_options' page, where the user
              will use the weights saved using this function
              along with the criteria to score each of their
              options
    """
    for index, criterion in enumerate(state.criteria):
        if index == 0:
            criterion.weight = int(weight_1)
        elif index == 1:
            criterion.weight = int(weight_2)
        elif index == 2:
            criterion.weight = int(weight_3)
        elif index == 3:
            criterion.weight = int(weight_4)
        elif index == 4:
            criterion.weight = int(weight_5)

    return score_options(state, 0)

@route
def score_options(state: State, options_index: int) -> Page:
    """
    This function makes up the option scoring section of the
    program, and provides the user with textboxes to input
    a score of the option based on the given criteria on a
    scale from 1-10. Only one option is scored at a time,
    and the 'Next' Button saves the scores and brings the
    user back to this page to score the next option.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'save_scores' route that updates the state
              with the values the user inputs with this function
    """
    state.message = SCORING_OPTIONS
    
    content = []
    content.append(state.message)
    content.append("\n")
    content.append("\n")
    content.append(bold(state.options[options_index].name))
    for index, criterion in enumerate(state.criteria):
        if index == 0:
            content.append("\n"+criterion.name+" ("+str(criterion.weight)+"%) :")
            content.append(TextBox("score_"+str(index+1),
                                   state.options[options_index].scores[index]))
        elif index == 1:
            content.append("\n"+criterion.name+" ("+str(criterion.weight)+"%) :")
            content.append(TextBox("score_"+str(index+1),
                                   state.options[options_index].scores[index]))
        elif index == 2:
            content.append("\n"+criterion.name+" ("+str(criterion.weight)+"%) :")
            content.append(TextBox("score_"+str(index+1),
                                   state.options[options_index].scores[index]))
        elif index == 3:
            content.append("\n"+criterion.name+" ("+str(criterion.weight)+"%) :")
            content.append(TextBox("score_"+str(index+1),
                                   state.options[options_index].scores[index]))
        elif index == 4:
            content.append("\n"+criterion.name+" ("+str(criterion.weight)+"%) :")
            content.append(TextBox("score_"+str(index+1),
                                   state.options[options_index].scores[index]))
    content.append("\n")
    content.append(Button("Next", "save_scores"))
    return Page(state, content)

@route
def save_scores(state: State, score_1: str, score_2: str, score_3: str="", score_4: str="", score_5: str="") -> Page:       
    """
    This function takes in the scores of one option from the
    'score_options' page and updates the state with the
    values the user gave on that page. Then it brings the user
    back to the 'score_options' page to score the next option
    listed in the state. If there are no more options left to
    score, this function will return the 'process_scores' route
    instead.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: either the 'score_options' page, where the user will
              score the next option in the state, or the 'process_scores'
              route if there are no more options left
    """
    if state.options[0].scores[0] == 0:
        options_index = 1
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[0].scores[0] = int(score_1)
            elif index == 1:
                state.options[0].scores[1] = int(score_2)
            elif index == 2:
                state.options[0].scores[2] = int(score_3)
            elif index == 3:
                state.options[0].scores[3] = int(score_4)
            elif index == 4:
                state.options[0].scores[4] = int(score_5)
    elif state.options[1].scores[0] == 0 and len(state.options) == 2:
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[1].scores[0] = int(score_1)
            elif index == 1:
                state.options[1].scores[1] = int(score_2)
            elif index == 2:
                state.options[1].scores[2] = int(score_3)
            elif index == 3:
                state.options[1].scores[3] = int(score_4)
            elif index == 4:
                state.options[1].scores[4] = int(score_5)
        return process_scores(state)
    elif state.options[1].scores[0] == 0 and len(state.options) > 2:
        options_index = 2
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[1].scores[0] = int(score_1)
            elif index == 1:
                state.options[1].scores[1] = int(score_2)
            elif index == 2:
                state.options[1].scores[2] = int(score_3)
            elif index == 3:
                state.options[1].scores[3] = int(score_4)
            elif index == 4:
                state.options[1].scores[4] = int(score_5)
    elif state.options[2].scores[0] == 0 and len(state.options) == 3:
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[2].scores[0] = int(score_1)
            elif index == 1:
                state.options[2].scores[1] = int(score_2)
            elif index == 2:
                state.options[2].scores[2] = int(score_3)
            elif index == 3:
                state.options[2].scores[3] = int(score_4)
            elif index == 4:
                state.options[2].scores[4] = int(score_5)
        return process_scores(state)
    elif state.options[2].scores[0] == 0 and len(state.options) > 3:
        options_index = 3
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[2].scores[0] = int(score_1)
            elif index == 1:
                state.options[2].scores[1] = int(score_2)
            elif index == 2:
                state.options[2].scores[2] = int(score_3)
            elif index == 3:
                state.options[2].scores[3] = int(score_4)
            elif index == 4:
                state.options[2].scores[4] = int(score_5)
    elif state.options[3].scores[0] == 0 and len(state.options) == 4:
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[3].scores[0] = int(score_1)
            elif index == 1:
                state.options[3].scores[1] = int(score_2)
            elif index == 2:
                state.options[3].scores[2] = int(score_3)
            elif index == 3:
                state.options[3].scores[3] = int(score_4)
            elif index == 4:
                state.options[3].scores[4] = int(score_5)
        return process_scores(state)
    elif state.options[3].scores[0] == 0 and len(state.options) > 4:
        options_index = 4
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[3].scores[0] = int(score_1)
            elif index == 1:
                state.options[3].scores[1] = int(score_2)
            elif index == 2:
                state.options[3].scores[2] = int(score_3)
            elif index == 3:
                state.options[3].scores[3] = int(score_4)
            elif index == 4:
                state.options[3].scores[4] = int(score_5)
    elif state.options[4].scores[0] == 0 and len(state.options) == 5:
        for index, criterion in enumerate(state.criteria):
            if index == 0:
                state.options[4].scores[0] = int(score_1)
            elif index == 1:
                state.options[4].scores[1] = int(score_2)
            elif index == 2:
                state.options[4].scores[2] = int(score_3)
            elif index == 3:
                state.options[4].scores[3] = int(score_4)
            elif index == 4:
                state.options[1].scores[4] = int(score_5)
        return process_scores(state)
    print(state.options)
    return score_options(state, options_index)

@route
def process_scores(state: State) -> Page:
    """
    This function takes in the option scores and criterion
    weights that have been saved to the state and calculates
    the total scores of each option. Then it compares all
    the scores to determine the 'winner', or the option
    that has the highest score. After it does the calculations
    it brings the user to a results page.
    
    Args:
        state (State): the current state of the program, which contains
                       option scores and criterion weights that are
                       used to calculate an overall score for each
                       option
        
    Return:
        Page: a results page that states which option 'won' and
              provides the specific scores of each option for
              comparison
    """
    for option in state.options:
        option.total_score = round(calculate_option(option, state.criteria), 2)

    maximum = state.options[0].total_score
    winner = state.options[0].name
    for option in state.options:
        if option.total_score >= maximum:
            maximum = option.total_score
            winner = option.name
            
    content = []
    content.append("The winner is " + winner + "! Check the results for ties.")
    content.append("\n")
    content.append("\nResults:")
    for option in state.options:
        content.append("\n"+option.name+" scored "+str(option.total_score))
    content.append("\n")
    content.append(Button("Score Again", "reset_option_scores"))
    content.append(Button("Start a New Decision Matrix", "reset_state"))
    return Page(state, content)

@route
def reset_option_scores(state: State) -> Page:
    """
    This function is called when the user reaches the
    results page and clicks the 'Score Again' Button.
    It resets only the option_scores fields nested in
    the state and brings the user back to the
    'score_options' page.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'score_options' page
    """
    for option in state.options:
        option.scores = [0, 0, 0, 0, 0]
    return score_options(state, 0)

@route
def reset_state(state: State) -> Page:
    """
    This function is called when the user reaches the
    end of a decision matrix and clicks the 'Start a
    New Decision Matrix' Button.
    It changes all the state fields to empty or
    zero values, then brings the user to the 'name_options'
    page.
    
    Args:
        state (State): the current state of the program
        
    Return:
        Page: the 'name_options' page, which is the first
              page that the user starts to input values
    """
    state = State(NAMING_OPTIONS,
                   [Option("", [0, 0, 0, 0, 0], 0.0), Option("", [0, 0, 0, 0, 0], 0.0)],
                   [Criterion("", 0), Criterion("", 0)],
                   "")
    return name_options(state)

start_server(State(INTRODUCTION,
                   [Option("", [0, 0, 0, 0, 0], 0.0), Option("", [0, 0, 0, 0, 0], 0.0)],
                   [Criterion("", 0), Criterion("", 0)],
                   ""))
