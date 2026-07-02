from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np

# Load trained model
model = load_model("brain_tumor_model.h5")

# Image path
img_path = r"Testing\glioma\test_image.jpg"

# Load and preprocess image
img = image.load_img(img_path, target_size=(224, 224))
img = image.img_to_array(img)
img = np.expand_dims(img, axis=0)
img = img / 255.0

# Predict
prediction = model.predict(img)

# Class names
class_names = ["glioma", "meningioma", "notumor", "pituitary"]

# Get predicted class
predicted_class = np.argmax(prediction)

print("Raw Prediction:", prediction)
print("Predicted Class Index:", predicted_class)
print("Predicted Class:", class_names[predicted_class])py
