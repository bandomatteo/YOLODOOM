import cv2 as cv
import os
import numpy as np

def resize_image(input_data, width, height):
    """ Resize an image to the specified width and height."""
    
    # If input is a path (string), load the image
    if isinstance(input_data, str):
        if os.path.exists(input_data):
            image = cv.imread(input_data)
            if image is None:
                raise ValueError(f"Unable to load image from path: {input_data}")
        else:
            raise FileNotFoundError(f"File not found: {input_data}")
        
    # if input is already an image (numpy array), use it directly
    elif hasattr(input_data, 'shape'):  # Check if it's a numpy array
        image = input_data
    else:
        raise TypeError("Input must be a file path or an image array.")
    
    return cv.resize(image, (width, height))

def print_image_size(image_path):
    image = cv.imread(image_path, cv.IMREAD_COLOR)
    
    if image is not None:
        height, width, channels = image.shape
        print(f"Source image size: {width}x{height}, channels: {channels}")
    else:
        raise FileNotFoundError(f"Image at path {image_path} not found.")
    
def load_image(image_path: str, grayscale: bool = False):
    image = cv.imread(image_path, cv.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Cannot load image: {image_path}")
    
    if grayscale:
        image = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    
    print(f" Loaded: {image_path} - Size: {image.shape[1]}x{image.shape[0]} with {image.shape[2] if len(image.shape) > 2 else 1} channels")
    
    return image