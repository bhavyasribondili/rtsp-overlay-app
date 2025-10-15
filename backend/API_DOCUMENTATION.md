# RTSP Overlay App — API Documentation

## Base URL
http://localhost:5000/api

## Endpoints

### 1. Get all overlays
- **Endpoint:** `/`
- **Method:** GET
- **Description:** Retrieve all saved overlay settings.
- **Request:** None
- **Response Example:**
```json
[
  {
    "id": "1",
    "type": "text",
    "content": "Sample Overlay",
    "position": { "x": 100, "y": 50 },
    "size": { "width": 200, "height": 50 }
  }
]
```

### 2. Create overlay
- **Endpoint:** `/`
- **Method:** POST
- **Description:** Create a new overlay.
- **Request Example:**
```json
{
  "type": "logo",
  "content": "logo.png",
  "position": { "x": 50, "y": 50 },
  "size": { "width": 100, "height": 100 }
}
```
- **Response Example:**
```json
{ "message": "Create overlay - placeholder" }
```

### 3. Update overlay
- **Endpoint:** `/<id>`
- **Method:** PUT
- **Description:** Update an existing overlay by ID.
- **Request Example:**
```json
{
  "type": "text",
  "content": "Updated Overlay",
  "position": { "x": 120, "y": 80 },
  "size": { "width": 220, "height": 60 }
}
```
- **Response Example:**
```json
{ "message": "Update overlay <id> - placeholder" }
```

### 4. Delete overlay
- **Endpoint:** `/<id>`
- **Method:** DELETE
- **Description:** Delete an overlay by ID.
- **Response Example:**
```json
{ "message": "Delete overlay <id> - placeholder" }
```
