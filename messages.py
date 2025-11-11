MESSAGES = {
    "en": {
        "accessDenied": "🚫 <b>Access Denied</b> for User ID <code>{}</code>. Please contact an administrator.",
        "locationUpdated": "✅ <b>Location Updated</b>\nYour location has been successfully recorded.",
        "invalidButton": "⚠️ <b>Invalid Button</b>. Please use /start to refresh your options.",
        "invalidNicknameButton": "⚠️ <b>Invalid Nickname in button.</b> Your profile may have changed. Use /start to refresh.",
        "actionBlockedOnBreak": "⚠️ <b>Action Blocked</b>\nReason: Nickname is on an {} break\nNickname: <code>{}</code>\nUser ID: <code>{}</code>\nAction: None\nTime: <code>{}</code>\n\n<i>Next:</i> Return with '<code>{} back</code>'.",
        "actionFailedNoActiveBreak": "⚠️ <b>Action Failed</b>\nReason: No active break\nNickname: <code>{}</code>\nUser ID: <code>{}</code>\nAction: Back\nTime: <code>{}</code>\n\n<i>Next:</i> Start a break with 'wc', 'smoke', or 'eat'.",
        "actionFailedAlreadyCheckedIn": "⚠️ <b>Action Failed</b>\nReason: Already checked in\nNickname: <code>{}</code>\nUser ID: <code>{}</code>\nAction: Check-In\nTime: <code>{}</code>\n\n<i>Next:</i> Select an action to continue.",
        "actionFailedAlreadyOnBreak": "⚠️ <b>Action Failed</b>\nReason: Already on an {} break\nNickname: <code>{}</code>\nUser ID: <code>{}</code>\nAction: {}\nTime: <code>{}</code>\n\n<i>Next:</i> Return with '<code>{} back</code>'.",
        "actionFailedLog": "⚠️ <b>Action Failed</b>\nReason: Failed to log action\nNickname: <code>{}</code>\nUser ID: <code>{}</code>\nAction: {}\nTime: <code>{}</code>\n\n<i>Next:</i> Try again or contact support.",
        "checkInSuccess": "✅ <b>Check-In Successful</b>\n👤 Welcome: {}\n📛 Nickname: <code>{}</code>\n🎬 Action: Check-In\n🕒 Time: <code>{}</code>",
        "checkoutSuccess": "🏁 <b>Check-Out Successful</b>\n👤 Goodbye: {}\n📛 Nickname: <code>{}</code>\n🕒 Time: <code>{}</code>\n\n<b>--- Session Summary ---</b>\n{}\n\n⏳ <b>Total Break Time:</b> {}\n💼 <b>Working Time:</b> {}\n\n<i>Next:</i> Check in again when ready.",
        "toiletBreakStarted": "🚻 <b>Toilet Break Started</b>\n📍 Status: Break started for {}\n📛 Nickname: <code>{}</code>\n🆔 User ID: <code>{}</code>\n🎬 Action: Toilet Break\n🕒 Time: <code>{}</code>\n⏳ Duration: You have 15 minutes for WC/Smoke\n\n<i>Next:</i> Return with '<code>{} back</code>'.",
        "smokingBreakStarted": "🚬 <b>Smoking Break Started</b>\n📍 Status: Break started for {}\n📛 Nickname: <code>{}</code>\n🆔 User ID: <code>{}</code>\n🎬 Action: Smoking Break\n🕒 Time: <code>{}</code>\n⏳ Duration: You have 15 minutes for WC/Smoke\n\n<i>Next:</i> Return with '<code>{} back</code>'.",
        "eatBreakStarted": "🍽️ <b>Eat Break Started</b>\n📍 Status: Break started for {}\n📛 Nickname: <code>{}</code>\n🆔 User ID: <code>{}</code>\n🎬 Action: Eat Break\n🕒 Time: <code>{}</code>\n⏳ Duration: You have 25 minutes for your Eat break\n\n<i>Next:</i> Return with '<code>{} back</code>'.",
        "backFromBreak": "{} <b>Back from Break</b>\n📍 Status: Returned from {} for {}\n📛 Nickname: <code>{}</code>\n🆔 User ID: <code>{}</code>\n🎬 Action: Back\n🕒 Break Started: <code>{}</code>\n🕒 Returned: <code>{}</code>\n⏳ Duration: {}\n{}\n\n<i>Next:</i> Select an action from the keyboard below.",
        "warningBreakExceeded": "⚠️ Warning: Break exceeded limit ({})\n💰 Fine: ${} (Reported to Group)",
        "statusDurationWithinLimit": "✔️ Status: Duration within time limit",
        "actionFailedReason": "⚠️ <b>Action Failed</b>\nReason: {}\n📛 Nickname: <code>{}</code>\n🆔 User ID: <code>{}</code>\n🎬 Action: {}\n🕒 Time: <code>{}</code>\n\n<i>Next:</i> Try again or contact support.",
        "invalidCommand": "⚠️ <b>Invalid Command</b>\nReason: {}\n<i>Next:</i> Use /start for options or /help for a list of all commands.",
        "systemError": "⚠️ <b>System Error</b>\nAn unexpected error occurred. Please try again or contact support if the problem persists.",
        "profileIncomplete": "⚠️ <b>Profile Incomplete</b>\nReason: No valid nicknames found. Please update your Telegram name to include an ID (e.g., \"John ID:400\") and try /start again.",
        "welcomeMessage": "🎉 <b>Welcome to ManagerProBot, {}!</b>\nUse commands like /status or /help for more options.",
        "statusReportTitle": "📋 <b>Live Status for {}</b> (ID: <code>{}</code>)\n\n",
        "statusNoActiveShift": "ℹ️ No active shifts found for <b>{}</b> (ID: <code>{}</code>).",
        "statusNickname": "<b>{}:</b>\n",
        "statusShiftStarted": " - <b>Shift Started:</b> {}\n",
        "statusWorkingFor": " - <b>Working For:</b> {}\n",
        "statusCurrentStatus": " - <b>Current Status:</b> {}\n",
        "statusOnToiletBreak": "🚻 On Toilet Break (for {}m)",
        "statusOnSmokeBreak": "🚬 On Smoke Break (for {}m)",
        "statusOnEatBreak": "🍽️ On Eat Break (for {}m)",
        "statusWorking": "✅ Working",
        "statusNoActiveShiftForNickname": " - No active shift.\n",
        "liveDashboardTitle": "📊 <b>Live Team Dashboard</b>\n<i>As of {}</i>\n\n",
        "liveDashboardNoActive": "No employees are currently active.",
        "liveDashboardActiveCount": "<b>Currently Active: {}</b>\n\n",
        "liveDashboardWorking": "✅ Working (Checked in for {}m)",
        "liveDashboardToiletBreak": "🚻 On Toilet Break (for {}m)",
        "liveDashboardSmokeBreak": "🚬 On Smoke Break (for {}m)",
        "liveDashboardEatBreak": "🍽️ On Eat Break (for {}m)",
        "fineReportTitle": "💰 <b>Fine Report (Current Sessions)</b>\n<i>As of {}</i>\n\n",
        "fineReportNoFines": "No fines have been recorded in the current active sessions.",
        "fineReportEntry": "<b>{}</b> (<code>{}</code>)\n - Fine: ${}\n - Reason: {} break exceeded limit.\n - Duration: {}\n - Date: {}\n\n",
        "userNotFound": "⚠️ <b>User Not Found</b>: Could not find a user with the identifier <code>{}</code>.",
        "helpTitle": "📚 <b>ManagerProBot Help</b>\n",
        "helpUserCommands": "<b>User Commands:</b>\n- /start: Get a welcome message\n- /status: View your live shift status\n- /ID<nickname>: View activity log (e.g., /ID400)\n- <nickname> <action>: Perform an action\n- To update your location, share your live location.\n\n",
        "helpAdminCommands": "<b>Admin Commands:</b>\n- /live: Show live dashboard of all active users\n- /checkuser <ID>: Check status of a specific user\n- /report: View aggregate stats for current sessions\n- /finereport: View a report of all fines from current sessions\n- /nobreak: Report users working without breaks\n- /setlang <ID or Nickname> <en/zh>: Set user's language\n- /clearlogs all: Clear all logs\n- /clearlogs <ID or Nickname>: Clear logs for a specific user\n\n",
        "helpActions": "<b>Actions:</b> work, off, wc, smoke, eat, back\n\n",
        "helpBotStatus": "<b>Bot Status:</b> Version <code>{}</code>, Uptime <code>{}</code>",
        "reportTitle": "📊 <b>ManagerProBot Report (Current Sessions)</b> | {}\n\n",
        "reportLeastBreakTime": "<b>🏆 Top 10 Least Break Time</b>\n",
        "reportMostBreaks": "<b>📈 Top 10 Most Breaks</b>\n",
        "reportNoData": "No data for active sessions.\n",
        "activityLogTitle": "<b>Activity Log for <code>{}</code></b>\nLast Check-In: <code>{}</code>\n\n",
        "activityLogEntry": "• 🕒 {} | 🎬 {} | ⏳ {}\n",
        "activityLogNoCheckIn": "No active check-in session found for nickname <code>{}</code>.",
        "activityLogError": "An error occurred while fetching logs for <code>{}</code>.",
        "adminOnlyCommand": "🚫 <b>Access Denied</b>: The /{} command is for administrators only.",
        "langSetSuccess": "✅ <b>Language Set</b>: Language for <code>{}</code> set to <b>{}</b>.",
        "langSetFailed": "⚠️ <b>Failed to Set Language</b>: User <code>{}</code> not found or invalid language code. Use 'en' or 'zh'.",
        "clearLogsAllConfirm": "🗑️ <b>Confirm Clear All Logs</b>\nAre you sure you want to delete ALL log entries?\n\n<b>This action is irreversible.</b> If you are sure, reply with `confirm clear all`.",
        "clearLogsUserConfirm": "🗑️ <b>Confirm Clear Logs for User</b>\nAre you sure you want to delete all log entries for <code>{}</code> ({})?\n\n<b>This action is irreversible.</b> If you are sure, reply with `confirm clear {}`.",
        "clearLogsSuccessAll": "✅ <b>All Logs Cleared</b>: All log entries have been successfully deleted.",
        "clearLogsSuccessUser": "✅ <b>Logs Cleared</b>: All log entries for <code>{}</code> have been successfully deleted.",
        "clearLogsCanceled": "🚫 <b>Clear Logs Canceled</b>.",
        "clearLogsFailed": "⚠️ <b>Failed to Clear Logs</b>: {}",
        "clearLogsAdminOnly": "🚫 <b>Access Denied</b>: The /clearlogs command is for administrators only.",
        "actionFailedMustCheckIn": "⚠️ <b>Action Failed</b>\nReason: You must check in before performing this action.\n<i>Next:</i> Please check in for <code>{}</code> first.",
        "noBreakReportTitle": "🕒 <b>No-Break Report (Current Sessions)</b>\n<i>As of {}</i>\n\n",
        "noBreakReportEntry": "<b>{}</b> (<code>{}</code>)\n - Working Since: {}\n - Duration: {}\n\n",
        "noBreakReportNoUsers": "All currently active users have taken a break."
    },
    "zh": {
        "accessDenied": "🚫 <b>访问被拒绝</b> (用户ID: <code>{}</code>)。请联系管理员。",
        "locationUpdated": "✅ <b>位置更新成功</b>\n您的位置已成功记录。",
        "invalidButton": "⚠️ <b>无效按钮</b>。请使用 /start 刷新您的选项。",
        "invalidNicknameButton": "⚠️ <b>按钮中的昵称无效。</b>您的个人资料可能已更改。请使用 /start 刷新。",
        "actionBlockedOnBreak": "⚠️ <b>操作被阻止</b>\n原因: 昵称正在休息中（{}）\n昵称: <code>{}</code>\n用户ID: <code>{}</code>\n操作: 无\n时间: <code>{}</code>\n\n<i>下一步:</i> 使用 '<code>{} back</code>' 返回。",
        "actionFailedNoActiveBreak": "⚠️ <b>操作失败</b>\n原因: 没有活跃的休息\n昵称: <code>{}</code>\n用户ID: <code>{}</code>\n操作: 返回\n时间: <code>{}</code>\n\n<i>下一步:</i> 开始休息请使用 'wc', 'smoke', 或 'eat'。",
        "actionFailedAlreadyCheckedIn": "⚠️ <b>操作失败</b>\n原因: 已签入\n昵称: <code>{}</code>\n用户ID: <code>{}</code>\n操作: 签入\n时间: <code>{}</code>\n\n<i>下一步:</i> 选择一个操作继续。",
        "actionFailedAlreadyOnBreak": "⚠️ <b>操作失败</b>\n原因: 正在休息中（{}）\n昵称: <code>{}</code>\n用户ID: <code>{}</code>\n操作: {}\n时间: <code>{}</code>\n\n<i>下一步:</i> 使用 '<code>{} back</code>' 返回。",
        "actionFailedLog": "⚠️ <b>操作失败</b>\n原因: 记录操作失败\n昵称: <code>{}</code>\n用户ID: <code>{}</code>\n操作: {}\n时间: <code>{}</code>\n\n<i>下一步:</i> 请重试或联系支持。",
        "checkInSuccess": "✅ <b>签入成功</b>\n👤 欢迎: {}\n📛 昵称: <code>{}</code>\n🎬 操作: 签入\n🕒 时间: <code>{}</code>",
        "checkoutSuccess": "🏁 <b>签出成功</b>\n👤 再见: {}\n📛 昵称: <code>{}</code>\n🕒 时间: <code>{}</code>\n\n<b>--- 时段总结 ---</b>\n{}\n\n⏳ <b>总休息时间:</b> {}\n💼 <b>工作时间:</b> {}\n\n<i>下一步:</i> 准备好后再次签入。",
        "toiletBreakStarted": "🚻 <b>厕所休息开始</b>\n📍 状态: {} 开始休息\n📛 昵称: <code>{}</code>\n🆔 用户ID: <code>{}</code>\n🎬 操作: 厕所休息\n🕒 时间: <code>{}</code>\n⏳ 时长: 厕所/吸烟休息限时15分钟\n\n<i>下一步:</i> 使用 '<code>{} back</code>' 返回。",
        "smokingBreakStarted": "🚬 <b>吸烟休息开始</b>\n📍 状态: {} 开始休息\n📛 昵称: <code>{}</code>\n🆔 用户ID: <code>{}</code>\n🎬 操作: 吸烟休息\n🕒 时间: <code>{}</code>\n⏳ 时长: 厕所/吸烟休息限时15分钟\n\n<i>下一步:</i> 使用 '<code>{} back</code>' 返回。",
        "eatBreakStarted": "🍽️ <b>用餐休息开始</b>\n📍 状态: {} 开始休息\n📛 昵称: <code>{}</code>\n🆔 用户ID: <code>{}</code>\n🎬 操作: 用餐休息\n🕒 时间: <code>{}</code>\n⏳ 时长: 用餐休息限时25分钟\n\n<i>下一步:</i> 使用 '<code>{} back</code>' 返回。",
        "backFromBreak": "{} <b>从休息返回</b>\n📍 状态: {} 已从休息返回\n📛 昵称: <code>{}</code>\n🆔 用户ID: <code>{}</code>\n🎬 操作: 返回\n🕒 休息开始: <code>{}</code>\n🕒 返回: <code>{}</code>\n⏳ 时长: {}\n{}\n\n<i>下一步:</i> 从下方键盘中选择一个操作。",
        "warningBreakExceeded": "⚠️ 警告: 休息时间超出限制 ({})\n💰 罚款: ${} (已报告给群组)",
        "statusDurationWithinLimit": "✔️ 状态: 时长在限制内",
        "actionFailedReason": "⚠️ <b>操作失败</b>\n原因: {}\n📛 昵称: <code>{}</code>\n🆔 用户ID: <code>{}</code>\n🎬 操作: {}\n🕒 时间: <code>{}</code>\n\n<i>下一步:</i> 请重试或联系支持。",
        "invalidCommand": "⚠️ <b>无效命令</b>\n原因: {}\n<i>下一步:</i> 使用 /start 获取选项或 /help 获取所有命令列表。",
        "systemError": "⚠️ <b>系统错误</b>\n发生意外错误。请重试或联系支持。",
        "profileIncomplete": "⚠️ <b>资料不完整</b>\n原因: 未找到有效昵称。请更新您的Telegram名称以包含ID（例如，\"John ID:400\"）并再次尝试 /start。",
        "welcomeMessage": "🎉 <b>欢迎使用 ManagerProBot, {}！</b>\n使用 /status 或 /help 命令获取更多选项。",
        "statusReportTitle": "📋 <b>{} 的实时状态</b> (ID: <code>{}</code>)\n\n",
        "statusNoActiveShift": "ℹ️ <b>{}</b> (ID: <code>{}</code>) 没有活跃的班次。",
        "statusNickname": "<b>{}:</b>\n",
        "statusShiftStarted": " - <b>班次开始:</b> {}\n",
        "statusWorkingFor": " - <b>工作时长:</b> {}\n",
        "statusCurrentStatus": " - <b>当前状态:</b> {}\n",
        "statusOnToiletBreak": "🚻 正在厕所休息 ({}分钟)",
        "statusOnSmokeBreak": "🚬 正在吸烟休息 ({}分钟)",
        "statusOnEatBreak": "🍽️ 正在用餐休息 ({}分钟)",
        "statusWorking": "✅ 正在工作",
        "statusNoActiveShiftForNickname": " - 没有活跃班次。\n",
        "liveDashboardTitle": "📊 <b>实时团队仪表板</b>\n<i>截至 {}</i>\n\n",
        "liveDashboardNoActive": "目前没有员工处于活跃状态。",
        "liveDashboardActiveCount": "<b>当前活跃: {}</b>\n\n",
        "liveDashboardWorking": "✅ 正在工作 (已签入 {}分钟)",
        "liveDashboardToiletBreak": "🚻 正在厕所休息 ({}分钟)",
        "liveDashboardSmokeBreak": "🚬 正在吸烟休息 ({}分钟)",
        "liveDashboardEatBreak": "🍽️ 正在用餐休息 ({}分钟)",
        "fineReportTitle": "💰 <b>罚款报告 (当前时段)</b>\n<i>截至 {}</i>\n\n",
        "fineReportNoFines": "当前活跃时段内没有记录罚款。",
        "fineReportEntry": "<b>{}</b> (<code>{}</code>)\n - 罚款: ${}\n - 原因: {} 休息超过限制。\n - 时长: {}\n - 日期: {}\n\n",
        "userNotFound": "⚠️ <b>用户未找到</b>: 未找到标识符为 <code>{}</code> 的用户。",
        "helpTitle": "📚 <b>ManagerProBot 帮助</b>\n",
        "helpUserCommands": "<b>用户命令:</b>\n- /start: 获取欢迎消息\n- /status: 查看您的实时班次状态\n- /ID<昵称>: 查看活动日志（例如: /ID400）\n- <昵称> <操作>: 执行操作\n- 要更新您的位置，请分享您的实时位置。\n\n",
        "helpAdminCommands": "<b>管理员命令:</b>\n- /live: 显示所有活跃用户的实时仪表板\n- /checkuser <ID>: 检查特定用户的状态\n- /report: 查看当前时段的汇总统计信息\n- /finereport: 查看当前时段的所有罚款报告\n- /nobreak: 报告未休息的员工\n- /setlang <ID 或 昵称> <en/zh>: 设置用户语言\n- /clearlogs all: 清除所有日志\n- /clearlogs <ID 或 昵称>: 清除特定用户的日志\n\n",
        "helpActions": "<b>操作:</b> work(上班), off(下班), wc(厕所), smoke(抽烟), eat(用餐), back(回座)\n\n",
        "helpBotStatus": "<b>机器人状态:</b> 版本 <code>{}</code>, 运行时间 <code>{}</code>",
        "reportTitle": "📊 <b>ManagerProBot 报告 (当前时段)</b> | {}\n\n",
        "reportLeastBreakTime": "<b>🏆 休息时间最少的前10名</b>\n",
        "reportMostBreaks": "<b>📈 休息次数最多的前10名</b>\n",
        "reportNoData": "活跃时段无数据。\n",
        "activityLogTitle": "<b><code>{}</code> 的活动日志</b>\n上次签入: <code>{}</code>\n\n",
        "activityLogEntry": "• 🕒 {} | 🎬 {} | ⏳ {}\n",
        "activityLogNoCheckIn": "昵称 <code>{}</code> 没有活跃的签入会话。",
        "activityLogError": "获取 <code>{}</code> 的日志时发生错误。",
        "adminOnlyCommand": "🚫 <b>访问被拒绝</b>: /{} 命令仅限管理员使用。",
        "langSetSuccess": "✅ <b>语言设置成功</b>: <code>{}</code> 的语言已设置为 <b>{}</b>。",
        "langSetFailed": "⚠️ <b>设置语言失败</b>: 未找到用户 <code>{}</code> 或语言代码无效。请使用 'en' 或 'zh'。",
        "clearLogsAllConfirm": "🗑️ <b>确认清除所有日志</b>\n您确定要删除所有日志条目吗？\n\n<b>此操作不可逆。</b>如果您确定，请回复 `confirm clear all`。",
        "clearLogsUserConfirm": "🗑️ <b>确认清除用户日志</b>\n您确定要删除 <code>{}</code> ({}) 的所有日志条目吗？\n\n<b>此操作不可逆。</b>如果您确定，请回复 `confirm clear {}`。",
        "clearLogsSuccessAll": "✅ <b>所有日志已清除</b>: 所有日志条目已成功删除。",
        "clearLogsSuccessUser": "✅ <b>日志已清除</b>: <code>{}</code> 的所有日志条目已成功删除。",
        "clearLogsCanceled": "🚫 <b>清除日志已取消</b>。",
        "clearLogsFailed": "⚠️ <b>清除日志失败</b>: {}",
        "clearLogsAdminOnly": "🚫 <b>访问被拒绝</b>: /clearlogs 命令仅限管理员使用。",
        "actionFailedMustCheckIn": "⚠️ <b>操作失败</b>\n原因: 您必须先签入才能执行此操作。\n<i>下一步:</i> 请先为 <code>{}</code> 签入。",
        "noBreakReportTitle": "🕒 <b>无休息报告 (当前时段)</b>\n<i>截至 {}</i>\n\n",
        "noBreakReportEntry": "<b>{}</b> (<code>{}</code>)\n - 上班时间: {}\n - 时长: {}\n\n",
        "noBreakReportNoUsers": "所有当前活跃的用户都已休息过。"
    }
}

def get_message(user_id, key, *args, language=None):
    """Get a localized message"""
    from database import get_user_language
    
    if language is None:
        language = get_user_language(user_id) if user_id else 'en'
    
    lang = language or 'en'
    message = MESSAGES.get(lang, {}).get(key) or MESSAGES['en'].get(key)
    
    if not message:
        return f"Error: Message key '{key}' not found."
    
    try:
        return message.format(*args)
    except Exception as e:
        return message


def sanitize_text(text):
    """Sanitize text for HTML output"""
    if text is None:
        return ""
    if not isinstance(text, str):
        text = str(text)
    if text.strip() == "":
        return ""
    
    text = text.replace('\r\n', ' ').replace('\n', ' ').replace('\r', ' ')
    text = text.replace('<', '&lt;').replace('>', '&gt;').replace('&', '&amp;')
    
    return text.strip()


def format_minutes_to_hours_minutes(total_minutes):
    """Format minutes to hours and minutes"""
    if total_minutes is None or total_minutes == 0:
        return "0m"
    
    total_seconds = round(total_minutes * 60)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    
    result = ""
    if hours > 0:
        result += f"{hours}h "
    result += f"{minutes}m"
    
    if result == "":
        result = "<1m"
    
    return result.strip()
