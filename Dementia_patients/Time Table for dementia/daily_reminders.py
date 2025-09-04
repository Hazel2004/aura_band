import schedule
import time
import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Function to convert text to speech."""
    engine.say(text)  # This is where the text to be spoken is passed
    engine.runAndWait()

def remind(task):
    """Function to remind the user of a task."""
    print(f"Reminder: {task}")  # Print the reminder to the console
    speak(task)  # Speak the reminder text

# Morning Routine
schedule.every().day.at("06:30").do(remind, "Goog Morning~ It's time to Wake up and do a gentle stretching and freshen up!")
schedule.every().day.at("07:00").do(remind, "We should go for a Light morning walk or chair exercises")
schedule.every().day.at("07:30").do(remind, "Time for Breakfast & medication!")
schedule.every().day.at("08:00").do(remind, "Time for some Personal hygiene like bathing or grooming")
schedule.every().day.at("08:30").do(remind, "Let's go and listen to a soothing music or watch the sunrise")

# Mid-Morning Activities
schedule.every().day.at("09:00").do(remind, "Simple household tasks (folding towels, sorting)")
schedule.every().day.at("10:00").do(remind, "Time for some Memory-friendly activities (photo albums, music)")
schedule.every().day.at("11:30").do(remind, "Gentle exercises (stretching, hand movements)")

# Lunch & Rest
schedule.every().day.at("12:30").do(remind, "It's time for Lunch")
schedule.every().day.at("13:00").do(remind, "Quiet time (soft music, gentle storytelling)")
schedule.every().day.at("13:30").do(remind, "Time for a 30-40 mins afternoon nap!")

# Evening Activities
schedule.every().day.at("15:00").do(remind, "Time for a refreshing Tea & light snacks")
schedule.every().day.at("15:30").do(remind, "Let's do some simple puzzles or some sensory activities")
schedule.every().day.at("16:30").do(remind, "Supervised walk or outdoor time")
schedule.every().day.at("17:30").do(remind, "Social interaction (family talk, storytelling)")

# Night Routine
schedule.every().day.at("18:30").do(remind, "Dinner (soft, nutritious meal)")
schedule.every().day.at("19:30").do(remind, "Watching calming videos or listening to old songs")
schedule.every().day.at("20:30").do(remind, "Relaxation (gentle hand massage, soft lighting)")
schedule.every().day.at("21:00").do(remind, "Bedtime routine (brushing teeth, using restroom)")
schedule.every().day.at("22:14").do(remind, "Time to Sleep")

# Run the scheduler
while True:
    schedule.run_pending()
    time.sleep(1)