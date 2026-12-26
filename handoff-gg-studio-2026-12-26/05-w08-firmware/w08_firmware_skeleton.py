"""HG-1 W08 provisional firmware skeleton. Logic only; hardware values BLOCKED.
Rules: neutral>=300ms + Start edge to ARM; packet age>150ms STOP latch;
Nuoc FAIL/UNKNOWN locks Dat; no auto-resume; creep cap .15 after mixing.
"""
from dataclasses import dataclass

DEADBAND=0.08; HYST=0.02; RAMP_UP=2.0; RAMP_DOWN=3.0; CREEP=0.15
MAPPING_PROVISIONAL={
 'left_y':'throttle->M1/M2','right_x':'yaw->M1/M2','start_edge':'ARM',
 'stop':'STOP','creep_toggle':'creep','collect_macro':'M3+S1','discharge':'S3',
 'flag_grip':'S2','flag_arm':'S4','climb_arm_step1':'S5_arm','climb_step2':'M4+S5'}
# BLOCKED: real PS2 IDs/sign/chord, PWM/hold S1-S5/M1-M4, sensor thresholds.

def deadband(x,active=False):
    d=DEADBAND-(HYST if active else 0)
    if abs(x)<=d:return 0.0
    return (abs(x)-DEADBAND)/(1-DEADBAND)*(1 if x>0 else -1)
def clamp(x,a,b):return max(a,min(b,x))
def ramp(prev,target,dt):
    rate=RAMP_UP if abs(target)>abs(prev) else RAMP_DOWN
    return prev+clamp(target-prev,-rate*dt,rate*dt)
@dataclass
class W08:
    armed:bool=False; neutral_ms:int=0; fault:str|None='BOOT'; prev:float=0.0
    def step(self,*,packet_age_ms,neutral,start_edge,stop=False,nuoc='UNKNOWN',dat_cmd=False,throttle=0.0,yaw=0.0,creep=False,dt=0.01):
        if stop or packet_age_ms>150:
            self.armed=False;self.neutral_ms=0;self.prev=0;self.fault='STOP' if stop else 'LINK_LOST'
            return {'M1':0,'M2':0,'M3':0,'M4':0,'S5_hold':True,'fault':self.fault,'armed':False}
        self.neutral_ms=self.neutral_ms+int(dt*1000) if neutral else 0
        if start_edge and self.neutral_ms>=300:
            self.armed=True;self.fault=None
        if not self.armed:
            return {'M1':0,'M2':0,'M3':0,'M4':0,'S5_hold':True,'fault':self.fault,'armed':False}
        if dat_cmd and nuoc!='PASS':
            self.prev=0;return {'M1':0,'M2':0,'M3':0,'M4':0,'S5_hold':True,'fault':'NUOC_LOCKS_DAT','armed':True}
        t=deadband(throttle);y=deadband(yaw);m1=clamp(t+y,-1,1);m2=clamp(t-y,-1,1)
        if creep:m1=clamp(m1,-CREEP,CREEP);m2=clamp(m2,-CREEP,CREEP)
        m1=ramp(self.prev,m1,dt);self.prev=m1
        return {'M1':m1,'M2':m2,'M3':0,'M4':0,'S5_hold':False,'fault':None,'armed':True}
