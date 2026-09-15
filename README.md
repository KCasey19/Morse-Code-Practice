# Morse Code Practice

A comprehensive terminal-based application for learning and practicing morse code.

## Features

- **Interactive Learning**: Practice encoding (text → morse) and decoding (morse → text)
- **Multiple Difficulty Levels**: Easy, Medium, and Hard word lists
- **Reference Chart**: Quick access to the complete morse code alphabet
- **Statistics Tracking**: Monitor your progress with score, accuracy, and streak tracking
- **Custom Conversion**: Convert any text to morse code or vice versa
- **Real-time Feedback**: Instant feedback on your answers

## Morse Code Basics

- **Dot (.)**: Short signal
- **Dash (-)**: Long signal
- **Space**: Separates letters
- **Slash (/)**: Separates words

## Installation

No installation required! Just Python 3.6 or higher.

## Usage

Run the program:

```bash
python3 morse_practice.py
```

Or make it executable:

```bash
chmod +x morse_practice.py
./morse_practice.py
```

## Menu Options

1. **View Morse Code Reference** - Display the complete morse code chart
2. **Practice Encoding** - Convert text to morse code (single character or word practice)
3. **Practice Decoding** - Convert morse code to text
4. **Custom Conversion** - Practice with your own text
5. **View Statistics** - See your performance metrics
6. **Reset Statistics** - Start fresh with new stats
7. **Exit** - Close the application

## Practice Modes

### Encoding Practice
When you select "Practice Encoding", you can choose between two modes:

1. **Single Character** - You'll be given a random letter or number and need to convert it to morse code. The drill continues until you press Enter without typing anything.
2. **Word** - You'll be given a word and need to convert it to morse code (choose Easy, Medium, or Hard level).

**Single Character Example:**
```
Q3. M
Your answer: --
```

**Word Example:**
```
Convert this word to morse code: HELLO
Your answer: .... . .-.. .-.. ---
```

### Decoding Practice
You'll be given morse code and need to decode it to text.

**Example:**
```
Decode this morse code: ... --- ...
Your answer: SOS
```

## Tips for Learning

1. Start with the reference chart to familiarize yourself with the codes
2. Begin with easy difficulty and work your way up
3. Focus on building streaks to reinforce learning
4. Use custom conversion to practice specific words or phrases
5. Common letters like E (.), T (-), A (.-), N (-.) appear frequently

## Statistics

The program tracks:
- **Score**: Correct answers / Total attempts
- **Accuracy**: Percentage of correct answers
- **Current Streak**: Consecutive correct answers
- **Best Streak**: Your longest streak

## Requirements

- Python 3.6+
- Terminal/Command line interface

## License

Free to use and modify for educational purposes.

## Contributing

Feel free to fork and improve! Suggestions for additional features:
- Timed challenges
- Audio morse code practice
- Progressive difficulty
- Achievement badges
