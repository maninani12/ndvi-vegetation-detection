import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# Load image
img = Image.open("image.jpg")
img = np.array(img)

# Extract channels
red = img[:, :, 0].astype(float)
green = img[:, :, 1].astype(float)

# Simulate NIR
nir = green

# NDVI calculation
ndvi = (nir - red) / (nir + red + 1e-5)

# NEW PART (add this)
veg_mask = ndvi > 0.2

# Show results
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Vegetation Mask")
plt.imshow(veg_mask, cmap='gray')
plt.axis('off')

plt.subplot(1,2,2)
plt.title("NDVI Output")
plt.imshow(ndvi, cmap='RdYlGn')
plt.colorbar()
plt.axis('off')

plt.show()