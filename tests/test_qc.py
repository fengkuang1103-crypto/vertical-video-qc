import sys; sys.path.insert(0,"..")
from unittest.mock import patch
import qc
SAMPLE={"streams":[{"codec_type":"video","width":1080,"height":1920,"avg_frame_rate":"30/1"},
{"codec_type":"audio"}],"format":{"duration":"12.5"}}
def test_ok():
    with patch.object(qc,"probe",return_value=SAMPLE): assert qc.check("x.mp4")==[]
def test_wrong_size():
    bad=dict(SAMPLE); bad["streams"]=[dict(SAMPLE["streams"][0],width=720),SAMPLE["streams"][1]]
    with patch.object(qc,"probe",return_value=bad): assert qc.check("x.mp4")
