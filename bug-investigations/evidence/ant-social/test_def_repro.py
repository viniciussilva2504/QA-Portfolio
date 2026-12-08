"""Local reproduction of DEF-001..004 (static findings from the PAC workbook)."""
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from django.test import TestCase
from books.models.book import Book
from books.models.trade_request import TradeRequest
from posts.models.post import Post
from accounts.models import Follow


def client_for(user):
    t, _ = Token.objects.get_or_create(user=user)
    c = APIClient()
    c.credentials(HTTP_AUTHORIZATION=f"Token {t.key}")
    return c


class ReproTest(TestCase):
    def setUp(self):
        self.ana = User.objects.create_user("ana", "ana@x.com", "S3nha-forte-123")
        self.bruno = User.objects.create_user("bruno", "bruno@x.com", "S3nha-forte-123")
        self.carla = User.objects.create_user("carla", "carla@x.com", "S3nha-forte-123")

    def test_def001_jwt_routes(self):
        c = APIClient()
        for path in ["/antisocial/v1/auth/jwt/token/", "/antisocial/v1/auth/jwt/refresh/", "/auth/jwt/token/", "/auth/jwt/refresh/"]:
            r = c.post(path, {"username": "ana", "password": "S3nha-forte-123"}, format="json")
            print(f"DEF-001 POST {path} -> {r.status_code}")
        r = c.post("/api-token-auth/", {"username": "ana", "password": "S3nha-forte-123"}, format="json")
        print("DEF-001 POST /api-token-auth/ ->", r.status_code, "keys:", sorted(r.json().keys()))
        r = c.post("/antisocial/v1/login/", {"username": "ana", "password": "S3nha-forte-123"}, format="json")
        print("DEF-001 POST /antisocial/v1/login/ ->", r.status_code, "keys:", sorted(r.json().keys()))

    def test_def002_feed_not_filtered_by_follows(self):
        Post.objects.create(author=self.bruno, content="post do bruno")
        Post.objects.create(author=self.carla, content="post da carla")
        Post.objects.create(author=self.ana, content="post da ana")
        c = client_for(self.ana)
        r = c.get("/antisocial/v1/feed/")
        authors = sorted(p["author_username"] if "author_username" in p else str(p.get("author")) for p in r.json()["results"])
        print("DEF-002 ana follows nobody; feed authors ->", r.status_code, authors, "count", r.json().get("count"))
        print("DEF-002 follows of ana:", Follow.objects.filter(follower=self.ana).count())

    def test_def003_owner_edit_delete_book(self):
        book = Book.objects.create(owner=self.ana, title="Dom Casmurro", book_author="Machado de Assis")
        for who, u in [("owner ana", self.ana), ("intruder bruno", self.bruno)]:
            c = client_for(u)
            r = c.patch(f"/antisocial/v1/book/{book.id}/", {"title": "Novo titulo"}, format="json")
            print(f"DEF-003 PATCH as {who} -> {r.status_code}")
            r = c.delete(f"/antisocial/v1/book/{book.id}/")
            print(f"DEF-003 DELETE as {who} -> {r.status_code}")
        print("DEF-003 book still exists:", Book.objects.filter(id=book.id).exists(), "title:", Book.objects.get(id=book.id).title)

    def test_def004_accept_keeps_book_available(self):
        book = Book.objects.create(owner=self.ana, title="Dom Casmurro", book_author="Machado de Assis")
        offered = Book.objects.create(owner=self.bruno, title="Memorias", book_author="Graciliano")
        rb = client_for(self.bruno)
        r = rb.post("/antisocial/v1/trade-request/", {"book": book.id, "offered_book": offered.id, "message": "troca?"}, format="json")
        print("DEF-004 create trade ->", r.status_code, r.json())
        tid = r.json()["id"]
        r = rb.post(f"/antisocial/v1/trade-request/{tid}/accept/")
        print("DEF-004 accept as bruno (requester) ->", r.status_code)
        ra = client_for(self.ana)
        r = ra.post(f"/antisocial/v1/trade-request/{tid}/accept/")
        print("DEF-004 accept as ana (owner) ->", r.status_code, r.json().get("status"))
        book.refresh_from_db()
        print("DEF-004 book.is_available after accept:", book.is_available)
        r = ra.get("/antisocial/v1/book/")
        print("DEF-004 public list contains book:", any(b["id"] == book.id for b in r.json()["results"]))
        rc = client_for(self.carla)
        r = rc.post("/antisocial/v1/trade-request/", {"book": book.id, "offered_book": "Outro livro", "message": "eu quero"}, format="json")
        print("DEF-004 new trade request by carla on already-accepted book ->", r.status_code)
