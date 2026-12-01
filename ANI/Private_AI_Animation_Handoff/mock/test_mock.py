"""Run while server.py is running. Tests only the mock service."""
import json, time
from urllib.request import urlopen, Request
from urllib.error import HTTPError
BASE='http://127.0.0.1:8765'
def req(path, data=None):
    try:
        with urlopen(Request(BASE+path, data=None if data is None else json.dumps(data).encode(), headers={'Content-Type':'application/json'}),timeout=5) as res:
            return res.status, json.load(res)
    except HTTPError as e:
        return e.code,json.load(e)
def wait(jid):
    for _ in range(12):
        status, job = req('/v1/jobs/'+jid)
        assert status == 200
        if job['status'] in ('completed','failed','cancelled'): return job
        time.sleep(.5)
    raise AssertionError('Job timed out')
assert req('/v1/capabilities')[1]['real_generation'] is False
payload={'prompt':'A forest adventure','duration_seconds':16,'style':'handcrafted','aspect_ratio':'16:9','quality':'auto'}
assert req('/v1/jobs',dict(payload,prompt=''))[0]==400
assert req('/v1/jobs/unknown')[0]==404
code, job=req('/v1/jobs',payload);assert code==202
assert req('/v1/jobs/'+job['job_id']+'/video')[0]==409
job=wait(job['job_id']);assert job['status']=='completed' and job['output']['is_demo'] and job['output']['duration_seconds']==8
with urlopen(BASE+job['output']['video_url'],timeout=5) as response:
    assert response.headers.get_content_type()=='video/mp4' and b'ftyp' in response.read(32)
_, job=req('/v1/jobs',payload)
assert req('/v1/jobs/'+job['job_id']+'/cancel',{})[1]['status']=='cancelled'
_, job=req('/v1/jobs',dict(payload,prompt='MOCK_FAIL'))
assert wait(job['job_id'])['status']=='failed'
print('PASS: capabilities, invalid input, unknown job, completion, video, cancellation, failure')
