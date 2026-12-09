"""Office Joke-Off Entry: The Chair Rotation"""
import os

JOKE = "My coworker has reached peak corporate efficiency; he now responds to every direct question by slowly rotating his chair until he faces the wall."

def write_joke():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = "/output"
    
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        filepath = os.path.join(output_dir, "entry.txt")
    except (OSError, PermissionError):
        filepath = os.path.join(script_dir, "entry.txt")
        
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    write_joke()
