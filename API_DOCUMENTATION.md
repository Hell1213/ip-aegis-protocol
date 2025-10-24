# API Documentation

## Overview
The D-IP-NFT API provides endpoints for managing intellectual property NFTs, licensing, and royalty distribution.

## Base URL
- Development: `http://localhost:8000`
- Production: `https://api.aegisprotocol.com`

## Authentication
All API endpoints require authentication using JWT tokens.

## Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration
- `POST /auth/refresh` - Refresh token

### IP-NFT Management
- `GET /ipnfts` - List user's IP-NFTs
- `POST /ipnfts` - Create new IP-NFT
- `GET /ipnfts/{id}` - Get IP-NFT details
- `PUT /ipnfts/{id}` - Update IP-NFT
- `DELETE /ipnfts/{id}` - Delete IP-NFT

### Licensing
- `GET /licenses` - List available licenses
- `POST /licenses` - Create new license
- `GET /licenses/{id}` - Get license details
- `POST /licenses/{id}/purchase` - Purchase license

### Monitoring
- `GET /monitoring/alerts` - Get usage alerts
- `POST /monitoring/report` - Report usage violation
- `GET /monitoring/stats` - Get monitoring statistics

### Royalties
- `GET /royalties` - List royalty payments
- `POST /royalties/distribute` - Distribute royalties
- `GET /royalties/{id}` - Get royalty details

## Response Format
All API responses follow this format:
```json
{
  "success": true,
  "data": {},
  "message": "Success message",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

## Error Handling
Errors are returned with appropriate HTTP status codes:
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error

## Rate Limiting
API requests are rate limited to 1000 requests per hour per user.
