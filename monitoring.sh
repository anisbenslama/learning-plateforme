#!/bin/bash

echo "=== Learning Platform Monitoring ==="
echo ""

echo "Container Status:"
docker-compose ps

echo ""
echo "Resource Usage:"
docker stats --no-stream

echo ""
echo "Service Health:"

# Check Course Service
if curl -s http://localhost/api/courses/ > /dev/null; then
    echo "✓ Course Service: OK"
else
    echo "✗ Course Service: DOWN"
fi

# Check User Service
if curl -s http://localhost/api/auth/health > /dev/null; then
    echo "✓ User Service: OK"
else
    echo "✗ User Service: DOWN"
fi

echo ""
echo "Database Sizes:"
docker exec postgres du -sh /var/lib/postgresql/data
docker exec mongodb du -sh /data/db
