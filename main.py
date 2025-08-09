import turtle
import pandas

screen=turtle.Screen()
screen.title("7 Continent locating game")
image="7_continents_img2.gif"
screen.addshape(image)
turtle.shape(image)
data=pandas.read_csv("continent.csv")
all_continents=data.continents.to_list()
guessed_continents=[]


while len(guessed_continents)<7:
    answer_continents = screen.textinput(title=f"{len(guessed_continents)}/7 continents Correct",
                                    prompt="what's the aother continents name?").title()
    if answer_continents=="Exit":
        missing_continent=[]
        for con in all_continents:
            if con not in guessed_continents:
                missing_continent.append(con)
        new_data=pandas.DataFrame(missing_continent)
        new_data.to_csv("continent_to_learn.csv")
        break
    if answer_continents in all_continents:
        guessed_continents.append(answer_continents)
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        continent_data=data[data.continents==answer_continents]
        t.goto(continent_data.x.item(),continent_data.y.item())
        t.write(answer_continents)