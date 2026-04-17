import os
import glob
from PIL import Image

def create_letter_gifs():
    # Get all png files in the current directory
    images = glob.glob("*.png")

    if not images:
        print("Nenhuma imagem PNG encontrada.")
        return

    # Group images by their first letter (e.g., e1.png, e2.png -> 'e')
    letters_map = {}
    for img_path in images:
        # Assume filename is like 'e1.png', taking the first character as the letter
        letter = os.path.basename(img_path)[0].lower()
        if letter not in letters_map:
            letters_map[letter] = []
        letters_map[letter].append(img_path)

    for letter, files in letters_map.items():
        # Sort files to ensure the order is e1, e2, e3...
        files.sort()

        frames = []
        for file in files:
            img = Image.open(file)
            frames.append(img)

        if frames:
            # Save as GIF
            # duration: time between frames in milliseconds
            # loop: 0 means loop forever
            # disposal: 2 means 'restore to background' or clear the previous frame
            output_filename = f"{letter}.gif"
            frames[0].save(
                output_filename,
                save_all=True,
                append_images=frames[1:],
                duration=475,
                loop=0,
                disposal=2
            )
            print(f"GIF criado para a letra '{letter}': {output_filename}")

if __name__ == "__main__":
    create_letter_gifs()
