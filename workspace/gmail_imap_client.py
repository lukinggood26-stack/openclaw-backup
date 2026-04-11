#!/usr/bin/env python3
"""
Gmail IMAP Client using App Password
Connects to Gmail and provides email management functionality
"""

import imaplib
import email
import email.header
import getpass
import sys
from datetime import datetime

# Gmail IMAP settings
IMAP_SERVER = "imap.gmail.com"
IMAP_PORT = 993
EMAIL = "lukinggood26@gmail.com"
APP_PASSWORD = "ryok iitf vehm uvpo"

class GmailClient:
    def __init__(self):
        self.mail = None
        self.connected = False
    
    def connect(self):
        """Connect to Gmail IMAP server"""
        try:
            print(f"Connecting to {IMAP_SERVER}...")
            self.mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT)
            
            print(f"Authenticating as {EMAIL}...")
            self.mail.login(EMAIL, APP_PASSWORD)
            
            self.connected = True
            print("✓ Successfully connected to Gmail!")
            return True
            
        except Exception as e:
            print(f"✗ Connection failed: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from server"""
        if self.mail:
            self.mail.logout()
            self.connected = False
            print("Disconnected from Gmail")
    
    def list_folders(self):
        """List all mail folders/labels"""
        if not self.connected:
            print("Not connected!")
            return
        
        print("\n=== Mail Folders ===")
        status, folders = self.mail.list()
        
        if status == "OK":
            for folder in folders:
                # Parse folder name
                parts = folder.decode().split(' "/" ')
                if len(parts) >= 2:
                    folder_name = parts[-1].strip('"')
                    print(f"  • {folder_name}")
        else:
            print("Could not list folders")
    
    def get_unread_count(self, folder="inbox"):
        """Get count of unread messages in folder"""
        if not self.connected:
            return 0
        
        self.mail.select(folder)
        status, messages = self.mail.search(None, 'UNSEEN')
        
        if status == "OK":
            return len(messages[0].split())
        return 0
    
    def search_emails(self, folder="inbox", criteria="ALL", limit=10):
        """Search emails in a folder"""
        if not self.connected:
            print("Not connected!")
            return []
        
        self.mail.select(folder)
        
        status, messages = self.mail.search(None, criteria)
        
        if status != "OK":
            print("No messages found")
            return []
        
        message_ids = messages[0].split()
        
        # Get the most recent messages
        message_ids = message_ids[-limit:]
        
        emails = []
        for msg_id in reversed(message_ids):
            status, data = self.mail.fetch(msg_id, '(RFC822)')
            
            if status == "OK":
                raw_email = data[0][1]
                msg = email.message_from_bytes(raw_email)
                
                # Extract email details
                email_data = {
                    'id': msg_id.decode(),
                    'subject': self._decode_header(msg['Subject']),
                    'from': self._decode_header(msg['From']),
                    'date': self._decode_header(msg['Date']),
                    'body': self._get_body(msg)
                }
                emails.append(email_data)
        
        return emails
    
    def _decode_header(self, header_value):
        """Decode email header"""
        if not header_value:
            return ""
        
        decoded, charset = email.header.decode_header(header_value)[0]
        if isinstance(decoded, bytes):
            return decoded.decode(charset or 'utf-8')
        return decoded
    
    def _get_body(self, msg):
        """Extract email body"""
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                if content_type == "text/plain":
                    try:
                        return part.get_payload(decode=True).decode('utf-8')
                    except:
                        return part.get_payload()
        else:
            try:
                return msg.get_payload(decode=True).decode('utf-8')
            except:
                return msg.get_payload()
        return ""
    
    def mark_as_read(self, msg_id):
        """Mark a message as read"""
        if not self.connected:
            return False
        
        self.mail.store(msg_id, '+FLAGS', '\\Seen')
        return True
    
    def mark_as_unread(self, msg_id):
        """Mark a message as unread"""
        if not self.connected:
            return False
        
        self.mail.store(msg_id, '-FLAGS', '\\Seen')
        return True


def main():
    """Interactive Gmail client"""
    client = GmailClient()
    
    if not client.connect():
        sys.exit(1)
    
    try:
        # Show unread count
        unread = client.get_unread_count()
        print(f"\n📧 You have {unread} unread messages in inbox")
        
        # List folders
        client.list_folders()
        
        # Get recent emails
        print("\n=== Recent Emails (Last 5) ===")
        emails = client.search_emails(limit=5)
        
        for i, msg in enumerate(emails, 1):
            print(f"\n{i}. Subject: {msg['subject'][:60]}...")
            print(f"   From: {msg['from'][:50]}")
            print(f"   Date: {msg['date']}")
            print(f"   Preview: {msg['body'][:100].replace(chr(10), ' ')}...")
        
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    finally:
        client.disconnect()


if __name__ == "__main__":
    main()