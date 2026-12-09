import cv2
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
import sys

file_name = "baby_turtle.jpg"
img = cv2.imread(file_name)
# assert img.shape == (194, 259, 3), "incorrect image size"
# plt.imshow(img)
# plt.show()
# img = np.flip(img, axis = 2)
plt.imshow(img)
plt.show()
color_red = (254,0,0)
color_yellow = (255,214,71)
data = np.reshape(img, (img.shape[0] * img.shape[1], 3)).astype(np.float32)

total_pixels = 50246
# assert data.shape == (total_pixels, 3), f"data shape is invalid, should be {(total_pixels, 3)}"
print(data.shape)
ret, label, center = cv2.kmeans(data, 3, None, (cv2.TERM_CRITERIA_MAX_ITER, 1000, 0.0001), 1000, cv2.KMEANS_RANDOM_CENTERS)
print(center)
center= [[255,0,0],[0,0,0],[255,255,255]]
for i in center:
    print(tuple(i))
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.scatter(data[(label==0).squeeze(),0], data[(label==0).squeeze(),1], data[(label==0).squeeze(),2], marker='o', c='k')
ax.scatter(data[(label==1).squeeze(),0], data[(label==1).squeeze(),1], data[(label==1).squeeze(),2], marker='o', c='r')
ax.scatter(center[0,0], center[0,1], center[0,2], marker='x', c='k')
ax.scatter(center[1,0], center[1,1], center[1,2], marker='x', c='r')
plt.show()

# center = np.uint8(center)
# res = center[label.flatten()]
# res2 = res.reshape(img.shape)

# plt.imshow(res2)
# plt.show()


# image = res2
# blue_turtle = image[:,:, 0]
# green_turtle = image[:,:, 1]
# red_turtle = image[:,:,2]

# hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# # lower = (30, 50, 35)
# # upper = (72, 200, 110)
# lower = (30, 70, 0)
# upper = (225, 235, 230)
# mask = cv2.inRange(hsv_image, lower, upper)

# result_image = cv2.bitwise_and(hsv_image, hsv_image, mask=mask)
# RGB_image = cv2.cvtColor(result_image, cv2.COLOR_HSV2RGB)
# plt.imshow(RGB_image)
# plt.show()
# new_image = cv2.cvtColor(RGB_image, cv2.COLOR_HSV2RGB)
# value_new_image = new_image[:,:,2]
# plt.imshow(value_new_image)
# plt.show()

# hue_turtle = hsv_image[:,:, 0]
# saturation_turtle = hsv_image[:,:, 1]
# value_turtle = hsv_image[:,:,2]

# num_plots = 6
# fig, ax = plt.subplots(1,num_plots, figsize=(15,10))

# ax[0].imshow(red_turtle, cmap = "Reds")
# ax[1].imshow(green_turtle, cmap="Greens")
# ax[2].imshow(blue_turtle, cmap="Blues")

# ax[3].imshow(hue_turtle)
# ax[4].imshow(saturation_turtle)
# ax[5].imshow(value_turtle)

# #plot the colorbar
# fig.colorbar(cm.ScalarMappable(), ax=ax)
# plt.show()


