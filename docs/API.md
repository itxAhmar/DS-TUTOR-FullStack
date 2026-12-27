# DS TUTOR Backend API

Base URL (local): `http://127.0.0.1:8000` — interactive docs at `/docs`.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Service health + version |
| POST | `/api/search/linear` | Linear search with step trace |
| POST | `/api/search/binary` | Binary search with step trace |
| POST | `/api/sort/bubble` · `/selection` · `/merge` · `/quick` | Sorting with step trace |
| POST | `/api/stack` | Push values, peek + pop (LIFO) |
| POST | `/api/queue` | Enqueue values, dequeue (FIFO) |
| POST | `/api/tree/bst` | BST insert + in-order traversal |
| POST | `/api/graph/bfs` · `/api/graph/dfs` | Graph traversal order |
| POST/GET | `/api/quiz/results` | Save/list Smart Quiz results (SQLite) |
| POST/GET | `/api/records` | Save/list generic records (SQLite) |

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/search/binary \
  -H "Content-Type: application/json" \
  -d '{"values":[2,5,8,12,16,23,38],"target":16}'
```

The frontend and live versions work fully offline without this backend;
the backend is an optional API/records companion for full-stack learning.
