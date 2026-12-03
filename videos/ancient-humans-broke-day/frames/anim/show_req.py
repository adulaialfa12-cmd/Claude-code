# Usage (from frames/): python3 anim/show_req.py START END  -> prints video requests START..END-1 as JSON
import json,sys
r=json.load(open('anim/video_requests.json'))
a,b=map(int,sys.argv[1:3])
print(json.dumps(r[a:b]))
