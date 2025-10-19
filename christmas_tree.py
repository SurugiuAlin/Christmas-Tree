import time
import os
import random
try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

# ANSI color codes for cross-platform colored output
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def play_music(music_file):
    """Play music in the background using pygame"""
    if not PYGAME_AVAILABLE:
        print(Colors.YELLOW + "Note: pygame not installed. Music playback disabled." + Colors.RESET)
        print(Colors.YELLOW + "Install with: pip install pygame" + Colors.RESET)
        time.sleep(2)
        return
    
    if not os.path.exists(music_file):
        print(Colors.YELLOW + f"Note: Music file '{music_file}' not found." + Colors.RESET)
        print(Colors.YELLOW + "Place your MP3 file in the same folder and name it 'song.mp3'" + Colors.RESET)
        time.sleep(2)
        return
    
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.play(-1)  # -1 means loop indefinitely
    except Exception as e:
        print(Colors.YELLOW + f"Could not play music: {e}" + Colors.RESET)
        time.sleep(2)

def stop_music():
    """Stop the music playback"""
    if PYGAME_AVAILABLE:
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except:
            pass

def get_random_color():
    """Get a random color for the Christmas tree"""
    colors = [Colors.RED, Colors.GREEN, Colors.YELLOW, Colors.BLUE, Colors.MAGENTA, Colors.CYAN, Colors.WHITE]
    return random.choice(colors)

def type_text(text, delay=0.05, blink_tree=True):
    """Print text with a typing effect and blink tree"""
    char_count = 0
    for char in text:
        print(char, end='', flush=True)
        char_count += 1
        
        # Blink tree every 5 characters
        if blink_tree and char_count % 5 == 0:
            update_tree_colors_in_place()
        
        time.sleep(delay)
    print()  # Add newline at the end

def get_tree_lines():
    """Return the Christmas tree ASCII art"""
    return [
        "        *",
        "       ***",
        "      *****",
        "     *******",
        "    *********",
        "   ***********",
        "  *************",
        " ***************",
        "*****************",
        "       |||",
        "       |||",
        "       |||"
    ]

def display_christmas_tree():
    """Display the Christmas tree with blinking colors"""
    tree = get_tree_lines()
    
    # Display tree instantly with random colors
    for line in tree:
        colored_line = ""
        for char in line:
            if char == '*':
                colored_line += get_random_color() + char + Colors.RESET
            else:
                colored_line += Colors.WHITE + char + Colors.RESET
        print(colored_line)

def update_tree_colors_in_place():
    """Update tree colors without clearing screen"""
    tree = get_tree_lines()
    
    # Save current cursor position
    print("\033[s", end="", flush=True)
    
    # Move to tree position (line 3, after header)
    print("\033[3;1H", end="", flush=True)
    
    # Redraw tree with new colors
    for line in tree:
        colored_line = ""
        for char in line:
            if char == '*':
                colored_line += get_random_color() + char + Colors.RESET
            else:
                colored_line += Colors.WHITE + char + Colors.RESET
        print(colored_line)
    
    # Restore cursor position
    print("\033[u", end="", flush=True)

def clear_lyrics_area():
    """Clear only the lyrics area on the right side"""
    tree = get_tree_lines()
    
    # Move to top of tree (line 3)
    for i in range(len(tree)):
        # Move to specific line and column
        print(f"\033[{3 + i};25H", end="", flush=True)
        # Clear to end of line
        print("\033[K", end="", flush=True)

def display_tree_and_lyrics(lyrics_batch, is_first_display=False, skip_title_lines=0):
    """Display the Christmas tree first, then lyrics on the right side"""
    tree = get_tree_lines()
    
    if is_first_display:
        # First time: display the entire tree
        display_christmas_tree()
    else:
        # Clear only the lyrics area (but not the title lines)
        for i in range(skip_title_lines, len(tree)):
            # Move to specific line and column
            print(f"\033[{3 + i};25H", end="", flush=True)
            # Clear to end of line
            print("\033[K", end="", flush=True)
    
    # Display lyrics line by line with typing effect at absolute positions
    start_index = 0 if is_first_display else skip_title_lines
    
    for i in range(start_index, len(lyrics_batch)):
        lyric_line = lyrics_batch[i]
        # Move to specific line and column (line 3 is where tree starts)
        print(f"\033[{3 + i};25H", end="", flush=True)
        
        # Type the lyric line
        print(Colors.WHITE, end="")
        type_text(lyric_line, delay=0.08)
        print(Colors.RESET, end="", flush=True)


