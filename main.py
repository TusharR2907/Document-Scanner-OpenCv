import cv2
import numpy as np

# Read image
image = cv2.imread("Product_Requirements_Document.jpg")

if image is not None:

    # Resize only if image is too large
    height, width = image.shape[:2]
    if width > 800 or height > 1000:
        image = cv2.resize(image, (640, 800))

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Reduce noise
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Edge detection
    edges = cv2.Canny(blur, 30, 150)

    # Dilate edges
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    edges = cv2.dilate(edges, kernel, iterations=2)

    # Find contours
    contours, hierarchy = cv2.findContours(
        edges,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    contour_img = image.copy()

    # Sort contours by area
    contours = sorted(contours, key=cv2.contourArea, reverse=True)

    # Find document contour
    peri = cv2.arcLength(contours[0], True)
    approx = cv2.approxPolyDP(
        contours[0],
        0.04 * peri,
        True
    )

    # Draw contour
    cv2.drawContours(contour_img, [approx], -1, (0, 255, 0), 3)

    if len(approx) == 4:
        print("Document Found!")

        # Reorder corner points
        pts = approx.reshape(4, 2).astype("float32")

        rect = np.zeros((4, 2), dtype="float32")

        s = pts.sum(axis=1)
        diff = np.diff(pts, axis=1)

        rect[0] = pts[np.argmin(s)]     # Top-Left
        rect[2] = pts[np.argmax(s)]     # Bottom-Right
        rect[1] = pts[np.argmin(diff)]  # Top-Right
        rect[3] = pts[np.argmax(diff)]  # Bottom-Left

        # Destination points
        dst = np.array([
            [0, 0],
            [499, 0],
            [499, 699],
            [0, 699]
        ], dtype="float32")

        # Perspective transform
        M = cv2.getPerspectiveTransform(rect, dst)

        warped = cv2.warpPerspective(
            image,
            M,
            (500, 700)
        )

        # Convert scanned image to black and white
        warped_gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)

        _, scanned = cv2.threshold(
            warped_gray,
            150,
            255,
            cv2.THRESH_BINARY
        )

        # Display results
        cv2.imshow("Scanned", warped)
        cv2.imshow("Final Scan", scanned)

    # Display intermediate stages
    cv2.imshow("Original Image", image)
    cv2.imshow("Gray Image", gray)
    cv2.imshow("Blurred Image", blur)
    cv2.imshow("Edge Detection", edges)
    cv2.imshow("Contours", contour_img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("Image not found.")