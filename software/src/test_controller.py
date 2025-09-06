import time, json, random
from dataclasses import dataclass
from typing import Dict, Any, Optional

try:
    import serial  # type: ignore
except Exception:
    serial = None

@dataclass
class Device:
    port: Optional[str] = None
    baudrate: int = 115200
    sim: bool = True
    def __post_init__(self):
        self._ser = None
        if not self.sim:
            if serial is None:
                raise RuntimeError("pyserial missing; use --sim or install requirements.")
            self._ser = serial.Serial(self.port, self.baudrate, timeout=1)
            time.sleep(0.2)
    def write_line(self, s: str):
        if self.sim: return
        self._ser.write((s+"\n").encode("utf-8"))
    def read_line(self) -> str:
        if self.sim:
            rssi = -50 - random.random()*50
            snr = 2 + random.random()*12
            ber = random.random()*0.01
            return json.dumps({"rssi": rssi, "snr": snr, "ber": ber, "ok": True})
        return self._ser.readline().decode("utf-8", errors="ignore").strip()
    def set_param(self, key: str, value: Any):
        if self.sim: return True
        self.write_line(f"SET {key}={value}"); return "OK" in self.read_line()
    def measure(self) -> Dict[str, Any]:
        if self.sim: return json.loads(self.read_line())
        self.write_line("MEASURE"); return json.loads(self.read_line())
