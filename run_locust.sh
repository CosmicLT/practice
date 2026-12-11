#!/bin/bash

# -----------------------------------------------------------------------------
# Automated Load Test Runner for ML APIs
# Usage: ./run_locust.sh [--api-port PORT] [--workers N] [--users M] [--duration T]
# -----------------------------------------------------------------------------

# Default configurations
API_PORT=8000
WORKERS=2
USERS=500
SPAWN_RATE=50
DURATION="2m"  # e.g., "30s", "5m", "1h"
RESULTS_DIR="results"
API_HOST="0.0.0.0"

# Parse command-line arguments
while [[ "$#" -gt 0 ]]; do
    case $1 in
        --api-port) API_PORT="$2"; shift ;;
        --workers) WORKERS="$2"; shift ;;
        --users) USERS="$2"; shift ;;
        --duration) DURATION="$2"; shift ;;
        *) echo "Unknown parameter: $1"; exit 1 ;;
    esac
    shift
done

# Create results directory
mkdir -p "$RESULTS_DIR"

# -----------------------------------------------------------------------------
# Step 1: Start FastAPI Server in Background
# -----------------------------------------------------------------------------
echo "🚀 Starting FastAPI server on port $API_PORT..."
uvicorn app:app --host "$API_HOST" --port "$API_PORT" > "$RESULTS_DIR/api.log" 2>&1 &
API_PID=$!

# Wait for API to become available
echo "⏳ Waiting for API to start..."
while ! nc -z "$API_HOST" "$API_PORT"; do
  sleep 1
done
echo "✅ API is ready at http://$API_HOST:$API_PORT"

# -----------------------------------------------------------------------------
# Step 2: Run Locust Master
# -----------------------------------------------------------------------------
echo "🔧 Starting Locust master..."
locust -f locustfile.py \
  --headless \
  --master \
  --expect-workers "$WORKERS" \
  --users "$USERS" \
  --spawn-rate "$SPAWN_RATE" \
  --run-time "$DURATION" \
  --csv "$RESULTS_DIR/load_test" \
  > "$RESULTS_DIR/locust_master.log" 2>&1 &
MASTER_PID=$!

# -----------------------------------------------------------------------------
# Step 3: Start Locust Workers
# -----------------------------------------------------------------------------
echo "👷 Starting $WORKERS Locust workers..."
for ((i=1; i<=WORKERS; i++)); do
  locust -f locustfile.py --worker > "$RESULTS_DIR/locust_worker_$i.log" 2>&1 &
  WORKER_PIDS[$i]=$!
done

# -----------------------------------------------------------------------------
# Step 4: Generate HTML Report (after test completes)
# -----------------------------------------------------------------------------
echo "📊 Generating HTML report..."
locust -f locustfile.py \
  --html "$RESULTS_DIR/report.html" \
  --processes -1  # Use all available cores

# -----------------------------------------------------------------------------
# Step 5: Cleanup
# -----------------------------------------------------------------------------
echo "🧹 Stopping all processes..."
kill $API_PID $MASTER_PID ${WORKER_PIDS[@]} 2>/dev/null

echo "🎉 Load test completed! Results saved to $RESULTS_DIR/"
echo "    - CSV Stats:   $RESULTS_DIR/load_test_*.csv"
echo "    - HTML Report: $RESULTS_DIR/report.html"
echo "    - API Logs:    $RESULTS_DIR/api.log"