from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu(is_owner=False):
    buttons = [[InlineKeyboardButton("🛠 Admin Panel", callback_data="admin_panel")]]
    if is_owner:
        buttons.append([
            InlineKeyboardButton("👑 Owner Panel", callback_data="owner_panel")
        ])
    return InlineKeyboardMarkup(buttons)



def admin_panel_keyboard():
    rows = [
        [InlineKeyboardButton("📱 Add Your Number", callback_data="add_number")],
        [InlineKeyboardButton("📥 Add Source Group", callback_data="add_source")],
        [InlineKeyboardButton("🎯 Add Target Group", callback_data="add_target")],
        [InlineKeyboardButton("⏱ Set Delay", callback_data="set_delay")],
        [InlineKeyboardButton("▶️ Start Member Transfer", callback_data="start_transfer")],
        [InlineKeyboardButton("⏹ Stop Member Transfer", callback_data="stop_transfer")],
        [InlineKeyboardButton("📄 View Logs", callback_data="view_logs")],
        [InlineKeyboardButton("📊 Check Status", callback_data="check_status")],
    ]
    return InlineKeyboardMarkup(rows)



def owner_panel_keyboard():
    rows = [
        [InlineKeyboardButton("➕ Add Subscription", callback_data="owner_add_sub")],
        [InlineKeyboardButton("🗑 Delete Subscription", callback_data="owner_delete_sub")],
        [InlineKeyboardButton("📢 Broadcast Message", callback_data="owner_broadcast")],
        [InlineKeyboardButton("🚫 Ban User", callback_data="owner_ban")],
        [InlineKeyboardButton("✅ Unban User", callback_data="owner_unban")],
    ]
    return InlineKeyboardMarkup(rows)