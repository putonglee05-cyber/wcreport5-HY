ManagerProBot - Employee Management Telegram Bot
Overview
ManagerProBot is a Telegram bot for managing employee check-ins, breaks, and work hours. It tracks employee activities, calculates break durations, and automatically issues fines for excessive breaks.

Version: 4.0.0
Status: Active and Running
Last Updated: November 11, 2025

Features
User Features
Check-in/Check-out: Track work shifts with simple commands
Break Management: Track toilet breaks (WC), smoking breaks, and meal breaks
Real-time Status: View your current shift and break status
Multi-language Support: English and Chinese (中文)
Location Tracking: Optional location sharing
Activity Logs: View your work history and break patterns
Admin Features
Live Dashboard: Monitor all active employees in real-time
Fine Reports: View all fines issued for excessive breaks
User Management: Set language preferences for users
No-Break Reports: Identify employees working without breaks
Log Management: Clear logs for specific users or all logs
Project Structure
.
├── main.py              # Main bot application with command handlers
├── database.py          # PostgreSQL database operations
├── messages.py          # Multi-language message templates
├── pyproject.toml       # Python dependencies
├── .env.example         # Environment variables template
└── replit.md           # This documentation file

Break Time Limits & Fines
Toilet/Smoke Breaks (WC/Smoke)
Allowed: Up to 15 minutes
Fines:
16-35 minutes: $20
36-60 minutes: $30
Over 60 minutes: $50
Meal Breaks (Eat)
Allowed: Up to 25 minutes
Fines:
Over 25 minutes: $20
Commands
User Commands
/start - Initialize the bot and register your profile
/status - View your current shift status
/help - Display help information
<nickname> work or <nickname> checkin - Check in for work
<nickname> wc - Start a toilet break
<nickname> smoke - Start a smoking break
<nickname> eat - Start a meal break
<nickname> back - Return from any break
<nickname> off or <nickname> checkout - Check out from work
Admin Commands
/live - View real-time dashboard of all active employees
/finereport - View all fines issued
/setlang <ID> <en/zh> - Set user's language preference
/clearlogs all - Clear all logs (with confirmation)
/clearlogs <ID> - Clear logs for specific user
Configuration
Environment Variables
TELEGRAM_BOT_TOKEN - Your Telegram bot token from @BotFather
ADMIN_USER_IDS - Comma-separated list of admin user IDs
ALERT_GROUP_ID - Telegram group ID for fine notifications
Database variables are automatically provided by Replit
Admin Configuration
Current admins (set in environment):

User ID: 6553323804
User ID: 7584862183
User ID: 7744387274
To add more admins, update the ADMIN_USER_IDS environment variable in Replit Secrets.

Database Schema
Tables
users - User information and preferences
user_nicknames - User nickname mappings
action_logs - All check-ins, breaks, and actions
fines - Fine records for excessive breaks
User Registration
Users must include their ID in their Telegram name to use the bot:

Format: Name ID:XXX (e.g., "John ID:400")
The bot extracts the ID and creates a nickname: @400
Multiple IDs can be included for users managing multiple profiles
How It Works
Check-in: User checks in with work or checkin command
Break: User starts a break with wc, smoke, or eat
Return: User returns with back command
Fine Calculation: System automatically calculates if break exceeded limits
Notification: If fine is issued, it's logged and reported to admin group
Check-out: User checks out with off or checkout to end shift
Recent Changes
Version 4.0.0 (November 11, 2025)
Complete rewrite from Google Apps Script to Python
Migrated from Google Sheets to PostgreSQL database
Improved performance and reliability
Running on Replit infrastructure
Added proper database indexing for better performance
Enhanced error handling and logging
Technical Details
Technology Stack
Language: Python 3.11
Bot Framework: python-telegram-bot v22.5
Database: PostgreSQL (Neon via Replit)
Hosting: Replit
Timezone: Asia/Phnom_Penh (UTC+7)
Dependencies
python-telegram-bot[all] - Telegram bot API wrapper
psycopg2-binary - PostgreSQL adapter
python-dotenv - Environment variable management
Troubleshooting
Bot Not Responding
Check if workflow is running: Look for "telegram-bot" in workflows
Check logs for errors: View console output
Verify bot token is set correctly in Replit Secrets
Ensure database is accessible
User Not Authorized
Add user's Telegram ID to ADMIN_USER_IDS for admin access
Users must have ID in their Telegram name (e.g., "John ID:400")
Fines Not Being Reported
Verify ALERT_GROUP_ID is set correctly
Ensure bot has permission to post in the group
Add bot to the group if not already added
Maintenance
Backup
Database is automatically backed up by Replit's PostgreSQL service
Code is version controlled
Monitoring
Check bot status: /help command shows uptime
Review logs: Monitor workflow console output
Database health: Use Replit Database tool
Support
For issues or questions:

Check the logs for error messages
Review this documentation
Test with /help command to verify bot is running
Contact the development team if issues persist