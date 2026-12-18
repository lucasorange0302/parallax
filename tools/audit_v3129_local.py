#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""로컬 서버를 띄우고 audit_v3125_full 을 그 주소로 돌립니다(수정 없이 재사용)."""
import pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
srv, base = T.local_server()
print('local', base)
rc = subprocess.call([sys.executable, str(pathlib.Path(__file__).resolve().parent / 'audit_v3125_full.py'),
                      base, 'p360,p390,t768,t1024,d1280'])
srv.shutdown()
sys.exit(rc)
