import tkinter as tk
from tkinter import PhotoImage
from tkinter import*
from math import*
from random import*
from time import*
from rain import*
from tensorflow.keras.applications import VGG16
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.models import Model
from datetime import date

window = tk.Tk()
window.title("RainCheck")
#defining background attribiutes
canvasWidth, canvasHeight = 1000, 1000
background = tk.Canvas(window, width=canvasWidth, height=canvasHeight, background="white")
background.pack()

#importing the main logo
logoImage = PhotoImage(file= "Picture1.png")
resizedImage = logoImage.subsample(2, 2) 
background.create_image(canvasWidth/2, 175, image = resizedImage)
#importing mascot images
dogImage = PhotoImage(file= "dog.png")
resizedDogImage = dogImage.subsample(3, 3) 
background.create_image(850, 670, image = resizedDogImage)
catImage = PhotoImage(file= "cat.png")
resizedCatImage = catImage.subsample(3, 3) 
background.create_image(150, 670, image = resizedCatImage)



#making animated rain
#blank arrays for object values and drawn objects
rainX = []
rainY = []
rainSpeed = []
drawnRain = []

rainImage = PhotoImage(file = "Picture2.png")
resizedRainImage = rainImage.subsample(500,500)

#fill the arrays
for i in range(100):
    rainX.append(randint(0,canvasWidth))
    rainY.append(randint(0,canvasHeight))
    rainSpeed.append(randint(5,10))
    drawnRain.append(0) #placeholder to give it 100 values
        
def animateRain(): 
    for i in range(100):
        drawnRain[i] = background.create_image(rainX[i], rainY[i], image = resizedRainImage)
        rainY[i] = rainY[i] + rainSpeed[i] 
        
     #reset rain position when off window
        if rainY[i] > canvasHeight:
            rainY[i] = randint(-100, -10)
            rainX[i] = randint(0, canvasWidth)
            
    window.after(30, updateRain)

def updateRain():  
    for i in range(100): #deletes rain so it doesnt smudge/overlap
        background.delete(drawnRain[i])
    animateRain()

def stopRain():
    print("Rain is stopping!")
    for i in range(100):
        background.delete(drawnRain[i]) 








#adding input description text
background.create_text(500, 475, text="Enter the date you would like a rain forecast: (YYYY-MM-DD)", font=("Arial", 12), fill="black")

# user input box to pass to rain.py 
userInput = tk.Entry(window, width=20, bg="lightgrey", fg="black")
background.create_window(500, 500, window=userInput)

#defining variables
predictionText = None
thankText = None
errorText = None
accuracyText = None

