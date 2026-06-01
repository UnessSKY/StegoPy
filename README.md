# Steganography - Hide Secret Messages in Images

A Python program to hide secret messages inside images using LSB (Least Significant Bit) steganography with password protection.

## Features

- **Hide Messages**: Embed secret text into image files (JPG, PNG, etc.)
- **Extract Messages**: Retrieve hidden messages from images with the correct password
- **Password Protection**: Uses password-based shuffling to determine pixel order for hiding data
- **Automatic Markers**: Uses end markers to know where the hidden message stops

## Requirements

- Python 3.x
- Pillow (PIL)

## Installation

```bash
pip install Pillow
```

## Usage

Run the program:
```bash
python hide_data.py
```

### Menu Options

**1. Hide a message in an image**
- Provide the image file path
- Set output filename
- Enter your secret message
- Create a password

**2. Find a hidden message**
- Provide the image file that contains a hidden message
- Enter the correct password
- The message will be displayed if password is correct

**3. Quit**
- Exit the program

## How It Works

1. **Text to Bits**: Converts the secret message to binary format
2. **Pixel Shuffling**: Uses the password with a random seed to shuffle pixel order (same password = same order)
3. **LSB Hiding**: Embeds each bit into the least significant bit of RGB color channels
4. **End Marker**: Adds "##END##" to mark the end of the message
5. **Message Extraction**: Reads bits in the same pixel order and converts back to text

## Example

```
Hide a message:
- Image: photo.jpg
- Output: secret.jpg
- Message: "Hello, World!"
- Password: "mypass123"

Extract the message:
- Image: secret.jpg
- Password: "mypass123"
- Result: "Hello, World!"
```

## Limitations

- Message size is limited by image size (3 bits per pixel)
- Image quality is not visibly affected (uses LSB method)
- Password must be exact to retrieve the correct message
