import base64
import os
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, HTTPServer
from typing import override
from urllib.parse import parse_qs, urlparse

from xdk import Client
from xdk.oauth2_auth import OAuth2PKCEAuth

from Post import Post
from putaway.PutawayPostBase import PutawayPostBase

class CallbackHandler(SimpleHTTPRequestHandler):

    def do_GET(self):
        qs = parse_qs(urlparse(self.path).query)
        code = qs.get("code", [None])[0]
        print("AUTH CODE:", code)

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"You can close this tab")

class XPutawayPost(PutawayPostBase):
    @override
    async def post(self, post: Post):
        print(f"post from x poster: "
              f"caption: {post.caption}\n" 
              f"media: {post.media}\n"
              f"hasImage: {post.hasImage}\n"
              f"hasAudio: {post.hasAudio}\n"
              f"hasVideo: {post.hasVideo}\n"
              f"hasDocument: {post.hasDocument}\n")
        if post.hasMedia:
            media_ids = []
            for media in post.media:
                with open(media.mediaPath, "rb") as media_file:
                    media_data = base64.b64encode(media_file.read()).decode("utf-8")

                payload = {"media_data": media_data}
                response = self.client.media.upload_media(body=payload)
                media_id = response.data["media_id_string"]
                media_ids.append(media_id)
            payload = {"text": f"{post.caption}", "media_ids": f"{media_ids}"}
            response = self.client.posts.create(body=payload)
        else:
            payload = {"text": f"{post.caption}"}
            response = self.client.posts.create(body=payload)


    client: Client

    def __init__(self):
        def start_server():
            HTTPServer(("127.0.0.1", 9000), CallbackHandler).serve_forever()

        server_thread = threading.Thread(target=start_server, daemon=True).start()

        auth = OAuth2PKCEAuth(
            client_id=os.getenv("X_CLIENT_ID"),
            client_secret=os.getenv("X_CLIENT_SECRET"),
            redirect_uri="http://127.0.0.1:9000/callback",
            scope="tweet.write offline.access"
        )

        url = auth.get_authorization_url()
        print(f"Visit this URL to authorize: {url}")

        webbrowser.open(url)
        # TODO: автоматическое получение callback url
        callback_url = input("Paste callback url...")

        tokens = auth.fetch_token(authorization_response=callback_url)
        access_token = tokens["access_token"]
        refresh_token = tokens["refresh_token"]  # Store for renewal

        self.client = Client(token=tokens)

    @override
    def check(self, post: Post):
        print("check from x poster", post)