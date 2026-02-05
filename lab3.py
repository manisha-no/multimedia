import numpy as np
import matplotlib.pyplot as plt
import cv2
from scipy import ndimage

class ImageEnhancer:

    def __init__(self, image_path=None):
        if image_path:
            self.image = cv2.imread(image_path)
            self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB)
        else:
            self.image = self.create_sample_image()

    def create_sample_image(self):
        img = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.rectangle(img, (50, 50), (150, 150), (255, 255, 255), -1)
        cv2.circle(img, (100, 100), 40, (128, 128, 128), -1)
        return img

    def show(self, images, titles, figsize=(15, 5)):
        fig, axes = plt.subplots(1, len(images), figsize=figsize)
        for ax, img, title in zip(axes, images, titles):
            ax.imshow(img, cmap="gray")
            ax.set_title(title)
            ax.axis("off")
        plt.tight_layout()
        plt.show()

    # -------------------------
    # Point Processing
    # -------------------------
    def brightness(self, value):
        return np.clip(self.image.astype(float) + value, 0, 255).astype(np.uint8)

    def contrast(self, factor):
        return np.clip(factor * (self.image.astype(float) - 128) + 128, 0, 255).astype(np.uint8)

    def gamma(self, gamma):
        table = np.array([((i / 255) ** (1 / gamma)) * 255 for i in range(256)]).astype("uint8")
        return cv2.LUT(self.image, table)

    def negative(self):
        return 255 - self.image

    # -------------------------
    # Filters
    # -------------------------
    def mean_filter(self, size=3):
        kernel = np.ones((size, size), np.float32) / (size * size)
        return cv2.filter2D(self.image, -1, kernel)

    def gaussian_filter(self, size=3, sigma=1):
        return cv2.GaussianBlur(self.image, (size, size), sigma)

    def median_filter(self, size=3):
        return cv2.medianBlur(self.image, size)

    def sobel_edges(self):
        gray = cv2.cvtColor(self.image, cv2.COLOR_RGB2GRAY)
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        edges = np.sqrt(sobelx**2 + sobely**2)
        return edges.astype(np.uint8)

    def sharpen(self):
        kernel = np.array([
            [-1, -1, -1],
            [-1,  9, -1],
            [-1, -1, -1]
        ])
        return cv2.filter2D(self.image, -1, kernel)


# -------------------------
# Demo
# -------------------------
def demo():
    enhancer = ImageEnhancer()

    bright = enhancer.brightness(40)
    dark = enhancer.brightness(-40)
    highc = enhancer.contrast(1.8)
    lowc = enhancer.contrast(0.6)
    gamma_low = enhancer.gamma(0.5)
    gamma_high = enhancer.gamma(2.0)
    neg = enhancer.negative()

    enhancer.show(
        [enhancer.image, bright, dark, highc, lowc, gamma_low, gamma_high, neg],
        ["Original", "Bright", "Dark", "High Contrast", "Low Contrast", "Gamma 0.5", "Gamma 2.0", "Negative"],
        figsize=(18, 5)
    )

    mean = enhancer.mean_filter(5)
    gauss = enhancer.gaussian_filter(5, 1)
    med = enhancer.median_filter(3)
    edges = enhancer.sobel_edges()
    sharp = enhancer.sharpen()

    enhancer.show(
        [enhancer.image, mean, gauss, med, edges, sharp],
        ["Original", "Mean Filter", "Gaussian", "Median", "Sobel Edges", "Sharpen"],
        figsize=(18, 5)
    )


demo()
