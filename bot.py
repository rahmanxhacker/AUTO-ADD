from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from config import BOT_TOKEN, OWNER_ID
from database import (
    init_db,
    has_active_subscription,
    get_subscription,
)
from keyboards import (
    main_menu,
    admin_panel_keyboard,
    owner_panel_keyboard,
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id == OWNER_ID:
        await update.message.reply_text(
            "👑 Welcome Owner!",
            reply_markup=main_menu(is_owner=True),
        )
        return

    if not has_active_subscription(user.id):
        await update.message.reply_text(
            "❌ Your subscription is not active.\n"
            "Please purchase a subscription to use this bot."
        )
        return

    await update.message.reply_text(
        "✅ Your subscription is active.", reply_markup=main_menu()
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data
    user_id = query.from_user.id

    if data == "admin_panel":
        if user_id != OWNER_ID and not has_active_subscription(user_id):
            await query.message.reply_text("❌ Subscription expired.")
            return

        await query.message.reply_text(
            "🛠 Admin Panel", reply_markup=admin_panel_keyboard()
        )
        return

    if data == "owner_panel":
        if user_id != OWNER_ID:
            await query.message.reply_text("❌ Access denied.")
            return

        await query.message.reply_text(
            "👑 Owner Panel", reply_markup=owner_panel_keyboard()
        )
        return

    if data == "check_status":
        if user_id == OWNER_ID:
            await query.message.reply_text("👑 Owner account active.")
            return

        sub = get_subscription(user_id)
        if sub:
            plan, price, expiry = sub
            await query.message.reply_text(
                f"📦 Plan: {plan}\n"
                f"💵 Price: ${price}\n"
                f"📅 Expiry: {expiry}"
            )
        else:
            await query.message.reply_text("No subscription found.")
        return

    placeholders = {
        "add_number": "📱 Send your API ID, API HASH, and phone number.",
        "add_source": "📥 Add up to 5 source groups.",
        "add_target": "🎯 Send your target group link.",
        "set_delay": "⏱ Send delay in seconds.",
        "start_transfer": (
            "▶️ Select mode:\n"
            "1. Online Members Only\n"
            "2. Offline Members Only\n"
            "3. Mixed Members"
        ),
        "stop_transfer": "⏹ Transfer stopped.",
        "view_logs": "📄 Logs will appear here.",
        "owner_add_sub": "➕ Owner: Send user ID and days.",
        "owner_delete_sub": "🗑 Owner: Send user ID to remove subscription.",
        "owner_broadcast": "📢 Owner: Send a message to broadcast.",
        "owner_ban": "🚫 Owner: Send user ID to ban.",
        "owner_unban": "✅ Owner: Send user ID to unban.",
    }

    await query.message.reply_text(
        placeholders.get(data, "🚧 This feature will be implemented in the next step.")
    )


if __name__ == "__main__":
    init_db()

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Bot is running...")
    app.run_polling()