#imports needed:
import numpy as np                  #numerical functions
import matplotlib.pyplot as plt     #plotting tools
import cv2                          #opencv
from matplotlib import cm
image = cv2.imread("baby_shark.jpg")
print(image.shape)
assert image.shape == (1080, 1920, 3), "shape is incorrect"



blue_turtle = image[:,:, 0]
green_turtle = image[:,:, 1]
red_turtle = image[:,:,2]

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# lower = (30, 50, 35)
# upper = (72, 200, 110)
lower = (0, 38, 0)
upper = (150, 75, 255)
mask = cv2.inRange(hsv_image, lower, upper)

result_image = cv2.bitwise_and(hsv_image, hsv_image, mask=mask)
RGB_image = cv2.cvtColor(result_image, cv2.COLOR_HSV2RGB)
plt.imshow(RGB_image)

hue_turtle = hsv_image[:,:, 0]
saturation_turtle = hsv_image[:,:, 1]
value_turtle = hsv_image[:,:,2]

num_plots = 6
fig, ax = plt.subplots(1,num_plots, figsize=(15,10))

ax[0].imshow(red_turtle, cmap = "Reds")
ax[1].imshow(green_turtle, cmap="Greens")
ax[2].imshow(blue_turtle, cmap="Blues")

ax[3].imshow(hue_turtle)
ax[4].imshow(saturation_turtle)
ax[5].imshow(value_turtle)

#plot the colorbar
fig.colorbar(cm.ScalarMappable(), ax=ax)
plt.show()