def main():
    """Main function to run the Christmas tree animation"""
    print(Colors.GREEN + "🎄 Welcome to the Christmas Tree Animation! 🎄" + Colors.RESET)
    print(Colors.YELLOW + "Press Ctrl+C to exit" + Colors.RESET)
    print()
    
    # Try to play music
    play_music("song.mp3")
    
    # Title to show with every batch
    title = "🎵 Toni de la Brașov - Crăciun fără iubirea mea 🎵"
    
    # Lyric batches
    all_lyrics = [
        [
            "Ca fulgii de zăpadă-n noapte sfântă de Crăciun",
            "Așa să-ți cadă lacrimi, să oftezi că nu știi cum",
            "Să mai trăiești când știi că ai pierdut un suflet bun",
            "Și nu poți să-l întorci nici dacă-i scrii lu' Moș Crăciun"
        ],
        [
            "Sunt oameni pentru care nu există sărbători",
            "Convinși c-așa le este scris în Cartea Cărțiilor",
            "Să sufere că n-au pe cineva în viața lor",
            "Cum oare să mai simți magia sărbătorilor"
        ],
        [
            "Sunt oameni care n-au trăit asemnea povești",
            "Să-mpodobești un brad cu omul pe care-l iubești",
            "Iar noi doi ne certăm pe zi cel puțin de trei ori",
            "Oprește-te te rog, oprește-te că mă omori"
        ],
        [
            "Și-așa sunt plini de teamă, teamă, teamă, ochii mei",
            "Să n-ajungem noi să suferim și noi fel ca ei",
            "Că singur m-aș topi cum se topesc fulgii de nea",
            "Imaginează-ți un Crăciun fără iubirea mea"
        ],
        [
            "Să te trezești să nu mai fii",
            "Și să devii un suflet pustiu",
            "Ca fulgii de zăpadă-n noapte sfântă de Crăciun",
            "Așa să-ți cadă lacrimi, să oftezi că nu știi cum"
        ],
        [
            "Să mai trăiești când știi că ai pierdut un suflet bun",
            "Și nu poți să-l întorci nici dacă-i scrii lu' Moș Crăciun",
            "S-ajungi să-mpodobești un brad plângând pe Jingle Bell",
            "Și-n loc de globulețe să pui doar regrete-n el"
        ],
        [
            "Să țipe-n tine sufletul de dor, să simți că mori",
            "S-apari cu fața plânsă-n fața la colindători",
            "Cu gându-netrecut să m-auzi puțin",
            "(Să m-auzi puțin)"
        ],
        [
            "Mă cauți prin poze și cauți mesaje lăsate în seen",
            "Și-n loc de colinde în căștile tale",
            "S-aud de Crăciun mesaje vocale",
            "Și-așa sunt plini de teamă, teama ochii tăi"
        ],
        [
            "Fiindc-ai ajus la fel că oamenii ăia triști și goi",
            "Sunt oameni pentru care nu există sărbători",
            "Convinși c-așa le este scris în Cartea Cărților",
            "Să sufere că n-au pe cineva în viața lor"
        ],
        [
            "Cum oare să mai simți magia sărbătorilor",
            "S-ajungi să-mpodobești un brad plângând pe Jingle Bell",
            "Și-n loc de globulețe să pui doar regrete-n el",
            "Să țipe-n tine sufletul de dor, să simți că mori"
        ],
        [
            "S-apari cu fața plânsă-n fața la colindători",
            "",
            "🎄 Crăciun Fericit! 🎄",
            "🎅 La Mulți Ani! 🎅"
        ]
    ]
    
    try:
        batch_index = 0
        
        # Initial display with header and tree
        clear_screen()
        print(Colors.RED + "🎅 MERRY CHRISTMAS! 🎅".center(80) + Colors.RESET)
        print()
        
        # Display tree first
        display_christmas_tree()
        
        # Display title immediately
        print(f"\033[3;25H", end="", flush=True)
        print(Colors.WHITE, end="")
        type_text(title, delay=0.06)
        print(Colors.RESET, end="", flush=True)
        
        # Wait 15 seconds before starting lyrics (with tree blinking)
        for _ in range(40):  # 50 blinks × 0.3 seconds = 15 seconds
            time.sleep(0.3)
            update_tree_colors_in_place()
        
        while True:
            # Add empty line + lyrics to current batch (title already shown)
            current_batch = [title, ""] + all_lyrics[batch_index]
            
            # Display only lyrics (skip title which is at index 0 and 1)
            skip_lines = 2  # Always skip title + blank line since title is already displayed
            display_tree_and_lyrics(current_batch, is_first_display=False, skip_title_lines=skip_lines)
            
            # Actively blink the tree while waiting
            # 7 seconds after first batch, 3 blinks (0.45s) for others
            if batch_index == 0:
                blink_count = 23  # 23 × 0.3 seconds ≈ 7 seconds
            else:
                blink_count = 3  # Number of blinks during wait period
            
            for _ in range(blink_count):
                time.sleep(0.15 if blink_count == 3 else 0.3)  # Fast or slow blinking
                update_tree_colors_in_place()
            
            # Move to next batch (cycle through all batches)
            batch_index = (batch_index + 1) % len(all_lyrics)
            
    except KeyboardInterrupt:
        stop_music()
        clear_screen()
        print(Colors.GREEN + "🎄 Thank you for watching! Merry Christmas! 🎄" + Colors.RESET)
        print(Colors.YELLOW + "Hope you enjoyed the Christmas tree and the lyrics!" + Colors.RESET)

if __name__ == "__main__":
    main()
