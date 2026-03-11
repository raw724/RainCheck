import os
import pandas as pd
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator, load_img, img_to_array
from tensorflow.keras.applications import VGG16
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.models import Model


# Directory structure
trainingDirectory = 'C:/Users/Russell Walton/OneDrive - Government of Jersey Education Department/rain_images/Training data'
validationDirectory = 'C:/Users/Russell Walton/OneDrive - Government of Jersey Education Department/rain_images/Validation data'

# Image size and number of training images
imageSize = (256, 256)
noOfTrainingImages = 21
noOfValidationImages = 21

# Image rescaling
trainingDatagen = ImageDataGenerator(rescale=1.0/255.0)
validationDatagen = ImageDataGenerator(rescale=1.0/255.0)

# Load images from directory
trainingGenerator = trainingDatagen.flow_from_directory(
    trainingDirectory,
    target_size = imageSize,
    batch_size = noOfTrainingImages,
    class_mode = 'binary'
	)
	
validationGenerator = validationDatagen.flow_from_directory(
    validationDirectory,
    target_size = imageSize,
    batch_size = noOfValidationImages,
    class_mode = 'binary'
	)

# VGG16
	
# Determing the VGG16 model attributes
basicModel = VGG16(weights = 'imagenet', include_top = False, input_shape = (256, 256, 3))
x = Flatten()(basicModel.output)
x = Dense(1, activation='sigmoid')(x)  # Sigmoid is for binary classification
# Creating the model
model = Model(inputs=basicModel.input, outputs=x)
# Compiling model
model.compile(optimizer=Adam(learning_rate=0.001), loss='binary_crossentropy', metrics=['accuracy'])


# Checking the training and validation samples
print(f"Training samples: {trainingGenerator.samples}")
print(f"Validation samples: {validationGenerator.samples}")


steps_per_epoch = trainingGenerator.samples // noOfTrainingImages
validation_steps = validationGenerator.samples // noOfValidationImages


# Model training
history = model.fit(
    trainingGenerator,
    validation_data = validationGenerator,
    epochs=10, # one complete pass through the entire training dataset during the training process
    steps_per_epoch=trainingGenerator.samples // noOfTrainingImages, # the number of batches of samples that the model processes during one epoch. Batch - subset of data
    validation_steps=validationGenerator.samples // noOfValidationImages
    )



# ouput portion of the code



def rainDatePrediction(inputDate, predictionType, imageDirectory, model):

    inputMonthDay = pd.to_datetime(inputDate).strftime('%m-%d')
    rainPredictions = []
    
    for imageFile in os.listdir(imageDirectory):
       
       # image label format 'YYYY-MM-DD.png'
       imageDate = imageFile.split('.')[0]
    
       if imageDate.endswith(inputMonthDay):
           imagePath = os.path.join(imageDirectory, imageFile)
           image = load_img(imagePath, target_size=(256,256))
           imageArray = img_to_array(image) / 255
           imageArray = np.expand_dims(imageArray, axis = 0)
           
           # predict using trained model
           prediction = model.predict(imageArray)[0][0]
           rainPredictions.append(prediction)
    # creating a user output for the inputted date 
    if predictionType == "userPrediction": 
        if len(rainPredictions) > 0:
            averageProbability = np.mean(rainPredictions)
            if averageProbability > 0.5:
                return "Yes it is likely to rain on " + inputDate
            else:
                return "No it is unlikely to rain on " + inputDate
        else:
            return "No historical data for " + inputDate
    elif predictionType == "instantPrediction":
        if len(rainPredictions) > 0:
            averageProbability = np.mean(rainPredictions)
            if averageProbability > 0.5:
                return "Today (" + inputDate + "), it is likely to rain. "
                return "Today (" + inputDate + "), it is unlikely to rain "
        else:
            return "No historical data present to accuretly predict today's (" + inputDate + ") forecast. "


