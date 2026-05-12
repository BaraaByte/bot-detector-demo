# detector.py - Simple bot detection server
from flask import Flask, request, jsonify
from flask_cors import CORS
import math
import json
from collections import defaultdict
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Allow your HTML page to call this

# Store sessions temporarily
sessions = defaultdict(list)

def calculate_mouse_entropy(movements):
    """Higher entropy = more human-like"""
    if len(movements) < 10:
        return 0.5
    
    # Calculate speeds between points
    speeds = []
    for i in range(1, len(movements)):
        dx = movements[i]['x'] - movements[i-1]['x']
        dy = movements[i]['y'] - movements[i-1]['y']
        speed = math.sqrt(dx*dx + dy*dy)
        speeds.append(speed)
    
    if not speeds:
        return 0.5
    
    # Calculate variance in speeds (bots have low variance)
    mean_speed = sum(speeds) / len(speeds)
    variance = sum((s - mean_speed) ** 2 for s in speeds) / len(speeds)
    
    # Calculate path directness (bots go in straight lines)
    if len(movements) >= 2:
        start_x, start_y = movements[0]['x'], movements[0]['y']
        end_x, end_y = movements[-1]['x'], movements[-1]['y']
        straight_distance = math.sqrt((end_x - start_x)**2 + (end_y - start_y)**2)
        
        # Calculate actual path length
        path_length = sum(speeds)
        
        if straight_distance > 0:
            directness = path_length / straight_distance
        else:
            directness = 1
    else:
        directness = 1
    
    # Bot score calculation
    bot_score = 0
    
    # Low variance = suspicious (bots move too uniformly)
    if variance < 10:
        bot_score += 40
    
    # Too straight = suspicious (humans make curves)
    if directness < 1.1:
        bot_score += 30
    
    # No movement at all
    if len(movements) < 5:
        bot_score += 50
    
    # Check for perfect straight lines
    is_perfect_straight = check_perfect_straight_line(movements)
    if is_perfect_straight:
        bot_score += 40
    
    return min(100, bot_score)

def check_perfect_straight_line(movements):
    """Check if all points are perfectly collinear"""
    if len(movements) < 3:
        return False
    
    # Get first and last point
    x1, y1 = movements[0]['x'], movements[0]['y']
    x2, y2 = movements[-1]['x'], movements[-1]['y']
    
    # Check each point if it lies exactly on the line
    for point in movements[1:-1]:
        # Cross product to check collinearity
        cross = abs((point['y'] - y1) * (x2 - x1) - (point['x'] - x1) * (y2 - y1))
        if cross > 5:  # Allow small deviation (pixel tolerance)
            return False
    return True

def detect_bot_patterns(session_data):
    """Main detection function"""
    if len(session_data) < 10:
        return {"is_bot": False, "score": 0, "reason": "Not enough data"}
    
    # Get mouse movements from session
    mouse_moves = [d for d in session_data if d['type'] == 'mousemove']
    
    if len(mouse_moves) < 5:
        return {"is_bot": False, "score": 0, "reason": "Insufficient mouse movement"}
    
    # Calculate bot score
    bot_score = calculate_mouse_entropy(mouse_moves)
    
    # Decision
    is_bot = bot_score > 60
    confidence = bot_score / 100
    
    reason = []
    if bot_score > 60:
        if bot_score > 80:
            reason.append("Perfect straight line movements detected")
        if bot_score > 70:
            reason.append("Unnatural consistency in mouse movement")
        reason.append("Pattern matches automated behavior")
    
    return {
        "is_bot": is_bot,
        "score": bot_score,
        "confidence": confidence,
        "reason": ", ".join(reason) if reason else "Behavior appears human-like",
        "data_points": len(mouse_moves),
        "timestamp": datetime.now().isoformat()
    }

@app.route('/track', methods=['POST'])
def track_behavior():
    """Endpoint for tracking mouse movements"""
    try:
        data = request.json
        session_id = data.get('session_id', 'default')
        events = data.get('events', [])
        
        # Store events for this session
        sessions[session_id].extend(events)
        
        # Analyze if we have enough data
        if len(sessions[session_id]) > 20:
            result = detect_bot_patterns(sessions[session_id])
            
            # Clear old data after analysis
            # Keep last 10 events for context
            sessions[session_id] = sessions[session_id][-10:]
            
            return jsonify(result)
        
        return jsonify({"status": "collecting", "events_received": len(events)})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/reset/<session_id>', methods=['POST'])
def reset_session(session_id):
    """Reset session data"""
    if session_id in sessions:
        sessions[session_id] = []
    return jsonify({"status": "reset"})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "active_sessions": len(sessions)})

if __name__ == '__main__':
    print("🚀 Bot Detector Server Starting...")
    print("📍 Running on: http://localhost:5000")
    print("📊 Tracking endpoint: http://localhost:5000/track")
    print("Press Ctrl+C to stop")
    app.run(debug=True, host='localhost', port=5000)