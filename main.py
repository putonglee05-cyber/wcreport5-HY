import os
import logging
import re
from datetime import datetime, timedelta, timezone
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from telegram.constants import ParseMode

import database
from messages import get_message, sanitize_text, format_minutes_to_hours_minutes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_VERSION = "4.0.0"
BOT_START_TIME = datetime.now(timezone.utc)

ADMIN_USER_IDS = os.getenv('ADMIN_USER_IDS', '6553323804,7584862183,7744387274').split(',')
ALERT_GROUP_ID = os.getenv('ALERT_GROUP_ID', '-1002733641233')

TIMEZONE = timezone(timedelta(hours=7))


def extract_nicknames_from_name(name):
    """Extract nicknames from user's name (e.g., 'John ID:400')"""
    nicknames = []
    matches = re.findall(r'ID[:\s]*(\d+)', name, re.IGNORECASE)
    for match in matches:
        nicknames.append(f"@{match}")
    return nicknames if nicknames else ["@Unknown"]


def is_admin_user(user_id):
    """Check if user is an admin"""
    return str(user_id) in ADMIN_USER_IDS


def get_break_status(nickname, user_id, logs):
    """Get current break status for a nickname"""
    last_checkin = None
    last_action = None
    
    for log in reversed(logs):
        if log['user_id'] == user_id and log['nickname'] == nickname:
            if log['action'] == 'CHECKIN':
                last_checkin = log
                break
            if not last_action:
                last_action = log
    
    if not last_checkin:
        return None
    
    if last_action and last_action['action'] in ['WC', 'SMOKE', 'EAT']:
        return {
            'action': last_action['action'],
            'timestamp': last_action['timestamp']
        }
    
    return None


def is_nickname_checked_in(nickname, user_id, logs):
    """Check if nickname is currently checked in"""
    last_checkin = None
    last_checkout = None
    
    for log in reversed(logs):
        if log['user_id'] == user_id and log['nickname'] == nickname:
            if log['action'] == 'CHECKIN' and not last_checkin:
                last_checkin = log
            elif log['action'] == 'CHECKOUT' and not last_checkout:
                last_checkout = log
            
            if last_checkin and last_checkout:
                break
    
    if not last_checkin:
        return False
    
    if not last_checkout:
        return True
    
    return last_checkin['timestamp'] > last_checkout['timestamp']


def get_last_checkin_time(nickname, user_id, logs):
    """Get the timestamp of the last check-in"""
    for log in reversed(logs):
        if log['user_id'] == user_id and log['nickname'] == nickname and log['action'] == 'CHECKIN':
            return log['timestamp']
    return None


def get_actions_and_durations(nickname, user_id, action_type, logs, current_time):
    """Get count and total duration for specific action type"""
    count = 0
    total_duration = 0.0
    
    last_checkin = get_last_checkin_time(nickname, user_id, logs)
    if not last_checkin:
        return {'count': 0, 'duration': 0.0}
    
    in_break = False
    break_start = None
    
    for log in logs:
        if log['user_id'] == user_id and log['nickname'] == nickname:
            if log['timestamp'] < last_checkin:
                continue
            
            if log['action'] == action_type:
                in_break = True
                break_start = log['timestamp']
                count += 1
            elif log['action'] == 'BACK' and in_break:
                if log['duration']:
                    total_duration += float(log['duration'])
                in_break = False
    
    if in_break and break_start:
        duration_ms = (current_time - break_start).total_seconds() / 60
        total_duration += duration_ms
    
    return {'count': count, 'duration': total_duration}


