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

    client: Client

    def __init__(self):
        def start_server():
            HTTPServer(("127.0.0.1", 9000), CallbackHandler).serve_forever()

        server_thread = threading.Thread(target=start_server, daemon=True).start()

        auth = OAuth2PKCEAuth(
            client_id="Qk5lckdyT25kbkFHbmRlemVlYkY6MTpjaQ",
            client_secret="bQmpttlxATprfgk-52aruonHlHu7j7RxvwOV4_zPCYrg4SFebY",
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
    def post(self, post: Post):
        payload = {"text": f"{post.caption}"}
        response = self.client.posts.create(body=payload)
        print("post from x poster", post)

    @override
    def check(self, post: Post):
        print("check from x poster", post)