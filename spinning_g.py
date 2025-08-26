
import math
import os
import time
import sys

def main():
    # 3D points for a thicker, blocky 'G' shape
    points = []
    
    # Thicker outer curve
    for i in range(10, 270, 12): # Denser angle steps
        angle = math.radians(i)
        # Loop to create a thick arc wall
        for r_offset in range(0, 4):
            r = 9 + r_offset
            for z in range(-2, 3): # Increased Z-depth
                points.append((math.cos(angle) * r, math.sin(angle) * r, z))

    # Thicker straight line part of 'G'
    # Vertical part, connected to the curve
    for y in range(-6, 1):
        for x in range(-2, 3): # Make it a thick wall instead of a line
            for z in range(-2, 3):
                points.append((x, y, z))
    
    # Horizontal part, creating the G's inner line
    for x in range(0, 8):
        for y in range(-8, -4): # Make it a thick wall
            for z in range(-2, 3):
                points.append((x, y, z))

    # Screen dimensions
    screen_width = 80
    screen_height = 40

    angle_x = 0
    angle_y = 0

    # Luminance characters from dark to bright
    luminance_chars = ".,-~:;=!*#$@"
    
    print("Starting 3D spinning G... Press Ctrl+C to exit.")
    time.sleep(2)

    try:
        while True:
            # Clear buffers
            screen_buffer = [[' ' for _ in range(screen_width)] for _ in range(screen_height)]
            z_buffer = [[-1000 for _ in range(screen_width)] for _ in range(screen_height)]

            # Increment angles for rotation
            angle_x += 0.03
            angle_y += 0.02

            # Pre-calculate sines and cosines for rotation
            cos_x, sin_x = math.cos(angle_x), math.sin(angle_x)
            cos_y, sin_y = math.cos(angle_y), math.sin(angle_y)

            for x, y, z in points:
                # Rotate around Y axis
                rotated_x = x * cos_y - z * sin_y
                rotated_z = x * sin_y + z * cos_y
                
                # Rotate around X axis
                rotated_y = y * cos_x - rotated_z * sin_x
                final_z = y * sin_x + rotated_z * cos_x

                # Project onto 2D screen (orthographic projection)
                # Scale and translate to center
                proj_x = int(rotated_x * 2.2 + screen_width / 2)
                proj_y = int(rotated_y + screen_height / 2)

                # Z-buffering check
                if 0 <= proj_x < screen_width and 0 <= proj_y < screen_height:
                    if final_z > z_buffer[proj_y][proj_x]:
                        z_buffer[proj_y][proj_x] = final_z
                        
                        # Choose character based on depth to simulate lighting
                        luminance_index = int((final_z + 15) / 30 * (len(luminance_chars) - 1))
                        luminance_index = max(0, min(len(luminance_chars) - 1, luminance_index))
                        screen_buffer[proj_y][proj_x] = luminance_chars[luminance_index]

            # Clear terminal and print the buffer
            os.system('cls' if os.name == 'nt' else 'clear')
            output = ""
            for row in screen_buffer:
                output += "".join(row) + "\n"
            sys.stdout.write(output)
            sys.stdout.flush()

            # Frame rate control
            time.sleep(0.016)

    except KeyboardInterrupt:
        print("\nExiting.")

if __name__ == "__main__":
    main()
