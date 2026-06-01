from PIL import Image
import hashlib
import random

def text_to_bits(text):
    """Convert text to bits (1s and 0s)"""
    bits = ""
    for char in text:
        # Get ASCII number and convert to 8-bit binary
        binary = format(ord(char), '08b')
        bits += binary
    return bits

def bits_to_text(bits):
    """Convert bits back to text"""
    text = ""
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) == 8:
            char_code = int(byte, 2)
            text += chr(char_code)
    return text

def get_pixel_order(width, height, password):
    """Create a random order to go through pixels using password"""
    # Make a list of all pixel coordinates
    pixels = []
    for y in range(height):
        for x in range(width):
            pixels.append((x, y))
    
    # Use password to shuffle (same password = same shuffle)
    random.seed(password)
    random.shuffle(pixels)
    return pixels

def hide_message(image_path, secret_message, output_path, password):
    """Hide a secret message in an image"""
    # Open the image
    img = Image.open(image_path)
    img = img.convert('RGB')  # Make sure it's RGB
    width, height = img.size
    
    # Get all pixels
    pixels = img.load()
    
    # Add a marker to know where message ends
    message_with_marker = secret_message + "##END##"
    
    # Convert message to bits
    message_bits = text_to_bits(message_with_marker)
    
    # Get pixel order (same password = same order)
    pixel_order = get_pixel_order(width, height, password)
    
    # Check if message is too long
    max_bits = len(pixel_order) * 3
    if len(message_bits) > max_bits:
        print(f"Message too long! Need {len(message_bits)} bits, only {max_bits} available.")
        return
    
    # Hide each bit in the image
    bit_position = 0
    
    for x, y in pixel_order:
        if bit_position >= len(message_bits):
            break
            
        # Get current pixel colors
        r, g, b = pixels[x, y]
        
        # Hide next bit in red (if we have bits left)
        if bit_position < len(message_bits):
            bit = int(message_bits[bit_position])
            r = (r & 0b11111110) | bit  # Clear last bit, then set it
            bit_position += 1
        
        # Hide next bit in green
        if bit_position < len(message_bits):
            bit = int(message_bits[bit_position])
            g = (g & 0b11111110) | bit
            bit_position += 1
        
        # Hide next bit in blue
        if bit_position < len(message_bits):
            bit = int(message_bits[bit_position])
            b = (b & 0b11111110) | bit
            bit_position += 1
        
        # Save modified pixel
        pixels[x, y] = (r, g, b)
    
    # Save the new image
    img.save(output_path)
    print(f"✓ Message hidden in {output_path}")

def find_message(image_path, password):
    """Find a hidden message in an image"""
    # Open the image
    img = Image.open(image_path)
    img = img.convert('RGB')
    width, height = img.size
    
    # Get pixels
    pixels = img.load()
    
    # Get same pixel order used for hiding
    pixel_order = get_pixel_order(width, height, password)
    
    # Collect all the hidden bits
    hidden_bits = ""
    
    for x, y in pixel_order:
        r, g, b = pixels[x, y]
        
        # Get the last bit from each color
        hidden_bits += str(r & 1)
        hidden_bits += str(g & 1)
        hidden_bits += str(b & 1)
    
    # Convert bits to text
    full_text = bits_to_text(hidden_bits)
    
    # Look for our end marker
    if "##END##" in full_text:
        message = full_text.split("##END##")[0]
        return message
    else:
        return None

# Simple menu for the program
def main():
    print("=" * 40)
    print(" SECRET MESSAGE HIDER ")
    print("=" * 40)
    print("1. Hide a message in an image")
    print("2. Find a hidden message")
    print("3. Quit")
    print("=" * 40)
    
    choice = input("What do you want to do? (1/2/3): ")
    
    if choice == "1":
        # HIDE MESSAGE
        print("\n--- HIDE MESSAGE ---")
        image_file = input("Image to use (e.g., cat.jpg): ")
        output_file = input("Output image name (e.g., secret.png): ")
        message = input("Secret message: ")
        password = input("Password: ")
        
        try:
            hide_message(image_file, message, output_file, password)
        except FileNotFoundError:
            print(" Couldn't find that image file!")
        except Exception as e:
            print(f" Something went wrong: {e}")
    
    elif choice == "2":
        # FIND MESSAGE
        print("\n--- FIND MESSAGE ---")
        image_file = input("Image with hidden message: ")
        password = input("Password: ")
        
        try:
            message = find_message(image_file, password)
            if message:
                print(f"\n Found message: {message}")
            else:
                print("\n No message found or wrong password!")
        except FileNotFoundError:
            print(" Couldn't find that image file!")
        except Exception as e:
            print(f" Something went wrong: {e}")
    
    elif choice == "3":
        print("Goodbye! 👋")
        return
    
    else:
        print("Please choose 1, 2, or 3")

# Run the program
if __name__ == "__main__":
    main()