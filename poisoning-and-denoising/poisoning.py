#MiniProjectPath3
import numpy as np
import matplotlib.pyplot as plt
# Import datasets, classifiers and performance metrics
from sklearn import datasets, svm, metrics
from sklearn.model_selection import train_test_split
#import models
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.decomposition import KernelPCA
import matplotlib.pyplot as plt
import copy


rng = np.random.RandomState(1)
digits = datasets.load_digits()
images = digits.images
labels = digits.target

#Get our training data
X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.6, shuffle=False)

def dataset_searcher(number_list,images,labels):
  image_found = []
  label_found = []

  for num in number_list:
    idx = np.where(labels == num)[0][0]
    image_found.append(images[idx])
    label_found.append(labels[idx])
    
  return image_found, label_found

def print_numbers(images,labels):
  plot_num = min(10, len(images))
  fig, axes = plt.subplots(1, len(images), figsize=(15, 3))
  for axs, img, label in zip(axes, images, labels):
    axs.imshow(img, cmap='gray')
    axs.set_title(f'Label: {label}')
    axs.axis('off')
  plt.show()

class_numbers = [2,0,8,7,5]
#Part 1
class_number_images , class_number_labels = dataset_searcher(class_numbers, images, labels)
#Part 2
print_numbers(class_number_images , class_number_labels )

model_1 = GaussianNB()

#however, before we fit the model we need to change the 8x8 image data into 1 dimension
# so instead of having the Xtrain data beign of shape 718 (718 images) by 8 by 8
# the new shape would be 718 by 64
X_train_reshaped = X_train.reshape(X_train.shape[0], -1)

X_test_reshaped = X_test.reshape(X_test.shape[0], -1)
#Now we can fit the model
model_1.fit(X_train_reshaped, y_train)
#Part 3 Calculate model1_results using model_1.predict()
model1_results = model_1.predict(X_test_reshaped)


def OverallAccuracy(results, actual_values):
  correct_predictions = np.sum(results == actual_values)
  Accuracy = correct_predictions / len(actual_values)  
  return Accuracy


# Part 4
Model1_Overall_Accuracy = OverallAccuracy(model1_results, y_test)
print("The overall results of the Gaussian model is " + str(Model1_Overall_Accuracy))


#Part 5
allnumbers = [0,1,2,3,4,5,6,7,8,9]
allnumbers_images, allnumbers_labels = dataset_searcher(allnumbers, images, labels)
print_numbers(allnumbers_images, allnumbers_labels)


#Part 6
#Repeat for K Nearest Neighbors
model_2 = KNeighborsClassifier(n_neighbors=10)
model_2.fit(X_train_reshaped, y_train)
model2_results = model_2.predict(X_test_reshaped)
Model2_Overall_Accuracy = OverallAccuracy(model2_results, y_test)
print("The overall results of the KNN model is " + str(Model2_Overall_Accuracy))


#Repeat for the MLP Classifier
model_3 = MLPClassifier(random_state=0)
model_3.fit(X_train_reshaped, y_train)
model3_results = model_3.predict(X_test_reshaped)
Model3_Overall_Accuracy = OverallAccuracy(model3_results, y_test)
print("The overall results of the MLP model is " + str(Model3_Overall_Accuracy))

#Part 8
#Poisoning
# Code for generating poison data. There is nothing to change here.
noise_scale = 10.0
poison = rng.normal(scale=noise_scale, size=X_train.shape)

X_train_poison = X_train + poison

X_train_poison_reshaped = X_train_poison.reshape(X_train_poison.shape[0], -1)
#Part 9-11
#Determine the 3 models performance but with the poisoned training data X_train_poison and y_train instead of X_train and y_train
model_1.fit(X_train_poison_reshaped, y_train)
model_2.fit(X_train_poison_reshaped, y_train)
model_3.fit(X_train_poison_reshaped, y_train)
print("Poisoned Gaussian Accuracy: " + str(OverallAccuracy(model_1.predict(X_test_reshaped), y_test)))
print("Poisoned KNN Accuracy: " + str(OverallAccuracy(model_2.predict(X_test_reshaped), y_test)))
print("Poisoned MLP Accuracy: " + str(OverallAccuracy(model_3.predict(X_test_reshaped), y_test)))

#Part 12-13
# Denoise the poisoned training data, X_train_poison. 
# hint --> Suggest using KernelPCA method from sklearn library, for denoising the data. 
# When fitting the KernelPCA method, the input image of size 8x8 should be reshaped into 1 dimension
# So instead of using the X_train_poison data of shape 718 (718 images) by 8 by 8, the new shape would be 718 by 64
kpca = KernelPCA(n_components=64, fit_inverse_transform=True, random_state=0)
X_train_kpca = kpca.fit_transform(X_train_poison_reshaped)
X_train_denoised = kpca.inverse_transform(X_train_kpca)
#X_train_denoised = # fill in the code here


#Part 14-15
#Determine the 3 models performance but with the denoised training data, X_train_denoised and y_train instead of X_train_poison and y_train
#Explain how the model performances changed after the denoising process.
model_1.fit(X_train_denoised, y_train)
model_2.fit(X_train_denoised, y_train)
model_3.fit(X_train_denoised, y_train)
print("Denoised Gaussian Accuracy: " + str(OverallAccuracy(model_1.predict(X_test_reshaped), y_test)))
print("Denoised KNN Accuracy: " + str(OverallAccuracy(model_2.predict(X_test_reshaped), y_test)))
print("Denoised MLP Accuracy: " + str(OverallAccuracy(model_3.predict(X_test_reshaped), y_test)))