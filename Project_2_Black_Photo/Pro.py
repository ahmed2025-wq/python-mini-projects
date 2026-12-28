import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# 1. قراءة الصورة وتحويلها لمصفوفة NumPy
img = Image.open("m.jpg")   # حط اسم أي صورة عندك في نفس الفولدر
img_arr = np.array(img)              # تحويلها لمصفوفة 3D

print("Original Shape:", img_arr.shape)  # مثلاً (720, 1280, 3)

# ---------------------------------------------------------
# 2. التحويل لأبيض وأسود (Grayscale) - الطريقة الاحترافية (Luminosity)
# العين البشرية أكثر حساسية للأخضر، ثم الأحمر، ثم الأزرق
# المعادلة: Gray = 0.299*R + 0.587*G + 0.114*B
# ---------------------------------------------------------
gray_arr = (
    0.299 * img_arr[:, :, 0] +
    0.587 * img_arr[:, :, 1] +
    0.114 * img_arr[:, :, 2]
).astype(np.uint8)  # تحويل القيم لأرقام صحيحة من 0 لـ 255

# ---------------------------------------------------------
# 3. تعديلات متقدمة إضافية في سطر واحد لكل فلتر!
# ---------------------------------------------------------
# أ) عكس الألوان (Negative Image)
negative_arr = 255 - img_arr

# ب) زيادة الإضاءة (Brightness) مع منع تجاوز 255 باستخدام np.clip
bright_arr = np.clip(img_arr.astype(np.int16) + 50, 0, 255).astype(np.uint8)

# ج) قلب الصورة أفقياً (Horizontal Flip / Mirror) باستخدام Slicing
flipped_arr = img_arr[:, ::-1, :]

# د) قص منتصف الصورة (Crop) باستخدام Slicing
h, w, _ = img_arr.shape
cropped_arr = img_arr[h//4 : 3*h//4, w//4 : 3*w//4, :]

# ---------------------------------------------------------
# 4. عرض وحفظ النتائج
# ---------------------------------------------------------
Image.fromarray(gray_arr).save("gray_output.jpg")

# عرض الكل جنب بعض للمقارنة
fig, axes = plt.subplots(2, 3, figsize=(12, 8))
axes[0, 0].imshow(img_arr);      axes[0, 0].set_title("Original")
axes[0, 1].imshow(gray_arr, cmap="gray"); axes[0, 1].set_title("Grayscale")
axes[0, 2].imshow(negative_arr); axes[0, 2].set_title("Negative")
axes[1, 0].imshow(bright_arr);   axes[1, 0].set_title("Brighter (+50)")
axes[1, 1].imshow(flipped_arr);  axes[1, 1].set_title("Flipped")
axes[1, 2].imshow(cropped_arr);  axes[1, 2].set_title("Cropped")

for ax in axes.ravel():
    ax.axis("off")

plt.tight_layout()
plt.show()
