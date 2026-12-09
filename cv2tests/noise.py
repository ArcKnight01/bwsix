import numpy as np
from numpy.lib.function_base import average
import cv2
import matplotlib.pyplot as plt
from matplotlib import cm

noise = np.random.randn(1024)
variance = np.var(noise)
print("noise\n", noise, "\nvariance\n", variance)

noise1 = np.random.randn(1024)
noise2 = np.random.randn(1024)
noise3 = np.random.randn(1024)
noise4 = np.random.randn(1024)
noise5 = np.random.randn(1024)

sum1 = noise1 + noise2
sum2 = sum1 + noise3 
sum3 = sum2 + noise4
sum4 = sum3 + noise5

avg1 = sum1 / 2.0
avg2 = sum2 / 3.0
avg3 = sum3 / 4.0
avg4 = sum4 / 5.0


print("averages\n", avg1, "\n", avg2, "\n", avg3,"\n", avg4, "\n")
print(np.var(noise1))
print(np.var(avg1))
print(np.var(avg2))
print(np.var(avg3))
print(np.var(avg4))

size = 1024
noises = []
sum = np.array(1024)
avgs = []
variances = []
j = 0
for i in range(5):
    noises.append(np.random.random(size))

for noise in noises:
    sum = sum + noise
    j+=1
    avgs.append(sum / j)
    print(noise)
    print(sum)

for avg in avgs:
    print(avg)
    a = np.var(avg)
    variances.append(a)
    print(a, "variance")


noise = np.random.randn(1024, 1)
for i in range(0,5):
    n = i + 1
    noise_smoothed = cv2.boxFilter(noise, cv2.CV_32F, (1,n))
    variance_smoothed = np.var(noise_smoothed)
    print("variance of noise_smoothed", n, "is", variance_smoothed)

zeroes = np.zeros(1024)
print(zeroes[27])
zeroes[27] = 1
print(zeroes[27])
zeroes1 = np.copy(zeroes)
zeroes2 = np.copy(zeroes)
zeroes3 = np.copy(zeroes)
zeroes4 = np.copy(zeroes)

sum1 = zeroes 
sum2 = sum1 + zeroes1
sum3 = sum2 + zeroes2
sum4 = sum3 + zeroes3
sum5 = sum4 + zeroes4

avg1 = sum1
avg2 = sum2 / 2.0
avg3 = sum3 / 3.0
avg4 = sum4 / 4.0
avg5 = sum5 / 5.0

print(avg1)
print(avg2)
print(avg3)
print(avg4)
print(avg5)

# ROC
SNR = 4.7
noise = np.random.randn(1024,1)
sigp = np.sqrt(SNR) + noise
thresh = np.linspace(np.min(noise), np.max(sigp), num=100)
pd = np.zeros((100,1))
pf = np.zeros((100,1))
for n in range(100):
    pd[n] = len(sigp[sigp>thresh[n]])/1024
    pf[n] = len(noise[noise>thresh[n]])/1024
plt.plot(pf, pd)
plt.ylabel('Probability of Detection')
plt.xlabel('Probability of False Alarm')

plt.show()
"""
SNR = 4.7
noise = np.random.randn(1024,1)
sigp = np.sqrt(SNR) + noise
thresh = np.linspace(np.min(noise), np.max(sigp), num=100)
pd = np.zeros((100,1))
pf = np.zeros((100,1))
for n in range(100):
    pd[n] = len(sigp[sigp>thresh[n]])/1024
    pf[n] = len(noise[noise>thresh[n]])/1024
plt.plot(pf, pd)
plt.ylabel('Probability of Detection')
plt.xlabel('Probability of False Alarm')

plt.show()
"""
###
"""
For our navigation problem we will need to detect (and identify) buoys of specific colors.
Reducing noise by averaging multiple measurements will not be a good option because the
frame rate of the Pi camera is only about 1 frame per 2 seconds, and we are moving
through the water so the scene is changing relatively quickly. However, these buoys will be
collections of pixels bundled together with similar color so there may be an opportunity to
average in the spatial dimensions. This is a 2-dimensional version of our signal in step 7.
Can our smoothing approach help us here? Let’s try it.
"""

#help for all people
image = cv2.imread("message_Aidan.jpg")
print(image.shape)

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

hue_turtle = hsv_image[:,:, 0]
saturation_turtle = hsv_image[:,:, 1]
value_turtle = hsv_image[:,:,2]

red_turtle = rgb_image[:,:, 0]
green_turtle = rgb_image[:,:, 1]
blue_turtle = rgb_image[:,:,2]

num_plots = 6
fig, ax = plt.subplots(1,num_plots, figsize=(15,10))

#normal plotting
ax[0].imshow(red_turtle, cmap ="Reds")
ax[1].imshow(green_turtle, cmap="Greens")
ax[2].imshow(blue_turtle, cmap="Blues")

ax[3].imshow(hue_turtle)
ax[4].imshow(saturation_turtle)
ax[5].imshow(value_turtle)

#plot the colorbar
fig.colorbar(cm.ScalarMappable(), ax=ax)
plt.show()

hfilt = cv2.boxFilter(hue_turtle, cv2.CV_32F,(100,100))
sfilt = cv2.boxFilter(saturation_turtle, cv2.CV_32F,(100,100))
vfilt = cv2.boxFilter(value_turtle, cv2.CV_32F,(100,100))

rfilt = cv2.boxFilter(red_turtle, cv2.CV_32F,(100,100))
gfilt = cv2.boxFilter(green_turtle, cv2.CV_32F,(100,100))
bfilt = cv2.boxFilter(blue_turtle, cv2.CV_32F,(100,100))

num_plots = 6
fig, ax = plt.subplots(1,num_plots, figsize=(15,10))

#normal plotting
ax[0].imshow(rfilt, cmap = "Reds")
ax[1].imshow(gfilt, cmap="Greens")
ax[2].imshow(bfilt, cmap="Blues")

ax[3].imshow(hfilt)
ax[4].imshow(sfilt)
ax[5].imshow(vfilt)

#plot the colorbar
fig.colorbar(cm.ScalarMappable(), ax=ax)
plt.show()

num_plots = 4
fig, ax = plt.subplots(1,num_plots, figsize=(15,10))

# ax[0].imshow(red_turtle, cmap = "Reds")
# ax[1].imshow(green_turtle, cmap="Greens")
# ax[2].imshow(blue_turtle, cmap="Blues")

ax[0].imshow(hsv_image[:,:,1])
ax[1].imshow(hfilt)
ax[2].imshow(rgb_image[:,:,1])
ax[3].imshow(gfilt)

#plot the colorbar
fig.colorbar(cm.ScalarMappable(), ax=ax)
plt.show()