async def handle_action(update: Update, context: ContextTypes.DEFAULT_TYPE, nickname, action):
    """Handle user actions (checkin, checkout, wc, smoke, eat, back)"""
    user = update.effective_user
    user_id = str(user.id)
    chat_id = update.effective_chat.id
    name = f"{user.first_name} {user.last_name or ''}".strip()
    
    timestamp = datetime.now(timezone.utc)
    formatted_time = timestamp.astimezone(TIMEZONE).strftime('%Y-%m-%d %H:%M:%S')
    
    logs = database.get_all_current_logs()
    
    official_nickname = nickname.replace("@", "")
    username_for_display = official_nickname
    
    break_status = get_break_status(nickname, user_id, logs)
    
    action = action.lower()
    
    if action in ['wc', 'smoke', 'eat']:
        if break_status:
            await update.message.reply_text(
                get_message(user_id, 'actionBlockedOnBreak', 
                           break_status['action'].lower(), 
                           sanitize_text(username_for_display),
                           user_id,
                           formatted_time,
                           username_for_display),
                parse_mode=ParseMode.HTML
            )
            return
        
        if action == 'wc':
            action_upper = 'WC'
        elif action == 'smoke':
            action_upper = 'SMOKE'
        else:
            action_upper = 'EAT'
        
        if not is_nickname_checked_in(nickname, user_id, logs):
            await update.message.reply_text(
                get_message(user_id, 'actionFailedMustCheckIn', username_for_display),
                parse_mode=ParseMode.HTML
            )
            return
        
        success = database.log_action(timestamp, user_id, nickname, action_upper)
        
        if not success:
            await update.message.reply_text(
                get_message(user_id, 'actionFailedLog',
                           sanitize_text(name),
                           user_id,
                           action.capitalize(),
                           formatted_time),
                parse_mode=ParseMode.HTML
            )
            return
        
        if action == 'wc':
            await update.message.reply_text(
                get_message(user_id, 'toiletBreakStarted',
                           sanitize_text(username_for_display),
                           sanitize_text(username_for_display),
                           user_id,
                           formatted_time,
                           username_for_display),
                parse_mode=ParseMode.HTML
            )
        elif action == 'smoke':
            await update.message.reply_text(
                get_message(user_id, 'smokingBreakStarted',
                           sanitize_text(username_for_display),
                           sanitize_text(username_for_display),
                           user_id,
                           formatted_time,
                           username_for_display),
                parse_mode=ParseMode.HTML
            )
        elif action == 'eat':
            await update.message.reply_text(
                get_message(user_id, 'eatBreakStarted',
                           sanitize_text(username_for_display),
                           sanitize_text(username_for_display),
                           user_id,
                           formatted_time,
                           username_for_display),
                parse_mode=ParseMode.HTML
            )
        return
    
    if action == 'back':
        if not break_status:
            await update.message.reply_text(
                get_message(user_id, 'actionFailedNoActiveBreak',
                           sanitize_text(username_for_display),
                           user_id,
                           formatted_time),
                parse_mode=ParseMode.HTML
            )
            return
        
        duration_minutes = (timestamp - break_status['timestamp']).total_seconds() / 60
        
        success = database.log_action(timestamp, user_id, nickname, 'BACK', duration_minutes)
        
        if not success:
            await update.message.reply_text(
                get_message(user_id, 'actionFailedLog',
                           sanitize_text(name),
                           user_id,
                           'Back',
                           formatted_time),
                parse_mode=ParseMode.HTML
            )
            return
        
        break_start_time = break_status['timestamp'].astimezone(TIMEZONE).strftime('%Y-%m-%d %H:%M:%S')
        
        fine_amount = 0
        break_type = break_status['action']
        
        if break_type == 'EAT':
            if duration_minutes > 25:
                fine_amount = 20
        else:
            if duration_minutes > 60:
                fine_amount = 50
            elif duration_minutes > 35:
                fine_amount = 30
            elif duration_minutes >= 16:
                fine_amount = 20
        
        status_line = get_message(user_id, 'statusDurationWithinLimit')
        
        if fine_amount > 0:
            database.log_fine(timestamp, user_id, nickname, break_type, duration_minutes, fine_amount)
            
            break_type_map_en = {"WC": "Toilet", "SMOKE": "Smoking", "EAT": "Eat"}
            break_type_map_zh = {"WC": "厕所", "SMOKE": "抽烟", "EAT": "用餐"}
            break_type_en = break_type_map_en.get(break_type, break_type)
            break_type_zh = break_type_map_zh.get(break_type, break_type)
            
            group_message = (
                f"🚨 <b>Fine Issued / 罚款通知</b>\n\n"
                f"👤 User / 用户: {sanitize_text(name)}\n"
                f"📛 Nickname / 昵称: <code>{sanitize_text(username_for_display)}</code>\n"
                f"🆔 User ID / 用户ID: <code>{user_id}</code>\n"
                f"🎬 Break / 休息类型: {break_type_en} / {break_type_zh}\n"
                f"⏳ Final Duration / 总时长: {format_minutes_to_hours_minutes(duration_minutes)}\n"
                f"💰 <b>Fine / 罚款: ${fine_amount}</b>\n"
                f"🕒 Time / 时间: <code>{formatted_time}</code>\n\n"
                f"<i>A fine of ${fine_amount} has been recorded.</i>"
            )
            
            try:
                await context.bot.send_message(
                    chat_id=ALERT_GROUP_ID,
                    text=group_message,
                    parse_mode=ParseMode.HTML
                )
            except Exception as e:
                logger.error(f"Failed to send fine notification to group: {e}")
            
            status_line = get_message(user_id, 'warningBreakExceeded',
                                     format_minutes_to_hours_minutes(duration_minutes),
                                     fine_amount)
        
        action_map = {"WC": "Toilet Break", "SMOKE": "Smoking Break", "EAT": "Eat Break"}
        emoji_map = {"WC": "🚻", "SMOKE": "🚬", "EAT": "🍽️"}
        last_action = action_map.get(break_type, "Break")
        emoji = emoji_map.get(break_type, "↩️")
        formatted_duration = format_minutes_to_hours_minutes(duration_minutes)
        
        await update.message.reply_text(
            get_message(user_id, 'backFromBreak',
                       emoji,
                       last_action,
                       sanitize_text(username_for_display),
                       sanitize_text(username_for_display),
                       user_id,
                       break_start_time,
                       formatted_time,
                       formatted_duration,
                       status_line),
            parse_mode=ParseMode.HTML
        )
        return
    
    if action == 'checkin' or action == 'work':
        if is_nickname_checked_in(nickname, user_id, logs):
            await update.message.reply_text(
                get_message(user_id, 'actionFailedAlreadyCheckedIn',
                           sanitize_text(username_for_display),
                           user_id,
                           formatted_time),
                parse_mode=ParseMode.HTML
            )
            return
        
        success = database.log_action(timestamp, user_id, nickname, 'CHECKIN')
        
        if not success:
            await update.message.reply_text(
                get_message(user_id, 'actionFailedLog',
                           sanitize_text(name),
                           user_id,
                           'Check-In',
                           formatted_time),
                parse_mode=ParseMode.HTML
            )
            return
        
        await update.message.reply_text(
            get_message(user_id, 'checkInSuccess',
                       sanitize_text(name),
                       sanitize_text(username_for_display),
                       formatted_time),
            parse_mode=ParseMode.HTML
        )
        return
    
    if action == 'checkout' or action == 'off':
        if break_status:
            duration = (timestamp - break_status['timestamp']).total_seconds() / 60
            database.log_action(timestamp, user_id, nickname, 'BACK', duration)
        
        logs_refreshed = database.get_all_current_logs()
        wc_stats = get_actions_and_durations(nickname, user_id, 'WC', logs_refreshed, timestamp)
        smoke_stats = get_actions_and_durations(nickname, user_id, 'SMOKE', logs_refreshed, timestamp)
        eat_stats = get_actions_and_durations(nickname, user_id, 'EAT', logs_refreshed, timestamp)
        
        checkin_time = get_last_checkin_time(nickname, user_id, logs_refreshed)
        working_duration = "Not available"
        total_break_duration = wc_stats['duration'] + smoke_stats['duration'] + eat_stats['duration']
        
        if checkin_time:
            working_duration_seconds = (timestamp - checkin_time).total_seconds() - (total_break_duration * 60)
            hours = int(working_duration_seconds // 3600)
            minutes = int((working_duration_seconds % 3600) // 60)
            working_duration = f"{hours}h {minutes}m"
        
        wc_line = f"🚻 Toilet Breaks: {wc_stats['count']} time(s)" + (f", {format_minutes_to_hours_minutes(wc_stats['duration'])}" if wc_stats['duration'] > 0 else "")
        smoke_line = f"🚬 Smoke Breaks: {smoke_stats['count']} time(s)" + (f", {format_minutes_to_hours_minutes(smoke_stats['duration'])}" if smoke_stats['duration'] > 0 else "")
        eat_line = f"🍽️ Eat Breaks: {eat_stats['count']} time(s)" + (f", {format_minutes_to_hours_minutes(eat_stats['duration'])}" if eat_stats['duration'] > 0 else "")
        total_line = f"📊 Total Breaks: {wc_stats['count'] + smoke_stats['count'] + eat_stats['count']} time(s)"
        
        summary = '\n'.join([wc_line, smoke_line, eat_line, total_line])
        
        await update.message.reply_text(
            get_message(user_id, 'checkoutSuccess',
                       sanitize_text(name),
                       sanitize_text(username_for_display),
                       formatted_time,
                       summary,
                       format_minutes_to_hours_minutes(total_break_duration),
                       working_duration),
            parse_mode=ParseMode.HTML
        )
        
        database.log_action(timestamp, user_id, nickname, 'CHECKOUT')
        return


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user
    user_id = str(user.id)
    name = f"{user.first_name} {user.last_name or ''}".strip()
    
    database.save_or_update_user(user_id, name)
    database.store_user_chat_id(user_id, str(update.effective_chat.id), update.effective_chat.type)
    
    nicknames = extract_nicknames_from_name(name)
    
    if not nicknames or nicknames[0] == "@Unknown":
        await update.message.reply_text(
            get_message(user_id, 'profileIncomplete'),
            parse_mode=ParseMode.HTML
        )
        return
    
    for nickname in nicknames:
        database.save_user_nickname(user_id, nickname)
    
    await update.message.reply_text(
        get_message(user_id, 'welcomeMessage', sanitize_text(name)),
        parse_mode=ParseMode.HTML
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    user_id = str(update.effective_user.id)
    
    uptime = datetime.now(timezone.utc) - BOT_START_TIME
    uptime_str = str(uptime).split('.')[0]
    
    help_text = get_message(user_id, 'helpTitle')
    help_text += get_message(user_id, 'helpUserCommands')
    
    if is_admin_user(user_id):
        help_text += get_message(user_id, 'helpAdminCommands')
    
    help_text += get_message(user_id, 'helpActions')
    help_text += get_message(user_id, 'helpBotStatus', BOT_VERSION, uptime_str)
    
    await update.message.reply_text(help_text, parse_mode=ParseMode.HTML)


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /status command - show user's current status"""
    user_id = str(update.effective_user.id)
    name = f"{update.effective_user.first_name} {update.effective_user.last_name or ''}".strip()
    
    logs = database.get_all_current_logs()
    nicknames = database.get_user_nicknames(user_id)
    
    if not nicknames:
        nicknames = extract_nicknames_from_name(name)
    
    report = get_message(user_id, 'statusReportTitle', sanitize_text(name), user_id)
    
    has_active = False
    for nickname in nicknames:
        if is_nickname_checked_in(nickname, user_id, logs):
            has_active = True
            checkin_time = get_last_checkin_time(nickname, user_id, logs)
            
            if checkin_time:
                working_duration = (datetime.now(timezone.utc) - checkin_time).total_seconds() / 60
                report += get_message(user_id, 'statusNickname', sanitize_text(nickname))
                report += get_message(user_id, 'statusShiftStarted', 
                                     checkin_time.astimezone(TIMEZONE).strftime('%Y-%m-%d %H:%M:%S'))
                report += get_message(user_id, 'statusWorkingFor', 
                                     format_minutes_to_hours_minutes(working_duration))
                
                break_status = get_break_status(nickname, user_id, logs)
                if break_status:
                    break_duration = (datetime.now(timezone.utc) - break_status['timestamp']).total_seconds() / 60
                    if break_status['action'] == 'WC':
                        status_text = get_message(user_id, 'statusOnToiletBreak', int(break_duration))
                    elif break_status['action'] == 'SMOKE':
                        status_text = get_message(user_id, 'statusOnSmokeBreak', int(break_duration))
                    else:
                        status_text = get_message(user_id, 'statusOnEatBreak', int(break_duration))
                else:
                    status_text = get_message(user_id, 'statusWorking')
                
                report += get_message(user_id, 'statusCurrentStatus', status_text)
                report += "\n"
    
    if not has_active:
        report = get_message(user_id, 'statusNoActiveShift', sanitize_text(name), user_id)
    
    await update.message.reply_text(report, parse_mode=ParseMode.HTML)


async def live_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /live command - show dashboard of all active users (admin only)"""
    user_id = str(update.effective_user.id)
    
    if not is_admin_user(user_id):
        await update.message.reply_text(
            get_message(user_id, 'adminOnlyCommand', 'live'),
            parse_mode=ParseMode.HTML
        )
        return
    
    logs = database.get_all_current_logs()
    current_time = datetime.now(timezone.utc)
    formatted_time = current_time.astimezone(TIMEZONE).strftime('%Y-%m-%d %H:%M:%S')
    
    active_users = {}
    
    for log in logs:
        uid = log['user_id']
        nick = log['nickname']
        
        key = f"{uid}_{nick}"
        
        if key not in active_users:
            if is_nickname_checked_in(nick, uid, logs):
                active_users[key] = {
                    'user_id': uid,
                    'nickname': nick,
                    'checkin_time': get_last_checkin_time(nick, uid, logs),
                    'break_status': get_break_status(nick, uid, logs)
                }
    
    dashboard = get_message(user_id, 'liveDashboardTitle', formatted_time)
    
    if not active_users:
        dashboard += get_message(user_id, 'liveDashboardNoActive')
    else:
        dashboard += get_message(user_id, 'liveDashboardActiveCount', len(active_users))
        
        for key, data in active_users.items():
            nick_display = data['nickname'].replace('@', '')
            duration = (current_time - data['checkin_time']).total_seconds() / 60
            
            if data['break_status']:
                break_duration = (current_time - data['break_status']['timestamp']).total_seconds() / 60
                if data['break_status']['action'] == 'WC':
                    status = get_message(user_id, 'liveDashboardToiletBreak', int(break_duration))
                elif data['break_status']['action'] == 'SMOKE':
                    status = get_message(user_id, 'liveDashboardSmokeBreak', int(break_duration))
                else:
                    status = get_message(user_id, 'liveDashboardEatBreak', int(break_duration))
            else:
                status = get_message(user_id, 'liveDashboardWorking', int(duration))
            
            dashboard += f"<b>{sanitize_text(nick_display)}</b> - {status}\n"
    
    await update.message.reply_text(dashboard, parse_mode=ParseMode.HTML)


async def finereport_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /finereport command - show all fines (admin only)"""
    user_id = str(update.effective_user.id)
    
    if not is_admin_user(user_id):
        await update.message.reply_text(
            get_message(user_id, 'adminOnlyCommand', 'finereport'),
            parse_mode=ParseMode.HTML
        )
        return
    
    fines = database.get_fines()
    current_time = datetime.now(TIMEZONE).strftime('%Y-%m-%d %H:%M:%S')
    
    report = get_message(user_id, 'fineReportTitle', current_time)
    
    if not fines:
        report += get_message(user_id, 'fineReportNoFines')
    else:
        for fine in fines:
            nick_display = fine['nickname'].replace('@', '')
            break_type_map = {"WC": "Toilet", "SMOKE": "Smoking", "EAT": "Eat"}
            break_type = break_type_map.get(fine['break_type'], fine['break_type'])
            
            fine_date = fine['timestamp'].astimezone(TIMEZONE).strftime('%Y-%m-%d %H:%M:%S')
            duration_str = format_minutes_to_hours_minutes(fine['duration'])
            
            report += get_message(user_id, 'fineReportEntry',
                                 sanitize_text(nick_display),
                                 fine['user_id'],
                                 fine['fine_amount'],
                                 break_type,
                                 duration_str,
                                 fine_date)
    
    await update.message.reply_text(report, parse_mode=ParseMode.HTML)


async def setlang_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /setlang command - set user language (admin only)"""
    user_id = str(update.effective_user.id)
    
    if not is_admin_user(user_id):
        await update.message.reply_text(
            get_message(user_id, 'adminOnlyCommand', 'setlang'),
            parse_mode=ParseMode.HTML
        )
        return
    
    if len(context.args) < 2:
        await update.message.reply_text(
            "Usage: /setlang <ID or Nickname> <en/zh>",
            parse_mode=ParseMode.HTML
        )
        return
    
    identifier = context.args[0]
    language = context.args[1].lower()
    
    if language not in ['en', 'zh']:
        await update.message.reply_text(
            get_message(user_id, 'langSetFailed', identifier),
            parse_mode=ParseMode.HTML
        )
        return
    
    target_user = database.find_user_by_identifier(identifier)
    
    if not target_user:
        await update.message.reply_text(
            get_message(user_id, 'langSetFailed', identifier),
            parse_mode=ParseMode.HTML
        )
        return
    
    success = database.set_user_language(target_user['user_id'], language)
    
    if success:
        await update.message.reply_text(
            get_message(user_id, 'langSetSuccess', identifier, language),
            parse_mode=ParseMode.HTML
        )
    else:
        await update.message.reply_text(
            get_message(user_id, 'langSetFailed', identifier),
            parse_mode=ParseMode.HTML
        )


async def location_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle location updates"""
    user_id = str(update.effective_user.id)
    location = update.message.location
    
    if location:
        database.update_user_location(user_id, location.latitude, location.longitude)
        await update.message.reply_text(
            get_message(user_id, 'locationUpdated'),
            parse_mode=ParseMode.HTML
        )


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages for actions"""
    user = update.effective_user
    user_id = str(user.id)
    text = update.message.text.strip().lower()
    name = f"{user.first_name} {user.last_name or ''}".strip()
    
    database.save_or_update_user(user_id, name)
    
    nicknames = database.get_user_nicknames(user_id)
    if not nicknames:
        nicknames = extract_nicknames_from_name(name)
        for nick in nicknames:
            database.save_user_nickname(user_id, nick)
    
    parts = text.split()
    
    if len(parts) == 2:
        potential_nickname = parts[0]
        action = parts[1]
        
        if not potential_nickname.startswith('@'):
            potential_nickname = f"@{potential_nickname}"
        
        if potential_nickname in nicknames:
            await handle_action(update, context, potential_nickname, action)
            return
    
    if len(parts) == 1:
        action = parts[0]
        
        if action in ['work', 'off', 'wc', 'smoke', 'eat', 'back', 'checkin', 'checkout']:
            if nicknames:
                await handle_action(update, context, nicknames[0], action)
                return


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    logger.error(f"Update {update} caused error {context.error}")


def main():
    """Main function to run the bot"""
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN environment variable not set")
        return
    
    try:
        database.init_database()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        return
    
    application = Application.builder().token(token).build()
    
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status_command))
    application.add_handler(CommandHandler("live", live_command))
    application.add_handler(CommandHandler("finereport", finereport_command))
    application.add_handler(CommandHandler("setlang", setlang_command))
    application.add_handler(MessageHandler(filters.LOCATION, location_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    
    application.add_error_handler(error_handler)
    
    logger.info("Bot started successfully")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
