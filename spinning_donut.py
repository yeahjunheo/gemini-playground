import math
import os
import time
import sys

def main():
    # 3D points for a donut (torus) shape
    points = []
    torus_major_radius = 10
    torus_minor_radius = 5

    # Generate points for the torus
    for phi_deg in range(0, 360, 15):
        phi = math.radians(phi_deg)
        for theta_deg in range(0, 360, 15):
            theta = math.radians(theta_deg)
            x = (torus_major_radius + torus_minor_radius * math.cos(theta)) * math.cos(phi)
            y = (torus_major_radius + torus_minor_radius * math.cos(theta)) * math.sin(phi)
            z = torus_minor_radius * math.sin(theta)
            points.append((x, y, z))

    # Screen dimensions
    screen_width = 80
    screen_height = 40

    angle_x = 0
    angle_y = 0

    # Luminance characters from dark to bright
    luminance_chars = ".,-~:;=!*#$@"
    
    print("Starting 3D spinning donut... Press Ctrl+C to exit.")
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
