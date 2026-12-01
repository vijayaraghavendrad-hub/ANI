"""Local demonstration worker. No AI, GPU, third-party packages or external calls."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json, time, uuid

JOBS = {}
DEMO = Path(__file__).with_name('demo.mp4')
STYLES = ['2d', 'anime', 'handcrafted', 'stylized']
RATIOS = ['9:16', '16:9']
TERMINAL = {'completed', 'failed', 'cancelled'}

def update(job):
    if job['status'] in TERMINAL:
        return
    elapsed = time.monotonic() - job['_start']
    if elapsed < 0.5:
        return
    job.update(status='running', progress=min(99, int(elapsed / 3 * 100)))
    if elapsed >= 3:
        if job['request']['prompt'] == 'MOCK_FAIL':
            job.update(status='failed', error='Simulated worker failure')
        else:
            job.update(status='completed', progress=100, output={
                'video_url': f"/v1/jobs/{job['job_id']}/video", 'duration_seconds': 8,
                'width': 512, 'height': 512, 'fps': 4, 'audio': False, 'is_demo': True})

def public(job):
    return {k: v for k, v in job.items() if not k.startswith('_')}

class Handler(BaseHTTPRequestHandler):
    def send_json(self, code, value):
        data = json.dumps(value).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(data)

    def route(self, method):
        parts = self.path.split('?', 1)[0].strip('/').split('/')
        if method == 'GET' and parts == ['v1', 'capabilities']:
            return self.send_json(200, {'api_version':'1', 'mode':'mock', 'real_generation':False,
                'styles':STYLES, 'aspect_ratios':RATIOS, 'duration_seconds':{'min':8,'max':120},
                'qualities':['auto'], 'note':'Target input settings only. All successful jobs return the same demo video.'})
        if method == 'POST' and parts == ['v1','jobs']:
            try:
                size = int(self.headers.get('Content-Length','0'))
                if not 0 < size <= 65536:
                    raise ValueError('Invalid request length')
                req = json.loads(self.rfile.read(size))
                if not isinstance(req,dict):
                    raise ValueError('Expected JSON object')
                prompt = req.get('prompt')
                if not isinstance(prompt,str) or not 0 < len(prompt.strip()) <= 4000:
                    raise ValueError('Prompt must contain 1–4000 characters')
                duration = req.get('duration_seconds')
                if type(duration) is not int or not 8 <= duration <= 120:
                    raise ValueError('Duration must be an integer from 8 to 120')
                if req.get('style') not in STYLES or req.get('aspect_ratio') not in RATIOS or req.get('quality') != 'auto':
                    raise ValueError('Invalid style, aspect ratio or quality')
            except (ValueError, UnicodeError) as exc:
                return self.send_json(400, {'error':str(exc)})
            jid = uuid.uuid4().hex
            job = {'job_id':jid, 'status':'queued','progress':0,'mode':'mock', 'request':{k:req[k] for k in ('prompt','duration_seconds','style','aspect_ratio','quality')},'output':None,'error':None,'_start':time.monotonic()}
            JOBS[jid] = job
            return self.send_json(202, public(job))
        if len(parts) in (3,4) and parts[:2] == ['v1','jobs']:
            job = JOBS.get(parts[2])
            if job is None:
                return self.send_json(404, {'error':'Unknown job'})
            update(job)
            if method == 'GET' and len(parts) == 3:
                return self.send_json(200,public(job))
            if method == 'POST' and parts[3:] == ['cancel']:
                if job['status'] not in TERMINAL:
                    job['status'] = 'cancelled'
                return self.send_json(200,public(job))
            if method == 'GET' and parts[3:] == ['video']:
                if job['status'] != 'completed':
                    return self.send_json(409,{'error':'Job is not complete'})
                data = DEMO.read_bytes()
                self.send_response(200)
                self.send_header('Content-Type','video/mp4')
                self.send_header('Content-Length',str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
        return self.send_json(404,{'error':'Unknown endpoint'})

    def do_GET(self): self.route('GET')
    def do_POST(self): self.route('POST')

if __name__ == '__main__':
    assert DEMO.is_file(), 'Missing demo.mp4'
    server = HTTPServer(('127.0.0.1',8765),Handler)
    print('MOCK ONLY: http://127.0.0.1:8765 — no real AI generation',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
