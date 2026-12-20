from neonize.client import NewClient
from neonize.events import ConnectedEv, MessageEv
from neonize.utils.message import extract_text
from bot_engine import generate_reply

client = NewClient("session.db")

@client.event(ConnectedEv)
def on_connected(_: NewClient, __: ConnectedEv) -> None:
    print("Neonize connected to WhatsApp.")

@client.event(MessageEv)
def on_message(bot_client: NewClient, message: MessageEv) -> None:
    # Skip messages sent by the bot account itself to prevent reply loops
    if message.Info.MessageSource.IsFromMe:
        return

    text = extract_text(message.Message)
    if not text:
        return

    reply = generate_reply(text)
    bot_client.reply_message(reply, message)

if __name__ == "__main__":
    client.connect()
