from fastapi import FastAPI, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
import os
import subprocess

app = FastAPI()

@app.post("/whatsapp")
async def whatsapp_reply(request: Request):
    form_data = await request.form()
    user_message = form_data.get("Body")

    print("User said:", user_message)

    response = MessagingResponse()
    reply_text = ""

    try:
        if user_message.lower() == "list files":
            files = os.listdir()
            reply_text = "\n".join(files)

        elif user_message.lower().startswith("create file"):
            filename = user_message.split("create file")[1].strip()
            with open(filename, "w") as f:
             f.write("File created by WhatsApp Agent.")
            reply_text = f"✅ File '{filename}' created."

        elif user_message.lower().startswith("run"):
            command = user_message.split("run")[1].strip()
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            reply_text = result.stdout if result.stdout else result.stderr

        else:
            reply_text = "❌ Unknown command."

    except Exception as e:
        reply_text = f"Error: {str(e)}"

    response.message(reply_text)
    return Response(content=str(response), media_type="application/xml")