def feedback():
    newWindow = tk.Toplevel()
    newWindow.title("RainCheck Feedback")
    newWindow.config(width=1000, height=1000)
    
    #defining background attribiutes
    canvasWidth, canvasHeight = 1000, 1000
    newBackground = tk.Canvas(newWindow, width=canvasWidth, height=canvasHeight, background="white")
    newBackground.pack()

    #importing the main logo
    logoImage = PhotoImage(file= "Picture1.png")
    resizedImage = logoImage.subsample(8, 8) 
    newBackground.create_image(150, 50, image = resizedImage)
    newWindow.logoImage = resizedImage
    
    #creating all the text and input boxes
    feedbackTitleText = newBackground.create_text(500, 200, text=("Feedback Form"), font=("Arial", 16), fill="orange")
    
    nameText = newBackground.create_text(350, 300, text=("Name:"), font=("Arial", 12), fill="black")
    nameInput = tk.Entry(newWindow, width=30, bg="lightgrey", fg="black")
    newBackground.create_window(500, 300, window=nameInput)
    
    emailText = newBackground.create_text(350, 325, text=("Email:"), font=("Arial", 12), fill="black")
    emailInput = tk.Entry(newWindow, width=35, bg="lightgrey", fg="black")
    newBackground.create_window(500, 325, window=emailInput)

    feedbackLabel = tk.Label(newWindow, text="Enter your feedback:", font=("Arial", 12), bg="white")
    newBackground.create_window(500, 375, window=feedbackLabel)

    feedbackBox = tk.Text(newWindow, height=10, width=50, font=("Arial", 12), bg="lightgrey")
    newBackground.create_window(500, 475, window=feedbackBox)
    
    def submitFeedback():
        global thankText, errorText
        
        #takes user inputs
        name = nameInput.get()
        email = emailInput.get()
        feedback = feedbackBox.get("1.0", tk.END).strip()
        
        if email.__contains__("@") + email.__contains__(".com"):
            if errorText != None:
                newBackground.delete(errorText)
            #puts feedbak details into file
            feedbackFile = open("User Feedback.txt", "a")
            feedbackFile.write(f"Name: {name}\n")
            feedbackFile.write(f"Email: {email}\n")
            feedbackFile.write(f"Feedback: {feedback}\n")
            feedbackFile.write("-" * 50 + "\n")  #for readability
            print("Feedback successfully saved!")
            
            if thankText != None:
                newBackground.delete(thankText)
            thankText = newBackground.create_text(500, 650, text=("Thank you for your feedback! \n Have a nice day, and stay ahead of the storm!"), font=("Arial", 14), fill="orange")
            
            #clears inputs
            nameInput.delete(0, tk.END)
            emailInput.delete(0, tk.END)
            feedbackBox.delete("1.0", tk.END)
        else:
            errorText = newBackground.create_text(700, 325, text=("That is not a valid email."), font=("Arial", 12), fill="red")

    submitButton = tk.Button(newWindow, text="Submit", command=submitFeedback, bg="lightblue", fg="black")
    newBackground.create_window(500, 700, window=submitButton)
    
    def closeWindow():
        newWindow.destroy()
    backButton = tk.Button(newWindow, text="Back", command=closeWindow, bg="lightblue", fg="black")
    newBackground.create_window(925, 70, window=backButton)

    return

# function to pass user input to 'rainDatePrediction' function  in rain.py
def prediction(date, yPosition, predictionType):
    global predictionText,predictionOutcome, accuracyText
    if predictionText != None:
        background.delete(predictionText)
    if accuracyText is not None:
        background.delete(accuracyText)    
    
    predictionOutcome = rainDatePrediction(date, predictionType, imageDirectory = 'C:/Users/Russell Walton/OneDrive - Government of Jersey Education Department/rain_images/Historical Images', model = model)
    print(rainDatePrediction(date, predictionType, imageDirectory = 'C:/Users/Russell Walton/OneDrive - Government of Jersey Education Department/rain_images/Historical Images', model = model))
    predictionText = background.create_text(500, yPosition, text=predictionOutcome, font=("Arial", 12, "underline"), fill="orange")

    #accuracy of prediction
    if predictionOutcome.__contains__("historical"):
        None
    else:
        predictionAccuracy = model.evaluate(trainingGenerator, verbose=0)[1] * 100
        accuracyText = background.create_text( 500, yPosition + 25, text=f"Prediction Accuracy: {predictionAccuracy:.2f}%", font=("Arial", 12), fill="blue")
    
    #prediction feedback button creation
    predictionFeedbackButton = tk.Button(window, text="Is this prediction not accurate? Click here to tell us why.", command=feedback, bg="lightgrey", fg="black")
    background.create_window(500, 750, window=predictionFeedbackButton)
    
    #checking if the prediction is for rain, then making rain
    if predictionOutcome == None:
        stopRain()
    elif predictionOutcome[:2] == "No":
        stopRain()
    elif predictionOutcome[:3] == "Yes":
        animateRain()
    elif predictionOutcome.__contains__("likely"):
        animateRain()
    elif predictionOutcome.__contains__("historical"):
        animateRain()
    else:
        stopRain()
    
#display current days prediction on startup of program
currentDate = str(date.today())
prediction(currentDate, 400, "instantPrediction")

# button to call rain predicition function from rain.py
def chosenPrediction():
    stopRain()
    inputDate = userInput.get()
    prediction(inputDate, 575, "userPrediction")
predictButton = tk.Button(window, text="Predict Rain", command=chosenPrediction, bg="lightblue", fg="black")
background.create_window(500, 530, window=predictButton)












window.mainloop()
