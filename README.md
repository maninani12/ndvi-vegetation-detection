# 🌱 NDVI Vegetation Detection using Python

## 📌 Overview
This project demonstrates vegetation detection using the NDVI (Normalized Difference Vegetation Index) technique from satellite/aerial imagery. It applies basic remote sensing concepts using Python to identify vegetation regions.

---

## 🛰️ What is NDVI?
NDVI (Normalized Difference Vegetation Index) is used to analyze vegetation by comparing the reflectance of Near-Infrared (NIR) and Red light.

Formula:

NDVI = (NIR - Red) / (NIR + Red)

- Higher values → Healthy vegetation  
- Lower values → Soil / non-vegetation  

---

## 🎯 Objective
- To apply remote sensing concepts practically  
- To detect vegetation regions from imagery  
- To visualize vegetation distribution  

---

## ⚙️ Technologies Used
- Python  
- NumPy  
- Matplotlib  
- Pillow (PIL)  

---

## 🚀 Methodology

1. Load satellite/aerial image  
2. Extract Red channel  
3. Simulate NIR using Green channel (approximation)  
4. Compute NDVI using formula  
5. Apply threshold to classify vegetation  
6. Visualize results  

---

## 📊 Output

### NDVI Visualization
- Green → Vegetation  
- Yellow → Moderate vegetation  
- Red → Non-vegetation  

### Vegetation Mask
- White → Vegetation  
- Black → Non-vegetation  

---

## 📁 Project Structure
