import numpy as np
import matplotlib.pyplot as plt
import cv2

def hist_match(source, template):
    """
    Adjust the pixel values of a grayscale image such that its histogram
    matches that of a target image

    Arguments:
    -----------
        source: np.ndarray
            Image to transform; the histogram is computed over the flattened
            array
        template: np.ndarray
            Template image; can have different dimensions to source
    Returns:
    -----------
        matched: np.ndarray
            The transformed output image
    """

    oldshape = source.shape
    source = source.ravel()
    template = template.ravel()

    # get the set of unique pixel values and their corresponding indices and
    # counts
    s_values, bin_idx, s_counts = np.unique(source, return_inverse=True,
                                            return_counts=True)
    t_values, t_counts = np.unique(template, return_counts=True)

    # take the cumsum of the counts and normalize by the number of pixels to
    # get the empirical cumulative distribution functions for the source and
    # template images (maps pixel value --> quantile)
    s_quantiles = np.cumsum(s_counts).astype(np.float64)
    s_quantiles /= s_quantiles[-1]
    t_quantiles = np.cumsum(t_counts).astype(np.float64)
    t_quantiles /= t_quantiles[-1]

    # interpolate linearly to find the pixel values in the template image
    # that correspond most closely to the quantiles in the source image
    interp_t_values = np.interp(s_quantiles, t_quantiles, t_values)
    result = interp_t_values[bin_idx].reshape(oldshape)
    result = result.astype(np.uint8)
    return result
     

source = cv2.imread("your_image.jpg", 0)
template = cv2.imread("reference.jpg",0)

matched_image = hist_match(source, template)
plt.figure(figsize=(15, 10))

# Plot the input image
plt.subplot(2, 3, 1)
plt.imshow(cv2.cvtColor(source, cv2.COLOR_BGR2RGB))
plt.title('Input Image')

# Plot the reference image
plt.subplot(2, 3, 2)
plt.imshow(cv2.cvtColor(template, cv2.COLOR_BGR2RGB))
plt.title('Reference Image')

# Plot the matched image
plt.subplot(2, 3, 3)
plt.imshow(cv2.cvtColor(matched_image, cv2.COLOR_BGR2RGB))
plt.title('Matched Image')

# Display histograms of the images
plt.subplot(2, 3, 4)
plt.hist(source.flatten(), bins=256, range=(0, 256), color='blue', alpha=0.7)
plt.title('Histogram of Input Image')

plt.subplot(2, 3, 5)
plt.hist(template.flatten(), bins=256, range=(0, 256), color='green', alpha=0.7)
plt.title('Histogram of Reference Image')

plt.subplot(2, 3, 6)
plt.hist(matched_image.flatten(), bins=256, range=(0, 256), color='red', alpha=0.7)
plt.title('Histogram of Matched Image')
plt.tight_layout()
plt.show()