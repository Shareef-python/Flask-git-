# Flask Endpoints Example

## Setup
```bash
pip install -r requirements.txt
```

## Run
```bash
python app.py
```

The app will run on `http://localhost:5000`

## Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Returns hello message |
| GET | `/users/<id>` | Get user by ID |
| POST | `/users` | Create new user (send JSON body) |
| PUT | `/users/<id>` | Update user (send JSON body) |
| DELETE | `/users/<id>` | Delete user |

## Example Requests

**GET /users/1**
```bash
curl http://localhost:5000/users/1
```

**POST /users**
```bash
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "email": "john@example.com"}'
```

**PUT /users/1**
```bash
curl -X PUT http://localhost:5000/users/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane"}'
```

**DELETE /users/1**
```bash
curl -X DELETE http://localhost:5000/users/1
```
