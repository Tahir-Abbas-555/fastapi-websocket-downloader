from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import requests
import asyncio

app = FastAPI()

@app.websocket("/ws/download")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    user_data = await websocket.receive_json()
    url = user_data.get("url")
    file_name = user_data.get("filename", "downloaded_file.zip")

    try: 
        with requests.get(url, stream=True) as response:
            response.raise_for_status()
            total_size = int(response.headers.get("Content-Length", 0))
            block_size =  8192
            downloaded = 0

            with open(file_name, 'wb') as file:
                for chunk in response.iter_content(chunk_size=block_size):
                    file.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percentage = (downloaded / total_size) * 100
                        await websocket.send_text(f"{percentage:.2f}")
                        await asyncio.sleep(0)

        await websocket.send_text('done')
    except WebSocketDisconnect:
        await websocket.send_text("disconnected")
    except Exception as e:
        await websocket.send_text(f"error: {str(e)}")
    finally:
        await websocket.close()
