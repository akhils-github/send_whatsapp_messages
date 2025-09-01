import pandas as pd
import pywhatkit as kit
import time
from datetime import datetime, timedelta

def send_whatsapp_messages(csv_file, message_column='number', message_text='Hello!'):
    """
    Send WhatsApp messages to numbers from a CSV file
    
    Args:
        csv_file (str): Path to the CSV file
        message_column (str): Column name containing phone numbers
        message_text (str): Message to send
    """
    
    try:
        # Read CSV file
        df = pd.read_csv(csv_file)
        
        # Check if the specified column exists
        if message_column not in df.columns:
            print(f"Error: Column '{message_column}' not found in CSV file")
            print(f"Available columns: {list(df.columns)}")
            return
        
        # Get phone numbers
        numbers = df[message_column].dropna().tolist()
        
        print(f"Found {len(numbers)} phone numbers to message")
        
        # Current time for scheduling
        now = datetime.now()
        
        for i, number in enumerate(numbers):
            try:
                # Format phone number (remove spaces, dashes, etc.)
                clean_number = ''.join(filter(str.isdigit, str(number)))
                
                # Add country code if missing (example: +91 for India)
                if not clean_number.startswith('+'):
                    clean_number = '+91' + clean_number  # Change country code as needed
                
                # Schedule message 2 minutes apart
                send_time = now + timedelta(minutes=(i*2)+1)
                hour = send_time.hour
                minute = send_time.minute
                
                print(f"Sending message to {clean_number} at {hour}:{minute:02d}")
                
                # Send message
                kit.sendwhatmsg(clean_number, message_text, hour, minute)
                
                # Wait a bit between messages to avoid rate limiting
                time.sleep(30)
                
            except Exception as e:
                print(f"Failed to send message to {number}: {str(e)}")
                continue
        
        print("Message sending completed!")
        
    except Exception as e:
        print(f"Error reading CSV file: {str(e)}")

# Example usage
if __name__ == "__main__":
    # Configuration
    csv_filename = "contacts.csv"  # Change to your CSV file name
    message = "Hello! This is an automated message from Python."
    
    send_whatsapp_messages(csv_filename, 'phone_number', message)