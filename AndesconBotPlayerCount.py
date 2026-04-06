import discord
import requests
import asyncio

### No hace falta mencionar que tienen que tener python instalado y para que el bot funcione debe estar ejecutandose todo el tiempo
### pip install discord requests
### Cuenta host notyourbis (Kinx)

SERVER_ID = "38544553" #ID del servidor, se encuentra en: https://www.battlemetrics.com/servers/reforger/38544553


intents = discord.Intents.default()
client = discord.Client(intents=intents)

def get_server_data():
    try:
        url = f"https://api.battlemetrics.com/servers/{SERVER_ID}"
        res = requests.get(url, timeout=10)
        data = res.json()["data"]["attributes"]

        return data["players"], data["maxPlayers"]
    except:
        return None, None

@client.event
async def on_ready():
    print(f"Bot en linea: {client.user}") #Esto es solo el mensaje que sale en el cmd al iniciar

    while True:
        players, max_players = get_server_data()

        #Aca modifican lo que quieren queS se vea en la actividad
        if players is not None:
            activity = discord.Activity(
                type=discord.ActivityType.playing,
                name=f" {players}/{max_players} Jugadores"
            )

            await client.change_presence(activity=activity)

        await asyncio.sleep(60)

import os
client.run(os.getenv("TOKEN"))