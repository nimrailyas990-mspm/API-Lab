# Phase 01 — API & Client-Server Fundamentals

## Task 01 — Explore an API Using a Browser

Endpoint opened: `https://jsonplaceholder.typicode.com/posts/1`

Returned JSON fields: `userId`, `id`, `title`, `body`

| Field | Value (from /posts/1) |
|---|---|
| userId | 1 |
| id | 1 |
| title | sunt aut facere repellat provident occaecati excepturi optio reprehenderit |
| body | quia et suscipit … nostrum rerum est autem sunt rem eveniet architecto |

> Check these against your own browser screenshot (`evidence/task01.png`) and correct them if they differ.

The URL was then changed to `/posts/2` and `/posts/3`.

**Why does the response change?**
The last part of the URL is the **identifier** of the resource. `/posts` is the collection of all posts and the number after it selects *one specific post*. When the identifier changes from 1 to 2 to 3, the server looks up a different record in its data and returns that post's data instead, so the `id`, `title` and `body` change while the field names stay the same.

Evidence: `evidence/task01_posts1.png`, `evidence/task01_posts2.png`, `evidence/task01_posts3.png`

## Task 02 — Identify the Client, API and Server

```
+-----------+   HTTP GET /posts/1   +---------+   look up post 1   +----------+
|  Browser  | --------------------> |   API   | -----------------> |  Server  |
|  (Client) |                       | (REST   |                    | (data /  |
|           | <-------------------- | endpoint| <----------------- |  logic)  |
+-----------+   JSON response 200   +---------+   post 1 record    +----------+
                                         |
                                         v
                                     Response
                         {"userId":1,"id":1,"title":...,"body":...}
```

**What happens when the browser requests /posts/1?**
The browser acts as the **client** and sends an HTTP GET request to the URL `/posts/1`. The **API** is the agreed interface (the endpoint and its rules) that receives the request and understands that the client wants the post whose id is 1. The **server** behind the API finds that record and builds a response. The response is sent back with a status code (200 OK) and a JSON body. The browser then displays the JSON data to the user.

## Task 03 — Identify API Resources

| Endpoint | Resource | Specific Resource? |
|---|---|---|
| `/posts` | posts (the whole collection) | No — returns all posts |
| `/posts/1` | post | Yes — the post with id 1 |
| `/posts/2` | post | Yes — the post with id 2 |
