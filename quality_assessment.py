import cv2
import numpy as np

def check_blur(image_bgr, threshold=100.0):
    """
    Improved Blur Detection using the center ROI.
    This ignores the strong finger boundary and focuses
    on the fingerprint ridge area.
    """

    # Convert to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    h, w = gray.shape

    # Crop only the center 60% of the image
    x1 = int(w * 0.20)
    x2 = int(w * 0.80)
    y1 = int(h * 0.20)
    y2 = int(h * 0.80)

    roi = gray[y1:y2, x1:x2]

    # Calculate Laplacian only on the center ROI
    laplacian = cv2.Laplacian(roi, cv2.CV_64F)

    blur_score = laplacian.var()

    is_blurry = blur_score < threshold

    return {
        "blur_score": round(float(blur_score), 2),
        "is_blurry": bool(is_blurry)
    }
    """
    Detects whether the image is blurry using Laplacian Variance.
    """

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Step 2: Apply Laplacian operator
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)

    # Step 3: Calculate variance
    blur_score = laplacian.var()

    # Step 4: Decide if image is blurry
    is_blurry = blur_score < threshold

    return {
        "blur_score": round(float(blur_score), 2),
        "is_blurry": bool(is_blurry)
    }

def check_brightness(image_bgr, min_thresh=40.0, max_thresh=210.0):
    """
    Computes the average brightness of the image.
    """

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Step 2: Calculate mean intensity
    brightness = np.mean(gray)

    # Step 3: Decide
    too_dark = brightness < min_thresh
    too_bright = brightness > max_thresh

    return {
        "brightness": round(float(brightness), 2),
        "too_dark": bool(too_dark),
        "too_bright": bool(too_bright)
    }
    
def check_glare(image_bgr, max_glare_ratio=0.05):
    """
    Detects glare by calculating the ratio of very bright pixels.
    """

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Step 2: Count pixels brighter than 240
    glare_pixels = np.sum(gray > 240)

    # Step 3: Count total pixels
    total_pixels = gray.size

    # Step 4: Calculate glare ratio
    glare_fraction = glare_pixels / total_pixels

    # Step 5: Decision
    has_glare = glare_fraction > max_glare_ratio

    return {
        "glare_fraction": round(float(glare_fraction), 4),
        "has_glare": bool(has_glare)
    }
    

    
def check_roi_completeness(image_bgr, min_roi_ratio=0.15):
    """
    Estimates how much of the image is occupied by the finger.
    """

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Step 2: Reduce image noise
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Step 3: Automatic thresholding
    _, thresh = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # Step 4: Count foreground pixels
    foreground_pixels = np.sum(thresh > 0)

    # Step 5: Count total pixels
    total_pixels = gray.size

    # Step 6: Calculate ROI ratio
    roi_fraction = foreground_pixels / total_pixels

    # Step 7: Decision
    roi_complete = roi_fraction >= min_roi_ratio

    return {
        "roi_fraction": round(float(roi_fraction), 4),
        "roi_complete": bool(roi_complete)
    }

def check_ridge_clarity(image_bgr, threshold=15.0):
    """
    Measures fingerprint ridge clarity using a Gabor filter.
    """

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Step 2: Create Gabor kernel
    kernel = cv2.getGaborKernel(
        (21, 21),      # kernel size
        sigma=5.0,
        theta=np.pi/4,
        lambd=10.0,
        gamma=0.5,
        psi=0
    )

    # Step 3: Apply filter
    filtered = cv2.filter2D(gray, cv2.CV_64F, kernel)

    # Step 4: Calculate ridge score
    ridge_score = np.var(filtered) / 100.0

    # Step 5: Decision
    ridges_clear = ridge_score >= threshold

    return {
        "ridge_score": round(float(ridge_score), 2),
        "ridges_clear": bool(ridges_clear)
    }

def quality_gate(
    image_path_or_array,
    blur_threshold=100.0,
    brightness_min=40.0,
    brightness_max=210.0,
    glare_threshold=0.05,
    roi_threshold=0.15,
    ridge_threshold=15.0
):
    """
    Master Quality Control Pipeline
    """

    # Read image
    if isinstance(image_path_or_array, str):
        img = cv2.imread(image_path_or_array)
    else:
        img = image_path_or_array

    if img is None:
        raise ValueError("Invalid image or image path.")

    # --------------------------------------------------
    # Run all 5 quality metrics
    # --------------------------------------------------

    blur = check_blur(
        img,
        threshold=blur_threshold
    )

    brightness = check_brightness(
        img,
        min_thresh=brightness_min,
        max_thresh=brightness_max
    )

    glare = check_glare(
        img,
        max_glare_ratio=glare_threshold
    )

    roi = check_roi_completeness(
        img,
        min_roi_ratio=roi_threshold
    )

    ridge = check_ridge_clarity(
        img,
        threshold=ridge_threshold
    )

    # --------------------------------------------------
    # Normalize Scores (0 - 1)
    # --------------------------------------------------

    n_blur = min(1.0, blur["blur_score"] / 100.0)

    n_bright = max(
        0.0,
        1.0 - abs(brightness["brightness"] - 128.0) / 128.0
    )

    n_glare = max(
        0.0,
        1.0 - glare["glare_fraction"] / 0.05
    )

    n_roi = min(
        1.0,
        roi["roi_fraction"] / 0.30
    )

    n_ridge = min(
        1.0,
        ridge["ridge_score"] / 15.0
    )

    # --------------------------------------------------
    # Composite Score
    # --------------------------------------------------

    composite_score = (
        0.25 * n_blur +
        0.15 * n_bright +
        0.15 * n_glare +
        0.20 * n_roi +
        0.25 * n_ridge
    ) * 100

    composite_score = round(composite_score, 1)

    # --------------------------------------------------
    # Hard Failure Check
    # --------------------------------------------------

    has_hard_failure = (

        blur["is_blurry"]

        or brightness["too_dark"]

        or brightness["too_bright"]

        or glare["has_glare"]

        or (not roi["roi_complete"])

        or (not ridge["ridges_clear"])

    )

    passed = (composite_score >= 60.0) and (not has_hard_failure)

    # --------------------------------------------------
    # Guidance Message
    # --------------------------------------------------

    if brightness["too_dark"]:
        guidance = "Lighting is too dark. Turn on flash or move to a brighter area."
    elif brightness["too_bright"]:
        guidance = "Image is too bright. Move away from direct light."
    elif glare["has_glare"]:
        guidance = "Glare detected. Tilt your finger slightly."
    elif blur["is_blurry"]:
        guidance = "Image is too blurry. Hold your camera steady and re-focus."
    elif not roi["roi_complete"]:
        guidance = "Move your finger closer to the camera."
    elif not ridge["ridges_clear"]:
        guidance = "Fingerprint ridges are unclear. Clean the camera lens and try again."
    else:
        guidance = "Good capture - Ready for processing."

    # --------------------------------------------------
    # Final Result
    # --------------------------------------------------

    return {

        "passed": passed,

        "composite_score": composite_score,

        "blur": blur,

        "brightness": brightness,

        "glare": glare,

        "roi": roi,

        "ridge": ridge,

        "guidance": guidance

    }
