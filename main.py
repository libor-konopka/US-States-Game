import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

# 1. Načtení dat pomocí Pandas
data = pd.read_csv("50_states.csv")
all_states = data.state.to_list() # Převedeme sloupec států na seznam pro rychlou kontrolu
guessed_states = []

while len(guessed_states) < 50:
    # Zeptáme se uživatele (a rovnou převedeme na Title Case, např. "ohio" -> "Ohio")
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 States Correct",
                                    prompt="What's another state's name?").title()

    # Možnost ukončení hry
    if answer_state == "Exit":
        break

    # 2. Kontrola, zda stát existuje v našem seznamu
    if answer_state in all_states:
        guessed_states.append(answer_state)
        
        # 3. Pandas Magie: Vytáhneme řádek pro daný stát
        state_data = data[data.state == answer_state]
        
        # 4. Vykreslení na mapu
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        # Vytáhneme souřadnice X a Y z toho řádku (state_data.x je Series, musíme vzít hodnotu)
        t.goto(int(state_data.x.item()), int(state_data.y.item()))
        t.write(answer_state)

# (Volitelné) Uložení států, které jsi neuhodl, do CSV (pro učení)
missing_states = [state for state in all_states if state not in guessed_states]
new_data = pd.DataFrame(missing_states)
new_data.to_csv("states_to_learn.csv")