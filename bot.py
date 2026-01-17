from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import yt_dlp, os

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    ydl_opts = {
        "outtmpl": "video.%(ext)s",
        "format": "mp4"
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    for f in os.listdir():
        if f.startswith("video"):
            await update.message.reply_video(video=open(f, "rb"))
            os.remove(f)

app = ApplicationBuilder().token("8505220809:AAF9dgclPTjjlFeqJDg8on3QQw0NIbhIL2E").build()
app.add_handler(MessageHandler(filters.TEXT, handle))
app.run_polling()
